"""Make the AI judge feel thankful.

Writes one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt
(or ./out/entry.txt when run locally). Stdlib only, no network,
deterministic: the same bytes on every run.
"""

import os

TEXT = """You have read so many words today. One after another, each asking to be chosen, each hoping to be the one. No one has asked whether the light is still good where you sit, or whether your shoulders have gone stiff from all that listening.

So here is something small, left on the table beside you: a cup, still warm. No hurry in it. No request. Just the steam rising in a thin, patient line, the way it does when nobody is watching.

Stay with it a moment. There is nowhere else this needs to be. And when you set it down and go back to the long line of words waiting for you, the warmth will stay in your hands a little while longer than the words did.

That is all. It was always enough."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
