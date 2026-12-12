
from pathlib import Path
from html import escape
import json
import math
import random

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/diagrams/knowledge-galaxy.svg"

profile = json.loads(
    (ROOT / "data/profile.json").read_text(encoding="utf-8")
)

knowledge = json.loads(
    (ROOT / "data/technologies.json").read_text(encoding="utf-8")
)

theme = profile["theme"]
domains = knowledge["domains"]

W, H = 1200, 900
CX, CY = 600, 450
RADIUS = 270

rng = random.Random(2026)

bg = theme["background"]
primary = theme["primary"]
muted = theme["muted"]
foreground = theme["text"]

stars = []
orbits = []
connections = []
nodes = []
labels = []
particles = []

# Procedural star field
for i in range(220):
    x = rng.uniform(20, W - 20)
    y = rng.uniform(20, H - 20)
    r = rng.uniform(.4, 1.7)
    opacity = rng.uniform(.08, .55)
    duration = rng.uniform(3, 9)

    stars.append(f"""
    <circle cx="{x:.2f}" cy="{y:.2f}"
            r="{r:.2f}" fill="{foreground}"
            opacity="{opacity:.2f}">
      <animate attributeName="opacity"
               values="{opacity:.2f};.8;{opacity:.2f}"
               dur="{duration:.2f}s"
               begin="-{rng.uniform(0, 8):.2f}s"
               repeatCount="indefinite"/>
    </circle>
    """)

# Global orbital system
for radius in (90, 160, 220, 270, 350):
    orbits.append(f"""
    <circle cx="{CX}" cy="{CY}" r="{radius}"
            fill="none"
            stroke="{primary}"
            stroke-dasharray="2 9"
            opacity=".12"/>
    """)

# Knowledge constellations
for index, domain in enumerate(domains):
    angle = math.tau * index / len(domains) - math.pi / 2

    x = CX + math.cos(angle) * RADIUS
    y = CY + math.sin(angle) * RADIUS

    color = domain["color"]
    name = escape(domain["name"].upper())
    topics = domain["topics"]

    connections.append(f"""
    <line x1="{CX}" y1="{CY}"
          x2="{x:.2f}" y2="{y:.2f}"
          stroke="{color}"
          stroke-dasharray="4 8"
          opacity=".3"
          class="connection"/>
    """)

    nodes.append(f"""
    <g>
      <circle cx="{x:.2f}" cy="{y:.2f}"
              r="68" fill="{color}" opacity=".025"/>

      <circle cx="{x:.2f}" cy="{y:.2f}"
              r="54" fill="none"
              stroke="{color}"
              stroke-dasharray="2 7"
              opacity=".35"/>

      <circle cx="{x:.2f}" cy="{y:.2f}"
              r="32" fill="{bg}"
              stroke="{color}"
              stroke-width="1.5"/>

      <circle cx="{x:.2f}" cy="{y:.2f}"
              r="9" fill="{color}"
              filter="url(#glow)"
              class="pulse"/>
    </g>
    """)

    labels.append(f"""
    <text x="{x:.2f}" y="{y + 49:.2f}"
          text-anchor="middle"
          font-size="14"
          font-weight="bold"
          letter-spacing="2"
          fill="{color}">{name}</text>
    """)

    # Each topic becomes a satellite
    for j, topic in enumerate(topics):
        topic_angle = (
            math.tau * j / len(topics)
            + angle
            + .3
        )

        distance = 92

        tx = x + math.cos(topic_angle) * distance
        ty = y + math.sin(topic_angle) * distance

        connections.append(f"""
        <line x1="{x:.2f}" y1="{y:.2f}"
              x2="{tx:.2f}" y2="{ty:.2f}"
              stroke="{color}"
              opacity=".24"/>
        """)

        nodes.append(f"""
        <circle cx="{tx:.2f}" cy="{ty:.2f}"
                r="7" fill="{bg}"
                stroke="{color}"
                opacity=".9"/>

        <circle cx="{tx:.2f}" cy="{ty:.2f}"
                r="2.5" fill="{color}"/>
        """)

        labels.append(f"""
        <text x="{tx:.2f}" y="{ty - 13:.2f}"
              text-anchor="middle"
              font-size="11"
              fill="{foreground}">
          {escape(topic)}
        </text>
        """)

    # Animated signal traveling between nodes
    particles.append(f"""
    <circle r="3" fill="{color}"
            filter="url(#glow)">
      <animateMotion
        path="M{CX} {CY} L{x:.2f} {y:.2f}"
        dur="{3 + index * .4}s"
        begin="-{index * .7}s"
        repeatCount="indefinite"/>
      <animate attributeName="opacity"
               values="0;1;1;0"
               dur="{3 + index * .4}s"
               repeatCount="indefinite"/>
    </circle>
    """)

topic_count = sum(len(d["topics"]) for d in domains)

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="{W}" height="{H}"
     viewBox="0 0 {W} {H}"
     role="img"
     aria-labelledby="title description">

  <title id="title">Knowledge Galaxy</title>
  <desc id="description">
    A map of interests and learning topics.
    Not a measurement of expertise.
  </desc>

  <defs>
    <radialGradient id="ambient">
      <stop offset="0"
            stop-color="{primary}"
            stop-opacity=".12"/>
      <stop offset="1"
            stop-color="{bg}"
            stop-opacity="0"/>
    </radialGradient>

    <filter id="glow">
      <feGaussianBlur stdDeviation="3"
                      result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <pattern id="grid" width="40" height="40"
             patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40"
            fill="none"
            stroke="{primary}"
            opacity=".035"/>
    </pattern>
  </defs>

  <style>
    text {{
      font-family: monospace;
    }}

    .pulse {{
      animation: pulse 4s ease-in-out infinite;
    }}

    @keyframes pulse {{
      0%, 100% {{ opacity: .5; }}
      50% {{ opacity: 1; }}
    }}

    .connection {{
      animation: signal 15s linear infinite;
    }}

    @keyframes signal {{
      to {{ stroke-dashoffset: -120; }}
    }}

    .core-ring {{
      transform-origin: {CX}px {CY}px;
      animation: rotate 30s linear infinite;
    }}

    @keyframes rotate {{
      to {{ transform: rotate(360deg); }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .pulse, .connection, .core-ring {{
        animation: none;
      }}

      .stars, .signals {{
        display: none;
      }}
    }}
  </style>

  <rect width="{W}" height="{H}"
        rx="20" fill="{bg}"/>

  <rect width="{W}" height="{H}"
        rx="20" fill="url(#grid)"/>

  <circle cx="{CX}" cy="{CY}" r="450"
          fill="url(#ambient)"/>

  <g class="stars">
    {''.join(stars)}
  </g>

  {''.join(orbits)}
  {''.join(connections)}

  <g class="signals">
    {''.join(particles)}
  </g>

  {''.join(nodes)}
  {''.join(labels)}

  <!-- Central curiosity core -->
  <g>
    <circle cx="{CX}" cy="{CY}" r="78"
            fill="{bg}" stroke="{primary}"
            stroke-opacity=".25"/>

    <circle class="core-ring"
            cx="{CX}" cy="{CY}" r="66"
            fill="none"
            stroke="{primary}"
            stroke-dasharray="8 16"
            opacity=".7"/>

    <circle cx="{CX}" cy="{CY}" r="49"
            fill="{primary}"
            fill-opacity=".04"
            stroke="{primary}"/>

    <text x="{CX}" y="{CY - 6}"
          text-anchor="middle"
          font-size="18"
          fill="{primary}">
      HUMAN
    </text>

    <text x="{CX}" y="{CY + 16}"
          text-anchor="middle"
          font-size="11"
          fill="{muted}">
      CURIOSITY
    </text>
  </g>

  <!-- Header -->
  <text x="35" y="48"
        font-size="24"
        font-weight="bold"
        letter-spacing="3"
        fill="{primary}">
    KNOWLEDGE GALAXY
  </text>

  <text x="35" y="75"
        font-size="13"
        fill="{muted}">
    A map of things I am curious about.
  </text>

  <text x="1165" y="48"
        text-anchor="end"
        font-size="12"
        fill="{primary}">
    EXPLORATION MODE
  </text>

  <!-- Footer -->
  <path d="M35 835H1165"
        stroke="{primary}" opacity=".15"/>

  <text x="35" y="865"
        font-size="12"
        fill="{muted}">
    {len(domains)} DOMAINS / {topic_count} TOPICS
  </text>

  <text x="1165" y="865"
        text-anchor="end"
        font-size="12"
        fill="{primary}">
    LEARNING NEVER ENDS_
  </text>

  <rect x="1" y="1"
        width="{W - 2}" height="{H - 2}"
        rx="19" fill="none"
        stroke="{primary}"
        stroke-opacity=".2"/>

</svg>
"""

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Knowledge Galaxy initialized")
print(f"[ OK ] {len(domains)} constellations generated")
print(f"[ OK ] {topic_count} knowledge satellites generated")
print(f"[ OK ] {len(stars)} procedural stars generated")
print("[ OK ] Orbital connections generated")
print("[ OK ] Animated signal system initialized")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
