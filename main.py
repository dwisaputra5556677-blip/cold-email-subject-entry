import os

ENTRY = (
    "Formula: [Their result] without [pain they hate] — [time]?\n"
    "Example: 12 extra bookings without more ad spend — 15 min Thursday?"
)

def validate(entry):
    assert 1 <= len(entry) <= 280, "gate 1-280 chars"
    assert len(entry.split()) < 40, "under 40 words total"
    assert "Formula:" in entry and "Example:" in entry

validate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
print(len(ENTRY), len(ENTRY.split()))
