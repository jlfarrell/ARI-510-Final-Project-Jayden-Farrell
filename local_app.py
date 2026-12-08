"""Run the local ARI 510 reply coverage demo with python local_app.py."""
import re
from time import perf_counter
from html import escape
from http import HTTPStatus
from typing import NamedTuple
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

LIMIT = 4000


class Example(NamedTuple):
    name: str
    question: str
    reply: str
    reference: str
    reason: str


SUITCASE = "What can I use to mark a suitcase as mine? Where can I keep a second identification card?"
EXAMPLES = [
    Example("Suitcase · first draft", SUITCASE,
            "Slip another card inside the main compartment. My suitcase arrived with a cloth carrying handle.",
            "Partially answered", "The draft tells you where to put the spare card. It leaves out how to mark the bag as yours."),
    Example("Suitcase · revised draft", SUITCASE,
            "Slip another card inside the main compartment. Attach a luggage tag bearing your contact details.",
            "Fully answered", "The revision gives a location for the spare card and a way to identify the bag."),
    Example("Paint samples", "We have three paint samples. Where do I compare the colors, and how should I record which is which?",
            "Mine went on the actual wall; I penciled the color number under each swatch.",
            "Fully answered", "The reply specifies both the comparison surface and how each color was recorded."),
]


def page(question="", reply="", prediction=None, error=""):
    choices = " ".join(f'<a href="/?example={i}">{escape(ex.name)}</a>' for i, ex in enumerate(EXAMPLES))
    result = ""
    if prediction is not None:
        label = escape(prediction["prediction"])
        result = f'<section id="result"><h2>Model prediction</h2><strong>{label}</strong><p>Full-answer score: {prediction["full_score"]:.3f}. The model calls a reply fully answered when its unrounded score exceeds {prediction["threshold"]:.2f}. This score is uncalibrated. Prediction time: {prediction["milliseconds"]:.0f} ms.</p>'
        example = next((ex for ex in EXAMPLES if (question, reply) == (ex.question, ex.reply)), None)
        if example:
            result += f'<p><b>Synthetic reference:</b> {example.reference}. {escape(example.reason)}</p>'
        result += "</section>"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Reply coverage checker</title>
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f8f8f5;color:#192e29;font:17px/1.5 "Segoe UI",sans-serif}}
main{{max-width:760px;margin:auto;padding:36px 20px}}h1{{font-size:clamp(1.8rem,5vw,2.4rem);line-height:1.15;margin:0 0 12px}}
h2,label{{font-size:1rem;font-weight:650}}nav{{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}}
a{{color:#165846;background:white;border:1px solid #a6b7ac;padding:5px 11px;border-radius:5px}}
label,textarea{{display:block}}textarea{{width:100%;min-height:82px;font:inherit;color:inherit;padding:9px;border:1px solid #81958a;border-radius:5px;margin:4px 0 14px}}
button{{background:#205644;color:white;border:0;border-radius:5px;padding:9px 18px;font:inherit;cursor:pointer}}
section{{padding:14px 18px;background:#e8f1e9;border-left:4px solid #397252;margin:18px 0}}section h2,section p{{margin:4px 0}}section strong{{font-size:1.45rem}}
details{{margin-top:18px}}summary{{cursor:pointer}}[role=alert]{{color:#863910}}
</style></head><body><main><h1>Does the reply answer the question?</h1>
<p>Try a saved example or enter your own draft. The model estimates whether it addresses everything asked.</p>
<nav aria-label="Try an example">{choices}</nav>
<form method="post" action="/#result">
<label for="question">Question</label><textarea id="question" name="question" maxlength="{LIMIT}" required>{escape(question)}</textarea>
<label for="reply">Draft reply</label><textarea id="reply" name="reply" maxlength="{LIMIT}" required>{escape(reply)}</textarea>
<button>Check reply</button></form>
{('<p role="alert">'+escape(error)+'</p>') if error else ''}{result}
<details><summary>How did it perform on fresh drafts?</summary>
<p>On 60 AI-written replies to 20 questions, the model recognized 37 of 40 incomplete replies and 4 of 20 complete replies.
It often flags an answer even after the writer has addressed both requests. Always predicting “Partially answered” would score 40/60. This model scored 41/60.</p></details>
</main></body></html>"""


def create_app(model):
    def app(env, start):
        status = HTTPStatus.OK
        question = reply = error = ""
        prediction = None
        if env["PATH_INFO"] != "/":
            status, error = HTTPStatus.NOT_FOUND, "Page unavailable."
        elif env["REQUEST_METHOD"] == "GET":
            key = parse_qs(env.get("QUERY_STRING", "")).get("example", [""])[0]
            if key in {str(i) for i in range(len(EXAMPLES))}:
                example = EXAMPLES[int(key)]
                question, reply = example.question, example.reply
        elif env["REQUEST_METHOD"] == "POST":
            length = env.get("CONTENT_LENGTH") or "0"
            if env.get("CONTENT_TYPE", "").split(";")[0] != "application/x-www-form-urlencoded":
                status, error = HTTPStatus.UNSUPPORTED_MEDIA_TYPE, "Use the two text fields to submit a draft."
            elif not length.isascii() or not length.isdecimal() or len(length)>6 or int(length)>100000:
                status, error = HTTPStatus.REQUEST_ENTITY_TOO_LARGE, "Shorten the question and reply."
            else:
                try:
                    data = parse_qs(env["wsgi.input"].read(int(length)).decode(), keep_blank_values=True,
                                    strict_parsing=True, max_num_fields=2, errors="strict")
                    if set(data) != {"question","reply"} or any(len(values)!=1 for values in data.values()):
                        raise ValueError("Unexpected fields")
                    question, reply = (data[k][0].strip() for k in ("question","reply"))
                    if not question or not reply or max(len(question),len(reply))>LIMIT:
                        raise ValueError("Invalid field length")
                except ValueError:
                    status, error = HTTPStatus.BAD_REQUEST, f"Enter both a question and a reply, up to {LIMIT:,} characters each."
                else:
                    if max(len(re.findall(r"[?!;.]+|\band\b|\n+", s, re.I)) for s in (question, reply)) > 80:
                        status, error = HTTPStatus.BAD_REQUEST, "Try a shorter excerpt with fewer parts."
                    else:
                        started_at = perf_counter()
                        prediction = model.predict(question, reply)
                        prediction['milliseconds'] = (perf_counter()-started_at)*1000
        else:
            status, error = HTTPStatus.METHOD_NOT_ALLOWED, "Submit your draft using the form."
        body = page(question,reply,prediction,error).encode("utf-8")
        start(f"{status.value} {status.phrase}", [("Content-Type","text/html; charset=utf-8"),("Content-Length",str(len(body)))])
        return [body]
    return app


if __name__ == "__main__":
    import argparse
    import webbrowser

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--open", action="store_true",
                        help="Choose a free local port and open the default browser.")
    args = parser.parse_args()
    from reply_predictor import ReplyPredictor
    print("Loading the frozen reply coverage model...",flush=True)
    with make_server("127.0.0.1", 0 if args.open else 8000, create_app(ReplyPredictor())) as server:
        url = f"http://127.0.0.1:{server.server_port}/"
        print(f"Demo ready: {url}\nKeep this window open. Press Ctrl+C to stop.", flush=True)
        if args.open:
            webbrowser.open_new_tab(url)
        server.serve_forever()
