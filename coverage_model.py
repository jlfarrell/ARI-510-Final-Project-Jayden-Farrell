"""Learned reply-coverage classifier. The fitted model alone determines the label."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PHASE2 = ROOT.parent / "phase2"
# The original project supplies local Windows CPython 3.13 packages.
if sys.platform == "win32" and sys.version_info[:2] == (3, 13):
    import site
    for name in ("embedding_packages", "python_packages"):
        if (PHASE2 / name).is_dir():
            site.addsitedir(str(PHASE2 / name))

import numpy as np
import torch
from sentence_transformers import SentenceTransformer

ENCODER = "sentence-transformers/all-MiniLM-L6-v2"
REVISION = "1110a243fdf4706b3f48f1d95db1a4f5529b4d41"


def load_encoder():
    torch.set_num_threads(min(4, torch.get_num_threads()))
    snapshot = PHASE2 / "model_cache" / ("models--" + ENCODER.replace("/", "--")) / "snapshots" / REVISION
    if snapshot.is_dir():
        return SentenceTransformer(str(snapshot), device="cpu", local_files_only=True)
    return SentenceTransformer(ENCODER, revision=REVISION, device="cpu")


def passages(text):
    # Bound individual encoder inputs, preserving the end of long posts.
    pieces = re.split(r"(?<=[?.!])\s+|\n+|\s+and\s+(?=(?:how|what|when|where|which|why|who)\b)", text, flags=re.I)
    return [" ".join(words[n:n+90]) for part in pieces if (words := part.split())
            for n in range(0, len(words), 90)] or [""]


def representations(encoder, title, question, reply):
    parts = passages(question)
    answers = passages(reply)
    vectors = encoder.encode([title + "\n" + question + "\n" + reply, *parts, *answers],
                             normalize_embeddings=True, show_progress_bar=False)
    q = vectors[1:1+len(parts)]
    a = vectors[1+len(parts):]
    alignment = q @ a.T
    closest = alignment.max(axis=1)
    features = [closest.min(), closest.mean(), alignment.max(), alignment.mean(),
                np.log1p(len(reply.split())) - np.log1p(len(question.split()))]
    return {"alignment": np.asarray(features), "embedding": vectors[0]}


class CoverageModel:
    def __init__(self):
        self.weights = json.loads((ROOT / "coverage_weights.json").read_text())
        self.encoder = load_encoder()

    def predict(self, title, question, reply):
        w = self.weights
        x = representations(self.encoder, title, question, reply)[w["representation"]]
        logits = ((x - np.asarray(w["mean"])) / np.asarray(w["scale"])) @ np.asarray(w["coefficients"]) + w["intercept"]
        probability = 1 / (1 + np.exp(-np.clip(logits, -50, 50)))
        return int(probability > 0.5), float(max(probability, 1 - probability))
