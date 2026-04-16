from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def load_plan(path: Path) -> dict[str, Any]:
    data = json.loads(path.read_text())
    assert "experiments" in data and data["experiments"], "Plan must define experiments"
    assert "seeds" in data and data["seeds"], "Plan must define seeds"
    return data
