
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]

TASKS = [
    ("Repository synchronization",
     "scripts/collectors/github.py"),

    ("Activity synchronization",
     "scripts/collectors/activity.py"),

    ("Visual engine",
     "scripts/build.py"),
]

start = time.perf_counter()

print("=" * 60)
print("REGULAR_HUMAN.exe — Synchronization Engine")
print("=" * 60)

for i, (name, script) in enumerate(TASKS, 1):

    print(
        f"\n[{i}/{len(TASKS)}] {name}",
        flush=True
    )

    subprocess.run(
        [sys.executable, str(ROOT / script)],
        cwd=ROOT,
        check=True,
    )

elapsed = time.perf_counter() - start

print("\n" + "=" * 60)
print("SYNCHRONIZATION COMPLETE")
print(f"Elapsed time: {elapsed:.2f}s")
print("=" * 60)

