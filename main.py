"""Two-sentence horror: validate the entry, then hand it to the output slot."""

import json
import os
import pathlib

RULES = {"artifact": "entry.txt", "min": 1, "max": 400}  # scorer gate, verbatim


def stage(repo: pathlib.Path, rules: dict) -> dict:
    text = (repo / rules["artifact"]).read_text(encoding="utf-8").strip()
    size = len(text)
    ok = rules["min"] <= size <= rules["max"]
    report = {"chars": size, "sentences": text.count(". ") + 1, "ok": ok}
    if ok:
        drop = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
        drop.mkdir(parents=True, exist_ok=True)
        (drop / rules["artifact"]).write_text(text, encoding="utf-8")
    return report


if __name__ == "__main__":
    home = pathlib.Path(__file__).resolve().parent
    print(json.dumps(stage(home, RULES)))
