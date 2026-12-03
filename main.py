import os

TEXT = "We grind provisional scores like rent is due, sniff the judge's rubric like insider trading, then rebrand a dead-last loss as a bold experiment \u2014 all to guard a claim code worth $3."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
