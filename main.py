"""One Line to Your Boss You'd Never Send — one text to /output/entry.txt. Deterministic."""

import os
from pathlib import Path

LINE = "Per my last email — the one you forwarded to the client with your name on it — a 'quick question' at 6:04 p.m. on Friday is not quick, and neither is the resignation draft I named final_v7_REAL."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
