"""Filter Mercy: a coffee machine's deadpan Monday-morning excuse.

Most slow-machine jokes blame the machine: the pump is tired, the beans
are staging a protest, the water has not had its own coffee yet. This one
flips the accusation. The machine is not failing to hurry; it is refusing
to hurry, on purpose, as an act of mercy. Every second it withholds is a
second Monday has not officially begun for the person standing in front
of it, mug in hand, still technically in the weekend.

The filter is the perfect witness for that claim. A filter's whole job is
letting things through slowly, holding back what should not reach the cup
while the good part drips past. So when the machine says even its filter
has more mercy than an early Monday, the comparison is doing quiet work:
the slowest, most patient part of the machine is still kinder than the
alternative it is protecting you from. Rushing would not be efficiency.
Rushing would be cruelty with a faster pour.

The delivery stays flat and unbothered, because a machine that is doing
you a favour does not apologise for it. It just keeps dripping, serenely,
while Monday waits outside the kitchen door a little longer.
"""

import os

LINE = "I could rush, but then your Monday starts sooner, and even my filter has more mercy than that."


def write_entry(output_dir: str) -> str:
    """Write the excuse line, with a trailing newline, into output_dir."""
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    return entry_path


def main() -> None:
    # The bounty caps the excuse at 160 characters; fail loudly rather
    # than silently submitting an over-long line the judges would drop.
    if len(LINE) > 160:
        raise ValueError(f"entry line is {len(LINE)} characters, over the 160 limit")
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    print(LINE)


if __name__ == "__main__":
    main()
