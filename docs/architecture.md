
# REGULAR_HUMAN.exe — Architecture

## Overview

REGULAR_HUMAN.exe is a modular, data-driven
GitHub profile and digital learning environment.

Its purpose is to document curiosity,
experiments and the process of learning.

## Architecture layers

### Identity Layer

- profile.json
- personality.json
- technologies.json

Contains identity, interests, philosophy,
visual configuration and fictional terminal commands.

### Data Layer

- projects.json
- activity.json

Contains cached GitHub API data.

### Collection Layer

- collectors/github.py
- collectors/activity.py

Collects repository metadata and contribution activity.

### Visual Layer

- Human Core
- Boot Sequence
- Knowledge Galaxy
- Project Constellation
- Pixel Universe
- Activity Reactor
- Human Diagnostics

Generates standalone SVG assets using Python.

### Assembly Layer

- generate_readme.py

Combines identity, project data and visual assets
into a complete GitHub profile README.

### Orchestration Layer

- build.py
- refresh.py

Coordinates local builds and remote synchronization.

### Automation Layer

- update-profile.yml

Runs scheduled and manually triggered synchronization.

### Web Layer

- Human OS

Planned interactive browser-based environment.

## Design principles

- Curiosity over ego.
- Modular architecture.
- Real data instead of invented statistics.
- Minimal external dependencies.
- Reproducible builds.
- Accessible visual presentation.
- Continuous experimentation.

## Commands

Local build:

    python scripts/build.py

Full synchronization:

    python scripts/refresh.py

## Philosophy

An ordinary human.
An unfinished story.
An endless learning process.
