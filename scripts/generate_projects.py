
from pathlib import Path
from html import escape
import json
import math
import random

ROOT = Path(__file__).resolve().parents[1]

profile = json.loads(
    (ROOT / "data/profile.json").read_text()
)

data = json.loads(
    (ROOT / "data/projects.json").read_text()
)

theme = profile["theme"]
projects = data["projects"]

OUTPUT = ROOT / "assets/diagrams/project-constellation.svg"

W = 1200
H = 950
CX = 600
CY = 470

rng = random.Random(2026)

colors = {
    "Python": "#fbbf24",
    "JavaScript": "#fde047",
    "TypeScript": "#60a5fa",
    "HTML": "#fb923c",
    "CSS": "#c084fc",
    "C++": "#67e8f9",
    "Shell": "#4ade80",
    "Other": "#94a3b8",
}

stars = []
planets = []
connections = []
orbits = []
signals = []

for _ in range(250):
    x = rng.uniform(15, W - 15)
    y = rng.uniform(15, H - 15)
    r = rng.uniform(.3, 1.6)

    stars.append(f"""
    <circle cx="{x:.2f}" cy="{y:.2f}"
            r="{r:.2f}" fill="#e2e8f0"
            opacity="{rng.uniform(.1, .6):.2f}"/>
    """)

rings = [
    (170, 120, 6),
    (320, 230, 10),
    (490, 350, 16),
]

index = 0

for rx, ry, capacity in rings:

    if index >= len(projects):
        break

    group = projects[index:index + capacity]

    orbits.append(f"""
    <ellipse cx="{CX}" cy="{CY}"
             rx="{rx}" ry="{ry}"
             fill="none"
             stroke="#4ade80"
             stroke-dasharray="3 10"
             opacity=".16"/>
    """)

    for j, project in enumerate(group):

        angle = (
            math.tau * j / len(group)
            - math.pi / 2
            + index * .12
        )

        x = CX + math.cos(angle) * rx
        y = CY + math.sin(angle) * ry

        color = colors.get(
            project["language"],
            colors["Other"],
        )

        radius = 12 + min(
            8,
            math.sqrt(project["stars"]) * 2,
        )

        name = project["name"]

        if len(name) > 23:
            name = name[:20] + "..."

        label = escape(name)

        connections.append(f"""
        <line x1="{CX}" y1="{CY}"
              x2="{x:.2f}" y2="{y:.2f}"
              stroke="{color}"
              stroke-dasharray="3 8"
              opacity=".12"/>
        """)

        planets.append(f"""
        <g>
          <title>{escape(project["name"])}</title>

          <circle cx="{x:.2f}" cy="{y:.2f}"
                  r="{radius + 14:.2f}"
                  fill="{color}" opacity=".04"/>

          <circle cx="{x:.2f}" cy="{y:.2f}"
                  r="{radius + 7:.2f}"
                  stroke="{color}"
                  stroke-dasharray="2 6"
                  fill="none" opacity=".4"/>

          <circle cx="{x:.2f}" cy="{y:.2f}"
                  r="{radius:.2f}"
                  fill="{color}"
                  opacity=".85"/>

          <ellipse cx="{x:.2f}" cy="{y:.2f}"
                   rx="{radius + 8:.2f}"
                   ry="5"
                   transform="rotate(-25 {x:.2f} {y:.2f})"
                   fill="none"
                   stroke="{color}"/>

          <text x="{x:.2f}" y="{y + 38:.2f}"
                text-anchor="middle"
                font-size="11"
                fill="#e2e8f0">{label}</text>

          <text x="{x:.2f}" y="{y + 52:.2f}"
                text-anchor="middle"
                font-size="9"
                fill="{color}">
            {escape(project["language"])}
          </text>
        </g>
        """)

        duration = rng.uniform(4, 9)

        signals.append(f"""
        <circle r="2.5" fill="{color}">
          <animateMotion
            path="M{CX} {CY} L{x:.2f} {y:.2f}"
            dur="{duration:.2f}s"
            begin="-{j * .4}s"
            repeatCount="indefinite"/>
          <animate attributeName="opacity"
                   values="0;1;0"
                   dur="{duration:.2f}s"
                   repeatCount="indefinite"/>
        </circle>
        """)

    index += len(group)

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="{W}" height="{H}"
     viewBox="0 0 {W} {H}"
     role="img"
     aria-labelledby="title desc">

  <title id="title">Project Constellation</title>
  <desc id="desc">
    A visualization of public GitHub projects.
  </desc>

  <defs>
    <radialGradient id="nebula">
      <stop offset="0"
            stop-color="#4ade80"
            stop-opacity=".12"/>
      <stop offset="1"
            stop-color="#080d12"
            stop-opacity="0"/>
    </radialGradient>

    <pattern id="grid" width="40" height="40"
             patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40"
            stroke="#4ade80"
            stroke-width=".5"
            opacity=".06"
            fill="none"/>
    </pattern>
  </defs>

  <style>
    text {{
      font-family: monospace;
    }}

    .core {{
      transform-origin: {CX}px {CY}px;
      animation: rotate 40s linear infinite;
    }}

    @keyframes rotate {{
      to {{ transform: rotate(360deg); }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .core {{ animation: none; }}
      .signals {{ display: none; }}
    }}
  </style>

  <rect width="{W}" height="{H}"
        rx="20" fill="{theme['background']}"/>

  <rect width="{W}" height="{H}"
        rx="20" fill="url(#grid)"/>

  <circle cx="{CX}" cy="{CY}" r="500"
          fill="url(#nebula)"/>

  {''.join(stars)}
  {''.join(orbits)}
  {''.join(connections)}

  <g class="signals">
    {''.join(signals)}
  </g>

  {''.join(planets)}

  <circle cx="{CX}" cy="{CY}" r="70"
          fill="#080d12"
          stroke="#4ade80"
          stroke-opacity=".2"/>

  <circle class="core"
          cx="{CX}" cy="{CY}" r="58"
          fill="none"
          stroke="#4ade80"
          stroke-dasharray="5 12"/>

  <circle cx="{CX}" cy="{CY}" r="44"
          fill="#10251d"
          stroke="#4ade80"/>

  <text x="{CX}" y="{CY - 5}"
        font-size="17"
        text-anchor="middle"
        fill="#4ade80">HUMAN</text>

  <text x="{CX}" y="{CY + 15}"
        font-size="10"
        text-anchor="middle"
        fill="#94a3b8">EXPERIMENTS</text>

  <text x="35" y="48"
        font-size="25"
        font-weight="bold"
        letter-spacing="3"
        fill="#4ade80">
    PROJECT CONSTELLATION
  </text>

  <text x="35" y="76"
        font-size="13"
        fill="#94a3b8">
    Small experiments. Endless possibilities.
  </text>

  <text x="1165" y="48"
        text-anchor="end"
        font-size="12"
        fill="#4ade80">
    PUBLIC REPOSITORIES
  </text>

  <path d="M35 865H1165"
        stroke="#4ade80" opacity=".2"/>

  <text x="35" y="895"
        font-size="13"
        fill="#94a3b8">
    {len(projects)} PROJECTS /
    {index} VISUALIZED
  </text>

  <text x="1165" y="895"
        text-anchor="end"
        font-size="12"
        fill="#4ade80">
    STILL EXPLORING_
  </text>

  <text x="35" y="922"
        font-size="11"
        fill="#94a3b8">
    Source: GitHub API / Public repository data
  </text>

  <rect x="1" y="1"
        width="{W - 2}" height="{H - 2}"
        rx="19" fill="none"
        stroke="#4ade80"
        stroke-opacity=".2"/>

</svg>
"""

OUTPUT.parent.mkdir(
    parents=True,
    exist_ok=True,
)

OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Project Constellation initialized")
print(f"[ OK ] {len(projects)} projects loaded")
print(f"[ OK ] {index} planetary nodes generated")
print(f"[ OK ] {len(stars)} stars generated")
print("[ OK ] Orbital signal engine initialized")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
