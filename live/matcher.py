"""Nearest simulated moments for each sentence heard.

The vector recipe from the Bible, section 3.6, must not vary: tokenize with a
limit of 128 tokens; run the model; average the token vectors using the
attention mask; scale the result to length 1. Closeness is the dot product.
"""

from pathlib import Path

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer

from engine.common import ROOT, load_settings

MAX_TOKENS = 128
MODEL_DIR = ROOT / "local" / "models" / "minilm"
BACKGROUND_PATH = ROOT / "live" / "background.txt"


class Embedder:
    def __init__(self, model_dir=MODEL_DIR):
        model_dir = Path(model_dir)
        self.tokenizer = Tokenizer.from_file(str(model_dir / "tokenizer.json"))
        self.tokenizer.enable_truncation(max_length=MAX_TOKENS)
        self.session = ort.InferenceSession(
            str(model_dir / "model.onnx"), providers=["CPUExecutionProvider"],
        )
        self.input_names = {item.name for item in self.session.get_inputs()}

    def embed(self, text):
        encoding = self.tokenizer.encode(text or "")
        ids = np.array([encoding.ids], dtype=np.int64)
        mask = np.array([encoding.attention_mask], dtype=np.int64)
        inputs = {"input_ids": ids, "attention_mask": mask}
        if "token_type_ids" in self.input_names:
            inputs["token_type_ids"] = np.zeros_like(ids)
        hidden = self.session.run(None, inputs)[0][0]
        weights = mask[0].astype(np.float32)[:, None]
        pooled = (hidden * weights).sum(axis=0) / max(weights.sum(), 1e-9)
        norm = np.linalg.norm(pooled)
        if norm > 0:
            pooled = pooled / norm
        return pooled.astype(np.float32)


def load_background(path=BACKGROUND_PATH):
    path = Path(path)
    if not path.exists():
        return []
    lines = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            lines.append(line)
    return lines


class Matcher:
    def __init__(self, cheatsheet, settings=None, model_dir=MODEL_DIR,
                 background_path=BACKGROUND_PATH, embedder=None,
                 excluded=None):
        if settings is None:
            settings = load_settings()
        self.settings = settings
        self.nearest_count = int(settings.get("NEAREST_MOMENTS", 3))
        self.moments = {moment["id"]: moment for moment in cheatsheet.get("moments", [])}
        self.embedder = embedder or Embedder(model_dir)
        excluded = {text.strip() for text in (excluded or [])}

        self.entries = []
        for moment in cheatsheet.get("moments", []):
            texts = [moment["cue"]] + list(moment.get("also_heard_as", []))
            for text in texts:
                if not text or text.strip() in excluded:
                    continue
                self.entries.append({
                    "text": text,
                    "kind": "cue",
                    "moment_id": moment["id"],
                    "vec": self.embedder.embed(text),
                })
        for sentence in load_background(background_path):
            if sentence.strip() in excluded:
                continue
            self.entries.append({
                "text": sentence,
                "kind": "background",
                "moment_id": None,
                "vec": self.embedder.embed(sentence),
            })
        if self.entries:
            self.matrix = np.stack([entry["vec"] for entry in self.entries])
        else:
            self.matrix = np.zeros((0, 384), dtype=np.float32)

    def _scores(self, query):
        if not len(self.matrix):
            return np.zeros(0, dtype=np.float32)
        vector = self.embedder.embed(query)
        return self.matrix @ vector

    def find(self, sentence, previous=None, excluded=None):
        """Return the instant hit (or None) and the nearest distinct moments."""
        excluded = {text.strip() for text in (excluded or [])}
        queries = [sentence]
        if previous:
            queries.append(f"{previous} {sentence}")
        best_overall = None
        best_overall_score = -2.0
        best_per_moment = {}
        for query in queries:
            scores = self._scores(query)
            if not len(scores):
                continue
            order = np.argsort(-scores)
            for index in order[:8]:
                entry = self.entries[int(index)]
                if entry["text"].strip() in excluded:
                    continue
                score = float(scores[int(index)])
                if score > best_overall_score:
                    best_overall_score = score
                    best_overall = entry
                if entry["kind"] == "cue":
                    moment_id = entry["moment_id"]
                    if score > best_per_moment.get(moment_id, -2.0):
                        best_per_moment[moment_id] = score

        instant = None
        if best_overall is not None and best_overall["kind"] == "cue":
            moment = self.moments[best_overall["moment_id"]]
            instant = {
                "moment_id": moment["id"],
                "cue": moment["cue"],
                "lines": moment["lines"],
                "best": moment["best"],
                "score": best_overall_score,
            }

        nearest = []
        for moment_id, score in sorted(best_per_moment.items(), key=lambda item: -item[1]):
            moment = self.moments[moment_id]
            nearest.append({
                "moment_id": moment_id,
                "cue": moment["cue"],
                "situation": moment.get("situation", ""),
                "lines": moment["lines"],
                "best": moment["best"],
                "score": score,
            })
            if len(nearest) >= self.nearest_count:
                break
        return {"instant": instant, "nearest": nearest}
