
from pathlib import Path
from html import escape
import json
import random
import math


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "data" / "profile.json"
OUTPUT = ROOT / "assets" / "banners" / "human-core.svg"

profile = json.loads(CONFIG.read_text(encoding="utf-8"))
identity = profile["identity"]
theme = profile["theme"]

username = escape(identity["username"])
alias = escape(identity["alias"])
subtitle = escape(identity["subtitle"])
status = escape(identity["status"])

bg = theme["background"]
primary = theme["primary"]
secondary = theme["secondary"]
muted = theme["muted"]
foreground = theme["text"]

WIDTH = 1200
HEIGHT = 420

rng = random.Random(42)

stars = []

for i in range(100):
    x = rng.randint(10, WIDTH - 10)
    y = rng.randint(10, HEIGHT - 10)
    radius = rng.uniform(0.4, 1.6)
    duration = rng.uniform(2, 7)
    delay = rng.uniform(0, 5)

    stars.append(f"""
    <circle cx="{x}" cy="{y}" r="{radius:.2f}"
            fill="{primary}" opacity=".3">
      <animate attributeName="opacity"
               values=".1;.65;.1"
               dur="{duration:.2f}s"
               begin="-{delay:.2f}s"
               repeatCount="indefinite"/>
    </circle>
    """)

particles = []

for i in range(32):
    angle = math.tau * i / 32
    radius = 138
    x = 250 + math.cos(angle) * radius
    y = 210 + math.sin(angle) * radius

    particles.append(f"""
    <circle cx="{x:.2f}" cy="{y:.2f}"
            r="{3 if i % 4 == 0 else 1.4}"
            fill="{primary}"
            opacity="{0.9 if i % 4 == 0 else 0.3}"/>
    """)

messages = profile["messages"]
message_duration = 4
total_duration = len(messages) * message_duration

message_nodes = []

for index, message in enumerate(messages):
    begin = index * message_duration

    message_nodes.append(f"""
    <text x="465" y="292" class="message" opacity="0">
      &gt; {escape(message)}
      <animate attributeName="opacity"
               values="0;1;1;0;0"
               keyTimes="0;0.02;0.12;0.142;1"
               dur="{total_duration}s"
               begin="{begin}s"
               repeatCount="indefinite"/>
    </text>
    """)

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}" height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}"
     role="img"
     aria-labelledby="title description">

  <title id="title">{alias}</title>
  <desc id="description">
    Animated profile banner for {username}.
    An ordinary human with a curious mind.
  </desc>

  <defs>
    <radialGradient id="ambient">
      <stop offset="0" stop-color="{primary}"
            stop-opacity=".12"/>
      <stop offset="1" stop-color="{bg}"
            stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="background"
                    x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{bg}"/>
      <stop offset="1" stop-color="#101e25"/>
    </linearGradient>

    <pattern id="grid"
             width="32" height="32"
             patternUnits="userSpaceOnUse">
      <path d="M32 0H0V32"
            fill="none"
            stroke="{primary}"
            stroke-width=".5"
            opacity=".08"/>
    </pattern>

    <filter id="glow">
      <feGaussianBlur stdDeviation="3"
                      result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <clipPath id="frame">
      <rect width="1200" height="420" rx="20"/>
    </clipPath>
  </defs>

  <style>
    text {{
      font-family: "DejaVu Sans Mono", monospace;
    }}

    .label {{
      font-size: 12px;
      letter-spacing: 3px;
      fill: {muted};
    }}

    .message {{
      font-size: 16px;
      fill: {primary};
    }}

    .cursor {{
      animation: blink 1.2s steps(1) infinite;
    }}

    @keyframes blink {{
      50% {{ opacity: 0; }}
    }}

    .pulse {{
      animation: pulse 4s ease-in-out infinite;
      transform-origin: 250px 210px;
    }}

    @keyframes pulse {{
      0%, 100% {{ opacity: .5; }}
      50% {{ opacity: 1; }}
    }}

    .orbit {{
      animation: rotate 32s linear infinite;
      transform-origin: 250px 210px;
    }}

    @keyframes rotate {{
      to {{ transform: rotate(360deg); }}
    }}

    .scan {{
      animation: scan 8s linear infinite;
    }}

    @keyframes scan {{
      from {{ transform: translateY(-20px); }}
      to {{ transform: translateY(440px); }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .cursor, .pulse, .orbit, .scan {{
        animation: none;
      }}

      .scan, .message, .stars {{
        display: none;
      }}
    }}
  </style>

  <g clip-path="url(#frame)">
    <rect width="1200" height="420"
          fill="url(#background)"/>

    <rect width="1200" height="420"
          fill="url(#grid)"/>

    <circle cx="250" cy="210" r="240"
            fill="url(#ambient)"/>

    <g class="stars">
      {''.join(stars)}
    </g>

    <g fill="none" stroke="{primary}">
      <circle cx="250" cy="210" r="155"
              opacity=".12"/>

      <circle cx="250" cy="210" r="120"
              stroke-dasharray="2 8"
              opacity=".5"/>

      <circle cx="250" cy="210" r="86"
              opacity=".2"/>

      <ellipse cx="250" cy="210"
               rx="145" ry="54"
               transform="rotate(-35 250 210)"
               opacity=".45"/>

      <ellipse cx="250" cy="210"
               rx="145" ry="54"
               transform="rotate(35 250 210)"
               opacity=".45"/>
    </g>

    <g class="orbit">
      {''.join(particles)}

      <circle cx="250" cy="72" r="5"
              fill="{secondary}"
              filter="url(#glow)"/>
    </g>

    <g class="pulse">
      <circle cx="250" cy="210" r="54"
              fill="{primary}"
              fill-opacity=".05"
              stroke="{primary}"
              stroke-width="1.5"/>

      <text x="250" y="226"
            font-size="48"
            text-anchor="middle"
            fill="{primary}"
            filter="url(#glow)">?_</text>
    </g>

    <path d="M400 80V340"
          stroke="{primary}" opacity=".15"/>

    <text x="465" y="105" class="label">
      HELLO, WORLD.
    </text>

    <text x="460" y="178"
          font-size="70"
          font-weight="bold"
          fill="{foreground}">
      {username}
    </text>

    <text x="465" y="216"
          font-size="23"
          letter-spacing="3"
          fill="{primary}">
      {alias}
    </text>

    <text x="465" y="250"
          font-size="17"
          fill="{muted}">
      {subtitle}
    </text>

    {''.join(message_nodes)}

    <rect class="cursor"
          x="465" y="311"
          width="10" height="17"
          fill="{primary}"/>

    <circle cx="488" cy="352" r="4"
            fill="{primary}"/>

    <text x="502" y="357"
          font-size="12"
          letter-spacing="2"
          fill="{primary}">
      {status.upper()}
    </text>

    <text x="1155" y="35"
          text-anchor="end"
          class="label">
      HUMAN CORE / V3
    </text>

    <text x="35" y="390"
          font-size="10"
          letter-spacing="2"
          fill="{muted}">
      CURIOSITY TERMINAL
    </text>

    <text x="1165" y="390"
          text-anchor="end"
          font-size="10"
          letter-spacing="2"
          fill="{muted}">
      SYSTEM STATUS: UNFINISHED
    </text>

    <rect class="scan"
          width="1200" height="2"
          fill="{primary}" opacity=".08"/>

    <rect x="1" y="1"
          width="1198" height="418"
          rx="19"
          fill="none"
          stroke="{primary}"
          stroke-opacity=".2"/>
  </g>
</svg>
"""

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Profile configuration loaded")
print("[ OK ] Orbital system generated")
print("[ OK ] Particle field generated")
print("[ OK ] Animation engine initialized")
print(f"[ OK ] Banner saved: {OUTPUT.relative_to(ROOT)}")
