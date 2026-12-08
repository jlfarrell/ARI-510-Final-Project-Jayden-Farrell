"""Rebuild the local model using Chaima Zaghouani's reported experiment 1 settings."""
import csv
import io
import json
import math
from pathlib import Path
from zipfile import ZipFile

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

import re
from collections import Counter

ROOT = Path(__file__).resolve().parent


def predict(model, text):
    stop = model["stop_words"]
    words = [w for w in re.findall(r"(?u)\b\w\w+\b", text.lower()) if w not in stop]
    counts = Counter(words)
    counts.update(f"{a} {b}" for a, b in zip(words, words[1:]))
    squared_norm = weighted_sum = 0.0
    for term, count in counts.items():
        if term in model["terms"]:
            idf, coefficient = model["terms"][term]
            weight = count * idf
            squared_norm += weight * weight
            weighted_sum += weight * coefficient
    logit = model["intercept"] + (weighted_sum / math.sqrt(squared_norm) if squared_norm else 0)
    return int(logit > 0), 1 / (1 + math.exp(-abs(logit)))
