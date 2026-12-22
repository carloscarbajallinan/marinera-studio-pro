import json
from pathlib import Path

base = Path(r"C:\Users\LENOVO\.gemini\antigravity\brain")
sub_id = "6fbbb47e-cf6b-4f66-9180-97460c5a802c"
p = base / sub_id / ".system_generated" / "logs" / "transcript.jsonl"
print(f"Exists: {p.exists()}")
if p.exists():
    with open(p, "r", encoding="utf-8") as f:
        for idx, line in enumerate(f):
            d = json.loads(line)
            print(f"Step {d.get('step_index')}: {d.get('type')} | Status: {d.get('status')}")

# Also check brain dir for any jpg files
brain_main = base / "6550c5ed-6006-4cb3-957c-5bdc5bb28494"
print("\nFiles in brain_main:")
for j in brain_main.glob("*.jpg"):
    print(f" - {j.name} ({j.stat().st_size / 1024:.1f} KB)")
