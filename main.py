"""Write the game pitch to $MAKEFUN_OUTPUT_DIR/entry.txt.

Reads pitch.txt from this script's own directory (never the working
directory, which the harness sets to /), writes it byte-identical to
the output directory, sets mode 0644, and exits 0. Deterministic:
no time, no randomness, no network, no unordered traversal.
Standard library only.
"""

import os


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "pitch.txt"), "r", encoding="utf-8") as f:
        pitch = f.read()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(pitch)
    os.chmod(out_path, 0o644)
    # Round-trip check: what landed on disk must equal what we read.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != pitch:
            raise RuntimeError("entry.txt does not match pitch.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
