
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]

profile = json.loads(
    (ROOT / "data/profile.json").read_text(encoding="utf-8")
)

theme = profile["theme"]
identity = profile["identity"]

OUTPUT = ROOT / "assets/animations/boot-sequence.svg"

primary = theme["primary"]
secondary = theme["secondary"]
background = theme["background"]
surface = theme["surface"]
muted = theme["muted"]
warning = theme["warning"]
foreground = theme["text"]

username = escape(identity["username"])

modules = [
    ("Human identity", "DETECTED"),
    ("Curiosity engine", "ONLINE"),
    ("Knowledge database", "EXPANDING"),
    ("Science interface", "CONNECTED"),
    ("Linux environment", "READY"),
    ("Creative experiments", "LOADED"),
    ("Perfection module", "NOT INSTALLED"),
    ("Learning service", "RUNNING"),
]

rows = []

for i, (name, status) in enumerate(modules):
    y = 135 + i * 32
    delay = i * 0.65
    color = warning if i == 6 else primary

    rows.append(f"""
    <g class="boot-row"
       style="animation-delay:{delay}s">

      <circle cx="48" cy="{y - 5}" r="3"
              fill="{color}"/>

      <text x="65" y="{y}"
            fill="{foreground}"
            font-size="16">
        {escape(name)}
      </text>

      <line x1="350" y1="{y - 5}"
            x2="880" y2="{y - 5}"
            stroke="{muted}"
            stroke-dasharray="2 8"
            opacity=".18"/>

      <text x="1050" y="{y}"
            text-anchor="end"
            font-size="14"
            fill="{color}">
        [{escape(status)}]
      </text>

    </g>
    """)

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="1100" height="500"
     viewBox="0 0 1100 500"
     role="img"
     aria-labelledby="title">

  <title id="title">
    Human OS boot sequence
  </title>

  <defs>
    <linearGradient id="progress">
      <stop offset="0" stop-color="{primary}"/>
      <stop offset="1" stop-color="{secondary}"/>
    </linearGradient>

    <pattern id="scanlines"
             width="4" height="4"
             patternUnits="userSpaceOnUse">
      <path d="M0 0H4"
            stroke="{primary}"
            opacity=".025"/>
    </pattern>
  </defs>

  <style>
    text {{
      font-family: monospace;
    }}

    .boot-row {{
      animation: appear .45s ease-out both;
    }}

    @keyframes appear {{
      from {{
        opacity: 0;
        transform: translateX(-8px);
      }}
      to {{
        opacity: 1;
        transform: translateX(0);
      }}
    }}

    .progress {{
      transform-origin: 40px 0;
      animation: loading 5.5s ease-out both;
    }}

    @keyframes loading {{
      from {{ transform: scaleX(0); }}
      to {{ transform: scaleX(1); }}
    }}

    .complete {{
      animation: appear .5s 5.5s both;
    }}

    .cursor {{
      animation: blink 1s steps(1) infinite;
    }}

    @keyframes blink {{
      50% {{ opacity: 0; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .boot-row, .progress, .complete, .cursor {{
        animation: none;
      }}
    }}
  </style>

  <rect width="1100" height="500"
        rx="16" fill="{background}"/>

  <rect x="1" y="1"
        width="1098" height="498"
        rx="15" fill="none"
        stroke="{primary}"
        stroke-opacity=".2"/>

  <rect width="1100" height="44"
        rx="16" fill="{surface}"/>

  <circle cx="24" cy="22" r="5" fill="#ff5f57"/>
  <circle cx="43" cy="22" r="5" fill="#febc2e"/>
  <circle cx="62" cy="22" r="5" fill="#28c840"/>

  <text x="550" y="27"
        text-anchor="middle"
        font-size="13" fill="{muted}">
    {username}@human-os — boot.log
  </text>

  <text x="40" y="83"
        font-size="25"
        font-weight="bold"
        fill="{primary}">
    HUMAN BIOS v3.0
  </text>

  <text x="1050" y="82"
        text-anchor="end"
        font-size="12"
        fill="{muted}">
    CURIOSITY TERMINAL
  </text>

  <path d="M40 100H1060"
        stroke="{primary}"
        opacity=".2"/>

  {''.join(rows)}

  <rect x="40" y="395"
        width="1020" height="9"
        rx="4" fill="{surface}"/>

  <rect class="progress"
        x="40" y="395"
        width="1020" height="9"
        rx="4" fill="url(#progress)"/>

  <g class="complete">

    <text x="40" y="435"
          font-size="17"
          fill="{primary}">
      BOOT COMPLETE — READY TO LEARN
    </text>

    <text x="40" y="465"
          font-size="13"
          fill="{muted}">
      No expert mode. Just curiosity.
    </text>

    <rect class="cursor"
          x="295" y="452"
          width="8" height="16"
          fill="{primary}"/>

    <text x="1060" y="435"
          text-anchor="end"
          font-size="14"
          fill="{primary}">
      100%
    </text>

  </g>

  <rect width="1100" height="500"
        rx="16" fill="url(#scanlines)"/>

</svg>
"""

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Human BIOS initialized")
print(f"[ OK ] {len(modules)} boot modules loaded")
print("[ OK ] Sequential animation generated")
print("[ OK ] Progress engine generated")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
