#!/usr/bin/env python3
"""One Line for 2027 entry: writes one line to /output/entry.txt."""
import os
NOTE = "By the end of 2027, Bitcoin will be boring, AI agents will be coworkers, and the weird part will be how normal both feel."
assert 1 <= len(NOTE) <= 200, "entry must be 1 to 200 characters"
assert "2027" in NOTE, "entry must be about 2027"
assert "Bitcoin" in NOTE and "AI agents" in NOTE, "entry must name both Bitcoin and AI"
assert NOTE.count(".") == 1, "entry must be a single sentence"
def main():
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(NOTE)
    print(f"Wrote {len(NOTE)} chars to {out}")
if __name__ == "__main__":
    main()
