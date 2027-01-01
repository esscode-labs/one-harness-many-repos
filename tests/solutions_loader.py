import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load(folder, filename, base="solutions"):
    p = ROOT / base / folder / filename
    spec = importlib.util.spec_from_file_location("m_" + p.stem, p)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
