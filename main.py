import os
import sys

# Gate mirrors RULES.txt: 1-200 chars, one line, not only whitespace.
LINE = "My Mac ignores case, Linux doesn't, so Config.json loaded for me and vanished for the 3 a.m. deploy while the whole team watched."

def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        print(f"gate fail: length {len(text)} not in 1-200", file=sys.stderr)
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate fail: not a single line", file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("gate fail: only whitespace", file=sys.stderr)
        sys.exit(1)
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    path = os.path.join(outdir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)

if __name__ == "__main__":
    main()
