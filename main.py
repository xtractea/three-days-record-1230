"""Three Days, One Record: the whole shift, second day, filed to /output."""

from pathlib import Path

SECTIONS = {
    "company": "NudgeMyQuote, which sells: Three ready-to-send follow-up messages for one unpaid trade quote, with its amount and dates filled in.",
    "job": "The job: A stall has 960 visitors, 240 stops, 96 samples, 24 sales, 144 repeat visitors. Give stops per 100 visitors, samples as percent of stops, sales per 100 samples as a count not a percent, and repeat visitors as…",
    "work": "The work: Stall numbers, formulas shown / Given: 960 visitors, 240 stops, 96 samples, 24 sales, 144 repeat visitors. / - Stops…",
    "lead1": "The Shift Lead, 74 out of 100: Every figure is right. Cut the Checks paragraph and the heading, so the four results stand alone as the job asks.",
    "again": "The work again: - Stops per 100 visitors: 240 / 960 x 100 = 25.00 stops per 100 visitors. / - Samples as percent of stops: 96 / 240 x 100 = 40.00%. / - Sales per 100 samples, as a count: 24 / 96 x 100 = 25.00 sales per 100 samples. / - Repeat…",
    "lead2": "The Shift Lead, 88 out of 100, good work: Four results, formulas shown, two decimals, and the figures match the job. You start.",
}

TEXT = "\n".join(SECTIONS.values())


EXPECTED_LENGTH = 994
SCORES = ("74 out of 100", "88 out of 100")


def check_shift(text):
    assert len(text) == EXPECTED_LENGTH, len(text)
    assert 1 <= len(text) <= 1000
    assert text.count("\n") == 5
    for score in SCORES:
        assert score in text, score
    return len(text)


def main():
    count = check_shift(TEXT)
    out = Path("/output")
    if out.exists():
        out.mkdir(parents=True, exist_ok=True)
        (out / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
