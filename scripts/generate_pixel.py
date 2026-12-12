
from pathlib import Path
from html import escape
import json
import math
import random

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/pixel/pixel-universe.svg"

profile = json.loads(
    (ROOT / "data/profile.json").read_text(
        encoding="utf-8"
    )
)

username = escape(profile["identity"]["username"])

W, H = 1200, 480
rng = random.Random(2026)

stars = []
mountains = []
trees = []
clouds = []
auroras = []
meteors = []


# =========================================================
# STAR ENGINE
# =========================================================

for i in range(140):
    x = rng.randint(0, W)
    y = rng.randint(10, 270)
    size = rng.choice([2, 2, 3, 4])

    stars.append(f"""
    <rect x="{x}" y="{y}"
          width="{size}" height="{size}"
          fill="#dbeafe" class="star"
          style="animation-delay:-{rng.uniform(0, 6):.2f}s"/>
    """)


# =========================================================
# TERRAIN ENGINE
# =========================================================

def terrain(base, amplitude, color, seed):
    local = random.Random(seed)

    points = [(0, H)]

    for x in range(0, W + 1, 8):
        wave = (
            math.sin(x * .009 + seed) * .55
            + math.sin(x * .021) * .25
            + math.sin(x * .004) * .2
        )

        y = base + wave * amplitude
        y += local.uniform(-7, 7)
        y = round(y / 8) * 8

        points.append((x, y))

    points.append((W, H))

    coordinates = " ".join(
        f"{x},{y}" for x, y in points
    )

    return (
        f'<polygon points="{coordinates}" '
        f'fill="{color}"/>'
    )


mountains.append(
    terrain(270, 115, "#263a50", 1)
)

mountains.append(
    terrain(315, 85, "#1b303c", 2)
)

mountains.append(
    terrain(370, 50, "#132b2b", 3)
)


# =========================================================
# FOREST ENGINE
# =========================================================

for i in range(75):
    x = rng.randint(0, W)
    y = rng.randint(380, 440)

    # Leave room for the cabin
    if 490 < x < 720:
        continue

    scale = rng.uniform(.55, 1.5)

    trees.append(f"""
    <g transform="translate({x} {y}) scale({scale:.2f})">
      <rect x="-2" y="-5"
            width="4" height="17"
            fill="#594536"/>

      <path d="M0 -48 L-13 -24 H-7
               L-19 -10 H19
               L7 -24 H13 Z"
            fill="#0a201c"/>

      <path d="M0 -48 L0 -10 H19
               L7 -24 H13 Z"
            fill="#12382c"/>
    </g>
    """)


# =========================================================
# CLOUD ENGINE
# =========================================================

for i in range(7):
    x = rng.randint(0, W)
    y = rng.randint(40, 170)

    clouds.append(f"""
    <g class="cloud"
       style="animation-duration:{35 + i * 7}s;
              animation-delay:-{i * 8}s">

      <g transform="translate({x} {y})"
         fill="#cbd5e1" opacity=".09">

        <rect x="0" y="12" width="150" height="12"/>
        <rect x="20" y="0" width="100" height="12"/>
        <rect x="45" y="-12" width="45" height="12"/>

      </g>
    </g>
    """)


# =========================================================
# AURORA ENGINE
# =========================================================

for i in range(5):
    points = []

    for x in range(-20, W + 40, 20):
        y = (
            110
            + math.sin(x * .006 + i * .4) * 35
            + math.sin(x * .012) * 15
            + i * 8
        )

        points.append(f"{x},{y:.2f}")

    auroras.append(f"""
    <polyline
      points="{' '.join(points)}"
      fill="none"
      stroke="{'#4ade80' if i % 2 else '#67e8f9'}"
      stroke-width="{18 + i * 5}"
      opacity=".09"
      filter="url(#aurora-blur)"
      class="aurora-wave"
      style="animation-delay:-{i * 2}s"/>
    """)


# =========================================================
# METEOR ENGINE
# =========================================================

for i in range(4):
    x = rng.randint(200, 1100)
    y = rng.randint(20, 160)

    meteors.append(f"""
    <g class="meteor"
       style="animation-delay:{i * 6}s">

      <g transform="translate({x} {y})">
        <path d="M0 0 L45 -28"
              stroke="#dbeafe"
              stroke-width="2"/>

        <rect width="4" height="4"
              fill="#ffffff"/>
      </g>
    </g>
    """)


# =========================================================
# WORLD RENDERER
# =========================================================

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="{W}" height="{H}"
     viewBox="0 0 {W} {H}"
     role="img"
     aria-labelledby="title description">

  <title id="title">Pixel Universe</title>

  <desc id="description">
    A procedural pixel landscape with a small cabin,
    mountains, stars, aurora and a day-night cycle.
  </desc>

  <defs>

    <linearGradient id="night"
                    x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#030712"/>
      <stop offset="1" stop-color="#164e63"/>
    </linearGradient>

    <linearGradient id="day"
                    x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#60a5fa"/>
      <stop offset="1" stop-color="#fed7aa"/>
    </linearGradient>

    <linearGradient id="sunset"
                    x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#312e81"/>
      <stop offset="1" stop-color="#fb923c"/>
    </linearGradient>

    <filter id="aurora-blur">
      <feGaussianBlur stdDeviation="12"/>
    </filter>

    <filter id="window-glow">
      <feGaussianBlur stdDeviation="5"/>
    </filter>

    <clipPath id="frame">
      <rect width="{W}" height="{H}" rx="18"/>
    </clipPath>

  </defs>

  <style>

    text {{
      font-family: monospace;
    }}

    .day {{
      animation: daylight 60s linear infinite;
    }}

    @keyframes daylight {{
      0%, 100% {{ opacity: 0; }}
      20%, 55% {{ opacity: 1; }}
      75% {{ opacity: 0; }}
    }}

    .sunset {{
      animation: sunset 60s linear infinite;
    }}

    @keyframes sunset {{
      0%, 100% {{ opacity: 0; }}
      12%, 65% {{ opacity: .85; }}
      25%, 45%, 80% {{ opacity: 0; }}
    }}

    .night-objects {{
      animation: nighttime 60s linear infinite;
    }}

    @keyframes nighttime {{
      0%, 100% {{ opacity: 1; }}
      20%, 65% {{ opacity: 0; }}
      85% {{ opacity: 1; }}
    }}

    .star {{
      animation: twinkle 4s ease-in-out infinite;
    }}

    @keyframes twinkle {{
      0%, 100% {{ opacity: .2; }}
      50% {{ opacity: .9; }}
    }}

    .cloud {{
      animation: drift 45s linear infinite;
    }}

    @keyframes drift {{
      from {{ transform: translateX(-1400px); }}
      to {{ transform: translateX(1400px); }}
    }}

    .aurora-wave {{
      animation: aurora 9s ease-in-out infinite;
    }}

    @keyframes aurora {{
      0%, 100% {{ opacity: .08; }}
      50% {{ opacity: .3; }}
    }}

    .meteor {{
      animation: meteor 24s linear infinite;
      opacity: 0;
    }}

    @keyframes meteor {{
      0% {{
        opacity: 0;
        transform: translate(80px,-50px);
      }}
      2% {{ opacity: 1; }}
      6%, 100% {{
        opacity: 0;
        transform: translate(-180px,110px);
      }}
    }}

    .window {{
      animation: window 5s ease-in-out infinite;
    }}

    @keyframes window {{
      0%, 100% {{ opacity: .7; }}
      50% {{ opacity: 1; }}
    }}

    .cursor {{
      animation: blink 1.2s steps(1) infinite;
    }}

    @keyframes blink {{
      50% {{ opacity: 0; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      * {{ animation: none !important; }}
      .day, .sunset, .meteor {{ opacity: 0; }}
      .night-objects {{ opacity: 1; }}
    }}

  </style>

  <g clip-path="url(#frame)">

    <!-- Sky layers -->

    <rect width="{W}" height="{H}"
          fill="url(#night)"/>

    <rect class="day"
          width="{W}" height="{H}"
          fill="url(#day)"/>

    <rect class="sunset"
          width="{W}" height="{H}"
          fill="url(#sunset)"/>

    <!-- Night objects -->

    <g class="night-objects">

      {''.join(stars)}

      <circle cx="990" cy="105"
              r="36" fill="#e2e8f0"
              opacity=".9"/>

      <circle cx="1003" cy="93"
              r="33" fill="#081626"/>

      {''.join(auroras)}
      {''.join(meteors)}

    </g>

    <!-- Clouds -->

    {''.join(clouds)}

    <!-- Mountain layers -->

    {''.join(mountains)}

    <!-- Ground -->

    <path d="M0 425
             Q300 390 600 415
             T1200 420
             V480 H0 Z"
          fill="#0a1c1b"/>

    <!-- Forest -->

    {''.join(trees)}

    <!-- Cabin -->

    <g transform="translate(550 335)"
       shape-rendering="crispEdges">

      <!-- Chimney -->

      <rect x="85" y="-24"
            width="16" height="42"
            fill="#4b5563"/>

      <!-- Walls -->

      <rect x="0" y="30"
            width="120" height="70"
            fill="#70503b"/>

      <!-- Roof -->

      <path d="M-14 35 L60 -18 L134 35 Z"
            fill="#263238"/>

      <path d="M-14 35 L60 -18 L60 -7 L0 35 Z"
            fill="#52616b"/>

      <!-- Door -->

      <rect x="51" y="58"
            width="24" height="42"
            fill="#302b28"/>

      <rect x="69" y="78"
            width="3" height="3"
            fill="#fbbf24"/>

      <!-- Window glow -->

      <rect class="window"
            x="10" y="43"
            width="30" height="25"
            fill="#fbbf24"
            opacity=".5"
            filter="url(#window-glow)"/>

      <rect x="12" y="45"
            width="26" height="22"
            fill="#fcd34d"/>

      <path d="M25 45V67 M12 56H38"
            stroke="#594536"
            stroke-width="3"/>

      <!-- Computer window -->

      <rect x="83" y="45"
            width="26" height="22"
            fill="#0f172a"/>

      <rect x="88" y="49"
            width="16" height="12"
            fill="#4ade80"
            opacity=".7"/>

      <rect class="cursor"
            x="92" y="53"
            width="3" height="5"
            fill="#d1fae5"/>

      <!-- Foundation -->

      <rect x="-5" y="100"
            width="130" height="8"
            fill="#374151"/>

    </g>

    <!-- HUD -->

    <text x="28" y="35"
          font-size="17"
          letter-spacing="3"
          fill="#e2e8f0">
      PIXEL UNIVERSE
    </text>

    <text x="28" y="57"
          font-size="11"
          fill="#94a3b8">
      A little corner of the digital world.
    </text>

    <text x="1170" y="35"
          text-anchor="end"
          font-size="12"
          fill="#e2e8f0">
      WORLD SEED: 2026
    </text>

    <text x="28" y="455"
          font-size="11"
          fill="#94a3b8">
      {username} / HUMAN HABITAT
    </text>

    <text x="1170" y="455"
          text-anchor="end"
          font-size="11"
          fill="#4ade80">
      SOMEWHERE, SOMEONE IS LEARNING_
    </text>

  </g>

  <rect x="1" y="1"
        width="{W - 2}" height="{H - 2}"
        rx="17" fill="none"
        stroke="#4ade80"
        stroke-opacity=".2"/>

</svg>
"""

OUTPUT.parent.mkdir(
    parents=True,
    exist_ok=True
)

OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Pixel Universe initialized")
print(f"[ OK ] {len(stars)} stars generated")
print(f"[ OK ] {len(mountains)} terrain layers generated")
print(f"[ OK ] {len(trees)} trees generated")
print(f"[ OK ] {len(clouds)} cloud systems generated")
print(f"[ OK ] {len(auroras)} aurora layers generated")
print(f"[ OK ] {len(meteors)} meteor systems generated")
print("[ OK ] Human habitat constructed")
print("[ OK ] 60-second day-night cycle initialized")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
