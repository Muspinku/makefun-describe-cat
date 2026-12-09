"""The Describe Your Cat in One Line entry for make.fun.

Writes exactly one line describing one specific cat (the champion, chosen
by an internal position-swapped pairwise tournament over 21 candidates) to
/output/entry.txt. Deterministic, stdlib-only, no network, no LLM calls
at runtime, no stdout.
"""

import os
import sys

ENTRY = (
    "Milo, my orange tabby with one torn ear and a kinked tail, steals my "
    "black gym socks at 3:47am, drags them to his water bowl, and glares "
    "at me like I drowned them."
)

BANNED_ADJECTIVES = (
    "cute",
    "adorable",
    "fluffy",
    "sweet",
    "funny",
    "silly",
    "crazy",
    "lovely",
)


def _check_shape(text):
    """Gate shape: one line, 1-200 UTF-8 chars, not only whitespace."""
    if not isinstance(text, str):
        raise ValueError("entry must be str")
    if not text or text != text.strip() or not text.strip():
        raise ValueError("entry must be non-empty, non-whitespace, unpadded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be exactly one line")
    if len(text) > 200:
        raise ValueError("entry exceeds 200 characters")
    return True


def _check_one_sentence(text):
    """Exactly one sentence: one period, at the end, no ! or ?."""
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence (one period, at the end)")
    if "!" in text or "?" in text:
        raise ValueError("entry must not contain ! or ?")
    return True


def _check_format(text):
    """Plain text only: no wrapper quotes, no markdown characters."""
    if text.startswith(('"', "'")) or text.endswith(('"', "'")):
        raise ValueError("entry must not be wrapped in outer quotes")
    if "*" in text or "#" in text or "_" in text:
        raise ValueError("entry must not contain markdown characters")
    return True


def _check_no_cliche(text):
    """No banned cliche adjectives (the PDF's blacklist)."""
    lowered = text.lower()
    for word in BANNED_ADJECTIVES:
        if word in lowered:
            raise ValueError("entry contains banned cliche adjective: " + word)
    return True


def _check_ascii(text):
    """Full ASCII so byte length equals character length."""
    try:
        text.encode("ascii")
    except UnicodeEncodeError:
        raise ValueError("entry must be ASCII")
    return True


def check_entry(text):
    """Run every gate check in order."""
    _check_shape(text)
    _check_one_sentence(text)
    _check_format(text)
    _check_no_cliche(text)
    _check_ascii(text)
    return True


def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    data = ENTRY.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as f:
        back = f.read()
    if back != data:
        raise ValueError("read-back mismatch")
    return 0


if __name__ == "__main__":
    sys.exit(main())
