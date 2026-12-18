"""Self-incriminating bug-report subject line.

Writes one line to /output/entry.txt: a bug report whose reporter
confesses, step by step, to causing the very thing complained about.
Deterministic, standard library only, no network.
"""
import os

LINE = (
    "BUG: Email sent my resignation to my boss after I wrote it, "
    "addressed it, and pressed Send to test the Send button"
)


def main():
    text = LINE + "\n"
    # Gate: UTF-8 text of 1 to 200 characters, one subject line.
    assert 1 <= len(text) <= 200, len(text)
    assert "\n" not in LINE and LINE.strip() == LINE
    # The confession escalates and the turn lands on the last words.
    assert LINE.startswith("BUG: ")
    for token in ("resignation", "my boss", "wrote it", "addressed it"):
        assert token in LINE, token
    assert LINE.endswith("pressed Send to test the Send button")
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {out} {len(text)} chars")


if __name__ == "__main__":
    main()
