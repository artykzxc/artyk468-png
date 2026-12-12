
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/generated/human-diagnostics.svg"


def load(name):
    return json.loads(
        (ROOT / "data" / name).read_text(
            encoding="utf-8"
        )
    )


profile = load("profile.json")
personality = load("personality.json")

theme = profile["theme"]
identity = profile["identity"]

BG = theme["background"]
SURFACE = theme["surface"]
PRIMARY = theme["primary"]
SECONDARY = theme["secondary"]
WARNING = theme["warning"]
MUTED = theme["muted"]
TEXT = theme["text"]

W, H = 1200, 790

elements = []

colors = {
    "success": PRIMARY,
    "info": SECONDARY,
    "warning": WARNING,
}


def rect(x, y, w, h, fill, radius=0):
    elements.append(f"""
    <rect x="{x}" y="{y}"
          width="{w}" height="{h}"
          rx="{radius}" fill="{fill}"/>
    """)


def text(x, y, value, size=14,
         color=TEXT, anchor="start",
         weight="normal"):

    elements.append(f"""
    <text x="{x}" y="{y}"
          font-size="{size}"
          fill="{color}"
          text-anchor="{anchor}"
          font-weight="{weight}">
      {escape(str(value))}
    </text>
    """)


def divider(y):
    elements.append(f"""
    <path d="M35 {y}H1165"
          stroke="{PRIMARY}"
          opacity=".16"/>
    """)


# =====================================================
# TERMINAL WINDOW
# =====================================================

rect(1, 1, 1198, 43, SURFACE, 18)

for i, color in enumerate([
    "#ff5f57",
    "#febc2e",
    "#28c840"
]):
    elements.append(f"""
    <circle cx="{25 + i * 20}"
            cy="22" r="5"
            fill="{color}"/>
    """)

text(
    600, 27,
    f"{identity['username']}@human-os:~",
    13, MUTED, "middle"
)

text(
    35, 86,
    "HUMAN DIAGNOSTICS",
    27, PRIMARY,
    weight="bold"
)

text(
    35, 110,
    "An ordinary human. An unfinished story.",
    13, MUTED
)

text(
    1165, 85,
    "PERSONALITY ENGINE / V1",
    12, SECONDARY, "end"
)

divider(130)


# =====================================================
# DIAGNOSTICS GRID
# =====================================================

for i, diagnostic in enumerate(
    personality["diagnostics"]
):

    column = i % 2
    row = i // 2

    x = 35 + column * 575
    y = 150 + row * 62

    color = colors.get(
        diagnostic["type"],
        MUTED
    )

    rect(x, y, 555, 52, SURFACE, 8)

    elements.append(f"""
    <circle cx="{x + 17}"
            cy="{y + 26}"
            r="4"
            fill="{color}"
            class="indicator"
            style="animation-delay:-{i * .3}s"/>
    """)

    text(
        x + 30, y + 30,
        diagnostic["name"],
        13, TEXT
    )

    text(
        x + 540, y + 30,
        f"[{diagnostic['status']}]",
        12, color, "end"
    )


# =====================================================
# COMMAND ENGINE
# =====================================================

divider(410)

text(
    35, 442,
    "01 / TERMINAL SESSION",
    15, PRIMARY
)

rect(35, 460, 1130, 105, SURFACE, 10)

commands = personality["commands"]

slot = 5
duration = len(commands) * slot

command_frames = []

for i, command in enumerate(commands):

    start = i * slot

    command_frames.append(f"""
    <g opacity="{1 if i == 0 else 0}"
       class="command-frame">

      <text x="55" y="494"
            fill="{PRIMARY}"
            font-size="15">
        $ {escape(command['input'])}
      </text>

      <text x="55" y="531"
            fill="{TEXT}"
            font-size="14">
        {escape(command['output'])}
      </text>

      <animate attributeName="opacity"
               values="0;1;1;0"
               keyTimes="0;.08;.9;1"
               begin="{start}s"
               dur="{slot}s"
               repeatCount="1"
               fill="remove"
               id="command-{i}"/>

    </g>
    """)

# CSS-based looping sequence
command_frames = []

for i, command in enumerate(commands):

    command_frames.append(f"""
    <g class="command-frame command-{i}">
      <text x="55" y="494"
            fill="{PRIMARY}"
            font-size="15">
        $ {escape(command['input'])}
      </text>

      <text x="55" y="531"
            fill="{TEXT}"
            font-size="14">
        {escape(command['output'])}
      </text>
    </g>
    """)


# =====================================================
# THOUGHT ENGINE
# =====================================================

divider(585)

text(
    35, 617,
    "02 / HUMAN THOUGHTS",
    15, PRIMARY
)

rect(35, 635, 1130, 65, SURFACE, 10)

thoughts = personality["thoughts"]
thought_slot = 4
thought_duration = len(thoughts) * thought_slot

thought_frames = []

for i, thought in enumerate(thoughts):

    thought_frames.append(f"""
    <g class="thought-frame thought-{i}">
      <text x="600" y="674"
            text-anchor="middle"
            font-size="17"
            fill="{SECONDARY}">
        {escape(thought)}
      </text>
    </g>
    """)


# =====================================================
# ANIMATION ENGINE
# =====================================================

def sequence_css(prefix, count, slot):

    duration = count * slot
    visible = 100 / count

    rules = []

    rules.append(f"""
    .{prefix}-frame {{
      opacity: 0;
      animation: {prefix}-cycle
                 {duration}s linear infinite;
    }}

    @keyframes {prefix}-cycle {{
      0% {{ opacity: 0; }}
      {visible * .1:.5f}% {{ opacity: 1; }}
      {visible * .9:.5f}% {{ opacity: 1; }}
      {visible:.5f}% {{ opacity: 0; }}
      100% {{ opacity: 0; }}
    }}
    """)

    for i in range(count):
        delay = -(count - i) * slot

        rules.append(f"""
        .{prefix}-{i} {{
          animation-delay: {delay}s;
        }}
        """)

    return "\n".join(rules)


animations = (
    sequence_css(
        "command", len(commands), slot
    )
    + sequence_css(
        "thought", len(thoughts), thought_slot
    )
)


# =====================================================
# FOOTER
# =====================================================

divider(720)

text(
    35, 750,
    "CURIOSITY OVER EGO.",
    12, PRIMARY
)

text(
    1165, 750,
    "HUMAN STATUS: WORK IN PROGRESS_",
    12, MUTED, "end"
)

text(
    35, 773,
    "No skill ratings. No expert claims. Just learning.",
    10, MUTED
)


# =====================================================
# SVG RENDERER
# =====================================================

svg = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg"
     width="{W}" height="{H}"
     viewBox="0 0 {W} {H}"
     role="img"
     aria-labelledby="title desc">

  <title id="title">Human Diagnostics</title>

  <desc id="desc">
    A playful fictional terminal describing
    curiosity, learning and personal philosophy.
  </desc>

  <style>

    text {{
      font-family: monospace;
    }}

    .indicator {{
      animation: pulse 3s ease-in-out infinite;
    }}

    @keyframes pulse {{
      0%, 100% {{ opacity: .35; }}
      50% {{ opacity: 1; }}
    }}

    {animations}

    @media (prefers-reduced-motion: reduce) {{

      * {{
        animation: none !important;
      }}

      .command-frame,
      .thought-frame {{
        opacity: 0;
      }}

      .command-0,
      .thought-0 {{
        opacity: 1;
      }}

    }}

  </style>

  <rect width="{W}" height="{H}"
        rx="20" fill="{BG}"/>

  {''.join(elements)}
  {''.join(command_frames)}
  {''.join(thought_frames)}

  <rect x="1" y="1"
        width="{W - 2}" height="{H - 2}"
        rx="19" fill="none"
        stroke="{PRIMARY}"
        stroke-opacity=".2"/>

</svg>
"""

OUTPUT.parent.mkdir(
    parents=True,
    exist_ok=True
)

OUTPUT.write_text(
    svg,
    encoding="utf-8"
)

print("[ OK ] Personality Engine initialized")
print(
    f"[ OK ] {len(personality['diagnostics'])} "
    "diagnostic modules generated"
)
print(
    f"[ OK ] {len(commands)} "
    "terminal commands loaded"
)
print(
    f"[ OK ] {len(thoughts)} "
    "human thoughts loaded"
)
print("[ OK ] Sequential animation engine initialized")
print("[ OK ] Reduced-motion mode supported")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
