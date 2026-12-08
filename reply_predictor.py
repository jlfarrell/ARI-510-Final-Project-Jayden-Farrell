"""Load the frozen MiniLM rank + clause candidate for notebook or Python use."""
from pathlib import Path
import re

from coverage_model import load_encoder, np
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS


def sigmoid(value):
    return 1 / (1 + np.exp(-np.clip(value, -60, 60)))


class ReplyPredictor:
    def __init__(self, path=None, encoder=None):
        path = path or Path(__file__).resolve().parent / "results" / "matched_candidate.npz"
        with np.load(path, allow_pickle=False) as saved:
            self.weights = dict(saved)
        self.encoder = encoder if encoder is not None else load_encoder()

    def predict(self, question, reply):
        if not isinstance(question, str) or not isinstance(reply, str) or not question.strip() or not reply.strip():
            raise ValueError("Enter a nonempty question and reply.")
        w = self.weights
        split_q = lambda pattern: [s.strip(" ,.") for s in re.split(pattern, question, flags=re.I) if s.strip(" ,.")] or [question]
        qa = split_q(r"[?!.;]+|\n+|\s+and\s+")
        qb = split_q(r"[?;!]|\.(?:\s|$)|\band\b")
        ra = [s.strip() for s in re.split(r"[?!.;]+|\n+", reply) if s.strip()] or [reply]
        from coverage_model import passages
        rb = passages(reply)
        strings = list(dict.fromkeys([question, reply, *qa, *qb, *ra, *rb]))
        vectors = dict(zip(strings,self.encoder.encode(strings, normalize_embeddings=True, show_progress_bar=False)))
        def stack(seq):
            return np.stack([vectors[s] for s in seq])
        q, a = stack(qa), stack(ra)
        uq, ua = vectors[question], vectors[reply]
        sim = q @ a.T
        left = np.repeat(q,len(a),axis=0)
        right = np.tile(a,(len(q),1))
        features = np.column_stack([(left*right).sum(axis=1),left*right,np.abs(left-right),right])
        support = sigmoid(features @ w["support_coef"] + w["support_bias"]).reshape(sim.shape)
        words=set(re.findall(r"\w+",reply.lower()))
        def overlaps(clauses):
            values=[]
            for clause in clauses:
                terms=set(re.findall(r"\w+",clause.lower()))-ENGLISH_STOP_WORDS
                values.append(len(words & terms)/max(1,len(terms)))
            return [min(values),np.mean(values)]
        stats=[]
        for mat in (sim,support):
            row=mat.max(axis=1)
            col=mat.max(axis=0)
            stats.extend([row.min(),row.mean(),row.max(),col.min(),col.mean(),mat.mean()])
        stats.extend([*overlaps(qa),uq@ua])
        closest=(stack(qb) @ stack(rb).T).max(axis=1)
        clause=np.array([closest.min(),closest.mean(),closest.max(),np.ptp(closest),*overlaps(qb)])
        reference=sigmoid(((clause-w["clause_mean"])/w["clause_scale"])@w["clause_coef"]+w["clause_bias"])
        x=(np.r_[stats,clause]-w["mean"])/w["scale"]
        distance=((w["train_stats"]-x)**2).sum(axis=1)
        qsim=np.clip(w["train_q"]@uq,-1,1)
        asim=np.clip(w["train_a"]@ua,-1,1)
        k=(np.exp(-.035*distance)+np.exp(2*(asim-1))+np.exp(2*(qsim+asim-2))+qsim*asim)/4
        rank=sigmoid(k @ w["dual"]+w["bias"])
        score=float((rank+reference)/2)
        threshold=float(w["threshold"])
        return {"prediction":"Fully answered" if score>threshold else "Partially answered",
                "full_score":score, "threshold":threshold}
