import os

ENTRY = """Golden Hour Orchard (10 ml, original inspired-by blend, not J'adore's formula)
Base first in a clean glass vial: musk 4 drops, vanilla 3, cedar 2, blackberry 2; swirl 30 seconds.
Heart next: jasmine 5 drops, lily-of-the-valley 4, tuberose 3, freesia 3, rose 3, orchid 2, plum 2, violet 2. Roll the vial between your palms 1 minute; rest 10 minutes.
Top last: pear 4 drops, melon 3, magnolia 3, peach 3, mandarin 4, bergamot 4. Add 7 ml perfumer's alcohol (or 190-proof vodka) and 1 ml distilled water; cap and shake 20 seconds.
Macerate in a dark, cool cupboard 14 days, shaking daily. Sniff on day 7: add 1 drop bergamot if dull, 1 drop vanilla if sharp. Strain if cloudy into a spray bottle.
Patch-test: 1 spray inside the elbow, wait 24 hours; skip if red or itchy. Keep off broken skin, away from flame and eyes. Bright pear-citrus over creamy flowers; use within 6 months.
"""


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

