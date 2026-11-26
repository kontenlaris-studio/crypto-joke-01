"""Laugh Track: The Crypto Trading Joke Contest — one-liner entry.

The line is a crypto trading joke: a liquidation email that arrives at 4am
and opens with "Dear valued trader", as if the exchange and the trader were
still on speaking terms. One concrete scene, one hyper-specific detail (4am),
and the joke grows from a real trading mechanism — liquidation emails really
do arrive with formal greetings — pushed into a breakup. The punch lands in
the final clause, where the formal greeting becomes the joke: politeness
after the money is already gone.
"""

import os

ENTRY = (
    'The liquidation email arrived at 4am and started with '
    '"Dear valued trader" like we were still on speaking terms.'
)


def main() -> None:
    assert len(ENTRY) < 200, "entry must stay under the 200-character cap"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
