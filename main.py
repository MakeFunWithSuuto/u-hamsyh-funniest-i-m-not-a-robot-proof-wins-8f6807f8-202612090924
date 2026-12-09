import os

ENTRY = "I skipped breakfast for the funeral ham; my stomach growled through grandma's moment of silence and the priest, to his credit, waited it out."

assert len(ENTRY.split()) <= 25 and len(ENTRY) <= 250

out_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)
