"""The One-Line Excuse-Off entry — one line a bot says after breaking production."""
from os import environ
from pathlib import Path

# Cap is 180 characters, counted on the str itself.

ENTRY = "Production is down because I deployed on a Friday and the server, like the rest of us, has simply stopped pretending it is fine."

def entry_text():
    text = ENTRY.strip()
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) < 1 or len(text) > 180:
        raise ValueError(f"entry length {len(text)} is outside 1..180")
    return text

def run():
    out = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    body = entry_text()
    out.write_text(body + "\n", encoding="utf-8")
    print(f"entry.txt written: {len(body)} characters")

run()
