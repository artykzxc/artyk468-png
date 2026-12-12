
from pathlib import Path
from collections import Counter
from datetime import date
from html import escape
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "assets/generated/activity-reactor.svg"


def load(name):
    return json.loads(
        (ROOT / "data" / name).read_text(
            encoding="utf-8"
        )
    )


profile = load("profile.json")
activity = load("activity.json")
projects = load("projects.json")

theme = profile["theme"]

BG = theme["background"]
SURFACE = theme["surface"]
PRIMARY = theme["primary"]
SECONDARY = theme["secondary"]
MUTED = theme["muted"]
TEXT = theme["text"]

W, H = 1200, 760

elements = []

levels = {
    "NONE": "#14251f",
    "FIRST_QUARTILE": "#17452e",
    "SECOND_QUARTILE": "#207b42",
    "THIRD_QUARTILE": "#32b95d",
    "FOURTH_QUARTILE": "#4ade80",
}

language_colors = {
    "Python": "#fbbf24",
    "JavaScript": "#fde047",
    "TypeScript": "#60a5fa",
    "HTML": "#fb923c",
    "CSS": "#c084fc",
    "C++": "#67e8f9",
    "Shell": "#4ade80",
    "Other": "#94a3b8",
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
          opacity=".15"/>
    """)


# =====================================================
# HEADER
# =====================================================

text(
    35, 48, "ACTIVITY REACTOR",
    26, PRIMARY, weight="bold"
)

text(
    35, 75,
    "A record of small experiments and learning.",
    13, MUTED
)

text(
    1165, 48,
    "GITHUB TELEMETRY",
    12, SECONDARY, "end"
)

divider(94)


# =====================================================
# TELEMETRY CARDS
# =====================================================

project_list = projects["projects"]

metrics = [
    (
        "PROJECTS",
        len(project_list),
    ),
    (
        "CONTRIBUTIONS",
        activity["total_contributions"],
    ),
    (
        "COMMITS",
        activity["commits"],
    ),
    (
        "ACTIVE DAYS",
        activity["active_days"],
    ),
]

for i, (label, value) in enumerate(metrics):
    x = 35 + i * 285

    rect(x, 115, 275, 105, SURFACE, 12)

    rect(x + 15, 132, 4, 17, PRIMARY, 2)

    text(x + 28, 145, label, 12, MUTED)

    text(
        x + 18, 193,
        f"{value:,}",
        36, PRIMARY,
        weight="bold"
    )


# =====================================================
# CONTRIBUTION MATRIX
# =====================================================

text(
    35, 263,
    "01 / CONTRIBUTION MATRIX",
    16, PRIMARY
)

weeks = activity["weeks"]

cell = min(17, 1080 / max(len(weeks), 1))
gap = 3
step = cell + gap

start_x = 72
start_y = 310

step = min(step, 1080 / max(len(weeks), 1))
cell = step - gap

last_month = None

for i, week in enumerate(weeks):

    x = start_x + i * step

    days = week["contributionDays"]

    if days:
        first = date.fromisoformat(
            days[0]["date"]
        )

        month = (first.year, first.month)

        if month != last_month:
            text(
                x, 294,
                first.strftime("%b"),
                10, MUTED
            )

            last_month = month

    for day in days:

        y = start_y + day["weekday"] * step

        color = levels.get(
            day["contributionLevel"],
            levels["NONE"]
        )

        label = escape(
            f"{day['date']}: "
            f"{day['contributionCount']} contributions"
        )

        elements.append(f"""
        <rect x="{x:.2f}" y="{y:.2f}"
              width="{cell:.2f}"
              height="{cell:.2f}"
              rx="2"
              fill="{color}">
          <title>{label}</title>
        </rect>
        """)

for weekday, label in [
    (1, "Mon"),
    (3, "Wed"),
    (5, "Fri"),
]:
    text(
        35,
        start_y + weekday * step + 12,
        label, 10, MUTED
    )

legend_y = 462

text(35, legend_y + 12, "Less", 11, MUTED)

for i, color in enumerate(levels.values()):
    rect(
        80 + i * 20,
        legend_y,
        15, 15, color, 2
    )

text(185, legend_y + 12, "More", 11, MUTED)

text(
    1165, legend_y + 12,
    "Activity is not a measure of personal worth.",
    11, MUTED, "end"
)

divider(500)


# =====================================================
# LANGUAGE DISTRIBUTION
# =====================================================

text(
    35, 533,
    "02 / REPOSITORY LANGUAGES",
    16, PRIMARY
)

languages = Counter(
    p.get("language") or "Other"
    for p in project_list
)

total = sum(languages.values())

bar_x = 35
bar_width = 1130

for language, count in languages.most_common():

    width = bar_width * count / max(total, 1)

    color = language_colors.get(
        language,
        language_colors["Other"]
    )

    rect(
        bar_x, 550,
        width, 18, color
    )

    bar_x += width

for i, (language, count) in enumerate(
    languages.most_common(8)
):

    column = i % 4
    row = i // 4

    x = 35 + column * 285
    y = 605 + row * 35

    color = language_colors.get(
        language,
        language_colors["Other"]
    )

    rect(x, y - 10, 10, 10, color, 2)

    percent = count / max(total, 1) * 100

    text(
        x + 20, y,
        f"{language} / {percent:.1f}%",
        12, TEXT
    )

divider(675)


# =====================================================
# FOOTER
# =====================================================

updated = activity["generated_at"][:10]

text(
    35, 707,
    f"DATA SOURCE: GITHUB API / {updated}",
    11, MUTED
)

text(
    1165, 707,
    "EVERY SMALL STEP COUNTS_",
    12, PRIMARY, "end"
)

text(
    35, 735,
    "Language distribution by primary repository language.",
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

  <title id="title">Activity Reactor</title>

  <desc id="desc">
    GitHub contribution calendar and public
    repository language distribution.
  </desc>

  <style>
    text {{
      font-family: monospace;
    }}

    .reactor-light {{
      animation: pulse 4s ease-in-out infinite;
    }}

    @keyframes pulse {{
      0%, 100% {{ opacity: .25; }}
      50% {{ opacity: .9; }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      .reactor-light {{ animation: none; }}
    }}
  </style>

  <rect width="{W}" height="{H}"
        rx="20" fill="{BG}"/>

  {''.join(elements)}

  <circle class="reactor-light"
          cx="985" cy="44" r="4"
          fill="{PRIMARY}"/>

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

OUTPUT.write_text(svg, encoding="utf-8")

print("[ OK ] Activity Reactor initialized")
print("[ OK ] Telemetry cards generated")
print("[ OK ] Contribution matrix generated")
print("[ OK ] Language distribution generated")
print(f"[ OK ] {len(weeks)} calendar weeks rendered")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
