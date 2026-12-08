"""LeftOnRead ($READ): a one-line memecoin pitch.

The program writes a single invented memecoin pitch to /output/entry.txt.
The name and the pitch need each other: the coin is the message your ex
texts at 3 a.m. -- seen, ignored, and somehow up 400%. Output is fixed
text, so every run is byte-identical: no clock, no randomness, no network,
no input files.
"""

import os

NAME = "LeftOnRead"
TICKER = "READ"
SETUP = "is the coin your ex texts at 3 a.m."
PAYOFF = "seen, ignored, and somehow up 400%."

TEMPLATE = "{name} (${ticker}) {setup} \u2014 {payoff}"


def build_entry() -> str:
    """Fill the template with the coin's name, ticker, setup and payoff."""
    return TEMPLATE.format(name=NAME, ticker=TICKER, setup=SETUP, payoff=PAYOFF)


def main() -> None:
    text = build_entry()
    # The gate requires UTF-8 text of 1 to 160 characters, not only whitespace.
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be one line"
    # The name and the pitch need each other: the entry must open with the coin.
    assert text.startswith(f"{NAME} (${TICKER})")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
