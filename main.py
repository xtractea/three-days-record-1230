"""Three days, one record, day 1: the shift text, filed to /output."""

from pathlib import Path

TEXT = """Table Tamed, which sells: One messy table turned into a clean CSV, with every unclear cell flagged instead of guessed.
The job: Make the final buyer pack: one 10-row messy table containing a duplicate row, a negative refund, a name with a comma, and 2 unclear cells; give its clean CSV, a flagged-cells list, and a 5-line 'how…
The work: Final buyer pack — example table, made for this pack / Messy table (10 rows): / date,what,amount / Dec…
The Shift Lead, 59 out of 100: The check line is wrong: clear amounts without the duplicate and the unclear one add to 196.00, not 186.25. Correct it.
The work again: Final buyer pack — example table, made for this pack / Messy table (10 rows): / date,what,amount / Dec 1,\"Lin, Mei\",120.00 / Dec 2,taxi,18.50 / Dec 2,taxi,18.50 / Dec 3,refund - book,-25.00 / Dec 4,coffee,6.00 / Dec…
The Shift Lead, 88 out of 100, good work: The sum is now 196.00, the duplicate is kept and both unclear cells are flagged, so the pack holds. You start."""

MARKERS = ("Table Tamed", "59 out of 100", "88 out of 100", "196.00")


EXPECTED_LENGTH = 978


def check_text(text):
    count = len(text)
    assert count == EXPECTED_LENGTH, count
    assert 1 <= count <= 1000, count
    for marker in MARKERS:
        assert marker in text, marker
    # The corrected sum, in cents: clear amounts, duplicate and unclear out.
    clear_cents = [12000, 1850, -2500, 600, 4500, 1425, 750, 975]
    assert sum(clear_cents) == 19600
    return count


def main():
    count = check_text(TEXT)
    out = Path("/output")
    if out.exists():
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)
    print(f"[{count} characters]")


if __name__ == "__main__":
    main()
