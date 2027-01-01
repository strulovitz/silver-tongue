"""Speech-to-text behind one interface."""

import ctypes
import re
import site
from pathlib import Path

from engine.common import ROOT, load_settings

PHANTOMS_PATH = ROOT / "live" / "phantoms.txt"


def _preload_cuda_libs():
    """Make the NVIDIA pip cuBLAS and cuDNN libraries visible to the speech engine."""
    candidates = []
    for base in (Path(site.getusersitepackages()), Path("/usr/local/lib/python3.13/dist-packages")):
        for sub in ("cublas/lib", "cudnn/lib"):
            candidates.append(base / "nvidia" / sub)
    for folder in candidates:
        if not folder.is_dir():
            continue
        for path in sorted(folder.glob("*.so*")):
            try:
                ctypes.CDLL(str(path), mode=ctypes.RTLD_GLOBAL)
            except OSError:
                pass


def _normalize(text):
    return re.sub(r"[^a-z0-9 ]+", " ", (text or "").lower()).strip()


def load_phantoms(path=PHANTOMS_PATH):
    if not Path(path).exists():
        return set()
    return {
        _normalize(line)
        for line in Path(path).read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.strip().startswith("#")
    }


class Stt:
    """Faster-Whisper large-v3-turbo on the GPU, behind transcribe()."""

    def __init__(self, settings=None):
        if settings is None:
            settings = load_settings()
        self.settings = settings
        self.engine = (settings.get("STT_ENGINE") or "faster-whisper").strip().lower()
        self.model_name = settings.get("STT_MODEL", "large-v3-turbo")
        self.device = settings.get("STT_DEVICE", "cuda")
        self.model = None
        self.phantoms = load_phantoms()

    def load(self):
        if self.model is not None:
            return
        _preload_cuda_libs()
        from faster_whisper import WhisperModel

        compute_type = "float16" if self.device == "cuda" else "default"
        try:
            self.model = WhisperModel(
                self.model_name, device=self.device, compute_type=compute_type,
            )
        except Exception:
            if self.device != "cuda":
                raise
            self.device = "cpu"
            self.model = WhisperModel(self.model_name, device="cpu", compute_type="int8")

    def transcribe(self, audio):
        self.load()
        segments, _info = self.model.transcribe(
            audio, language="en", vad_filter=False, condition_on_previous_text=False,
        )
        text = " ".join(segment.text.strip() for segment in segments).strip()
        if not text:
            return ""
        if _normalize(text) in self.phantoms:
            return ""
        return text
