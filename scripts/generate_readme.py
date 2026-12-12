
from pathlib import Path
from html import escape
from urllib.parse import urlsplit
import json

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "README.md"


# =====================================================
# DATA ENGINE
# =====================================================

def load(name):
    return json.loads(
        (ROOT / "data" / name).read_text(
            encoding="utf-8"
        )
    )


profile = load("profile.json")
knowledge = load("technologies.json")
project_data = load("projects.json")
personality = load("personality.json")

identity = profile["identity"]
username = identity["username"]
projects = project_data["projects"]

sections = []


def add(content):
    sections.append(content.strip())


def image(path, alt, width="100%"):

    if not (ROOT / path).is_file():
        raise FileNotFoundError(path)

    return (
        '<p align="center">\n'
        f'  <img src="{escape(path)}" '
        f'alt="{escape(alt)}" '
        f'width="{width}"/>\n'
        '</p>'
    )


def clean(value):
    return escape(str(value)).replace(
        "|", "&#124;"
    ).replace("\n", " ")


def safe_url(value):
    parsed = urlsplit(value)

    if parsed.scheme != "https":
        return ""

    return escape(value, quote=True)


# =====================================================
# HEADER
# =====================================================

add("""
<!--
REGULAR_HUMAN.exe v3.0.0

This README is generated automatically.
Edit the JSON configuration and Python generators
instead of modifying this file directly.

Build: python scripts/build.py
Refresh: python scripts/refresh.py
-->
""")

add(image(
    "assets/banners/human-core.svg",
    "REGULAR_HUMAN.exe — Ordinary human. Curious mind."
))

add("""
<div align="center">

### Not an expert. Just curious.

[About](#about) ·
[Knowledge](#knowledge) ·
[Projects](#projects) ·
[Activity](#activity) ·
[World](#world)

`LEARN` / `EXPERIMENT` / `UNDERSTAND` / `REPEAT`

</div>
""")

add("---")


# =====================================================
# ABOUT
# =====================================================

add("""
## About

Hello, world.

I'm just an ordinary person who likes learning
how things work.

Sometimes I write code. Sometimes I break things.
Sometimes I spend more time understanding a problem
than actually solving it.

I enjoy exploring science, technology, Linux,
programming and creative experiments.

This profile is not a collection of achievements.
It is a small record of things I have tried,
questions I have asked and ideas I am still exploring.

**Still figuring things out.**
""")

add(image(
    "assets/animations/boot-sequence.svg",
    "Human BIOS boot sequence"
))

add("""
<details>
<summary>Open human configuration</summary>

```yaml
identity:
  species: Human
  occupation: Learning things
  experience: Still collecting
  specialization: Undecided
  version: Unfinished

system:
  operating_system: CachyOS
  base: Arch Linux
  compositor: Hyprland
  shell: Fish
  desktop_shell: Caelestia

mission:
  - Ask questions
  - Try things
  - Understand mistakes
  - Keep learning
```

</details>
""")

add("---")


# =====================================================
# PERSONALITY
# =====================================================

add("""
## Human Diagnostics

A fictional system report about a very real
and very ordinary human.
""")

add(image(
    "assets/generated/human-diagnostics.svg",
    "Human diagnostics and animated terminal session"
))

add("""
<details>
<summary>Read the human source code</summary>

```python
class RegularHuman:

    def __init__(self):
        self.curiosity = True
        self.knowledge = set()
        self.perfect = False

    def learn(self, something):
        self.knowledge.add(something)

    def experiment(self, idea):
        return self.explore(idea)

    def explore(self, idea):
        return f"Still exploring: {idea}"


human = RegularHuman()

human.learn("There is always more to learn.")
```

</details>
""")

add("---")


# =====================================================
# KNOWLEDGE GALAXY
# =====================================================

add("""
## Knowledge

A map of things I find interesting.

These are areas I explore, not claims of expertise.
""")

add(image(
    "assets/diagrams/knowledge-galaxy.svg",
    "Knowledge Galaxy — a map of learning interests"
))

domain_lines = [
    "| Area | Things I explore |",
    "| :--- | :--- |",
]

for domain in knowledge["domains"]:

    topics = " · ".join(
        clean(topic)
        for topic in domain["topics"]
    )

    domain_lines.append(
        f"| **{clean(domain['name'])}** | {topics} |"
    )

add("\n".join(domain_lines))

add("---")


# =====================================================
# PROJECT CONSTELLATION
# =====================================================

add("""
## Projects

Small experiments, educational projects,
interactive presentations and other things
I have tried building.

Some are finished. Some are unfinished.
All are part of the learning process.
""")

add(image(
    "assets/diagrams/project-constellation.svg",
    "Constellation of public GitHub projects"
))

featured = {
    "social-matrix": (
        "Social Matrix",
        "Interactive sociology and network visualization."
    ),
    "social-interaction-presentation": (
        "Social Nexus",
        "An interactive exploration of social interaction."
    ),
    "student-space": (
        "Student Space",
        "A small digital environment for student life."
    ),
    "quiz": (
        "Live Quiz",
        "An experiment with real-time multiplayer quizzes."
    ),
    "arch-caelestia-guide": (
        "Arch & Caelestia",
        "Notes and experiments with a Linux environment."
    ),
    "cryptography-presentation": (
        "Cryptography",
        "An interactive exploration of encryption concepts."
    ),
}

add("### Selected experiments")

featured_lines = []

for name, (title, description) in featured.items():

    project = next(
        (p for p in projects if p["name"] == name),
        None
    )

    if project is None:
        continue

    url = safe_url(project["url"])
    homepage = safe_url(project.get("homepage") or "")

    if not url:
        continue

    links = f"[Repository]({url})"

    if homepage:
        links += f" · [Open project]({homepage})"

    release = project.get("release")

    version = (
        f" · `{clean(release)}`"
        if release else ""
    )

    featured_lines.append(
        f"#### {title}\n\n"
        f"{description}\n\n"
        f"{links}{version}"
    )

add("\n\n".join(featured_lines))

add(f"""
<details>
<summary>Explore all {len(projects)} public projects</summary>
""")

table = [
    "| Repository | Language | Release |",
    "| :--- | :--- | :--- |",
]

for project in projects:

    name = clean(project["name"])
    url = safe_url(project["url"])

    language = clean(
        project.get("language") or "Other"
    )

    release = clean(
        project.get("release") or "—"
    )

    link = f"[{name}]({url})" if url else name

    table.append(
        f"| {link} | {language} | {release} |"
    )

add("\n".join(table))

add("</details>")

add(f"""
<div align="center">

[Browse all repositories](https://github.com/{username}?tab=repositories)

</div>
""")

add("---")


# =====================================================
# ACTIVITY REACTOR
# =====================================================

add("""
## Activity

A small record of activity on GitHub.

Numbers describe activity, not knowledge,
intelligence or personal worth.
""")

add(image(
    "assets/generated/activity-reactor.svg",
    "GitHub activity and repository language distribution"
))

add("""
<div align="center">

<sub>Generated from GitHub API data.</sub>

</div>
""")

add("---")


# =====================================================
# LEARNING JOURNAL
# =====================================================

add("""
## Learning Journal

<details>
<summary>Things I am currently exploring</summary>

- Interactive educational experiences
- Scientific simulations
- Procedural graphics
- Data visualization
- Linux environments
- Real-time web applications
- Automation and software architecture

</details>

<details>
<summary>Things I want to understand better</summary>

- Mathematics behind visual systems
- Computer graphics
- Operating systems
- Networking
- Algorithms and data structures
- Human-computer interaction

</details>

<details>
<summary>Unfinished ideas</summary>

- A small interactive digital universe
- More visual physics experiments
- Educational tools that encourage curiosity
- A personal collection of learning experiments

</details>
""")

add("---")


# =====================================================
# PHILOSOPHY
# =====================================================

add("## Philosophy")

philosophy = [
    f"> {clean(line)}"
    for line in personality["philosophy"]
]

add("\n>\n".join(philosophy))

add("---")


# =====================================================
# PIXEL UNIVERSE
# =====================================================

add("""
## World

A little corner of the digital world.

Somewhere between curiosity, science,
technology and imagination.
""")

add(image(
    "assets/pixel/pixel-universe.svg",
    "Animated pixel world with mountains and a small cabin"
))

add("""
<div align="center">

*Somewhere, someone is learning.*

</div>
""")

add("---")


# =====================================================
# EASTER EGGS
# =====================================================

add("""
<details>
<summary>Do not open this file</summary>

```text
$ cat secret.txt

There is no secret.

Just another curious human.

$ exit

Connection closed.
Curiosity remains online.
```

</details>

<details>
<summary>Frequently unasked questions</summary>

**Are you an expert?**

No. Still learning.

**Why so many experiments?**

Because trying things is interesting.

**Why Linux?**

Because there is always something else to understand.

**When will this human be finished?**

There is no final version.

</details>
""")

add("---")


# =====================================================
# FOOTER
# =====================================================

add(f"""
<div align="center">

### REGULAR_HUMAN.exe

`VERSION {identity.get("version", profile["profile_version"])}`

`STATUS: WORK IN PROGRESS`

[GitHub](https://github.com/{username}) ·
[Experiments](https://github.com/{username}?tab=repositories)

Made of atoms. Powered by curiosity.

**END OF TRANSMISSION_**

</div>
""")


# =====================================================
# OUTPUT
# =====================================================

content = "\n\n".join(sections) + "\n"

temporary = OUTPUT.with_suffix(".tmp")

temporary.write_text(
    content,
    encoding="utf-8"
)

temporary.replace(OUTPUT)

print("[ OK ] README Assembly Engine initialized")
print("[ OK ] Identity section assembled")
print("[ OK ] Human Diagnostics integrated")
print("[ OK ] Knowledge Galaxy integrated")
print(f"[ OK ] {len(projects)} projects catalogued")
print("[ OK ] Activity Reactor integrated")
print("[ OK ] Learning Journal assembled")
print("[ OK ] Pixel Universe integrated")
print("[ OK ] Philosophy and Easter eggs loaded")
print(f"[ OK ] {len(content.splitlines())} README lines generated")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
