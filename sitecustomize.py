from __future__ import annotations

import sys
from pathlib import Path


SRC = Path(__file__).resolve().parent / "src"
src_value = str(SRC)
if SRC.exists() and src_value not in sys.path:
    sys.path.insert(0, src_value)
