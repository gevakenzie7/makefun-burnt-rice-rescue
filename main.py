"""Save the Burnt Rice: A Three-Step Kitchen Rescue ($2/3, make.fun).

Recall (type 1 rescue recipe, playbook section 42): a large saved
fraction (the top two-thirds, the scorched third left behind), explicit
minute clocks, an exact stopping distance above the crust, and a
physical why inside every step. Exactly three steps, tools already in
the kitchen, zero humour for a rescue brief. The entry text is 270 of
the 280-character cap.
"""
import os

ENTRY = (
    "1. Heat off, lid on, hands off 5 minutes—stirring mixes char "
    "through good rice. 2. Lift the top two-thirds into a warm bowl, "
    "stopping 2cm above the scorched layer. 3. Damp towel over the "
    "bowl 5 minutes, then fork-fluff: smell trapped, grains separate, "
    "crust left behind."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
