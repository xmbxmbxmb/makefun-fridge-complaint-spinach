# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'You shove 3 slimy spinach bags beside sour milk at 38°F, leave a dried salsa ring on shelf 2, and slam my seal at 1:15 AM; keep starving my coils and I’ll thaw your whole freezer.'
assert 1 <= len(ENTRY) <= 280

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# Revision alpha for makefun-fridge-complaint-spinach.
# End of entry.
# Revision alpha for makefun-fridge-complaint-spinach.
# Revision beta for makefun-fridge-complaint-spinach.
# Revision beta for makefun-fridge-complaint-spinach.
