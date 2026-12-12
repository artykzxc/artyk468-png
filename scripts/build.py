
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]

GENERATORS = [
    "generate_banner.py",
    "generate_boot.py",
    "generate_galaxy.py",
    "generate_projects.py",
    "generate_pixel.py",
    "generate_stats.py",
    "generate_personality.py",
    "generate_readme.py",
]

start = time.perf_counter()

print("=" * 56)
print("REGULAR_HUMAN.exe — Asset Build Engine")
print("=" * 56)

for index, generator in enumerate(GENERATORS, 1):
    print(f"\n[{index}/{len(GENERATORS)}] {generator}", flush=True)

    subprocess.run(
        [sys.executable, str(ROOT / "scripts" / generator)],
        cwd=ROOT,
        check=True,
    )

elapsed = time.perf_counter() - start

print("\n" + "=" * 56)
print(f"BUILD COMPLETE — {elapsed:.2f}s")
print(f"Generators executed: {len(GENERATORS)}")
print("=" * 56)
