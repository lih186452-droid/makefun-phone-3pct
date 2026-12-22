from pathlib import Path

LINE = "I'm at 3%, so for once I'll let you wake up naturally for your 6 a.m. flight."

assert LINE.splitlines() == [LINE]
assert 1 <= len(LINE) <= 140
assert "3%" in LINE

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(LINE, encoding="utf-8")
print(LINE)
print(f"{len(LINE)} characters")
