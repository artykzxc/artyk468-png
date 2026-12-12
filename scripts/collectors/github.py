
from pathlib import Path
from datetime import datetime, timezone
import subprocess
import json
import sys

ROOT = Path(__file__).resolve().parents[2]

PROFILE = ROOT / "data/profile.json"
OUTPUT = ROOT / "data/projects.json"

profile = json.loads(
    PROFILE.read_text(encoding="utf-8")
)

username = profile["identity"]["username"]


def github_api(endpoint):
    result = subprocess.run(
        [
            "gh", "api",
            "--paginate",
            "--slurp",
            endpoint,
        ],
        capture_output=True,
        text=True,
        check=True,
    )

    pages = json.loads(result.stdout)

    return [
        item
        for page in pages
        for item in page
    ]


def latest_release(repo):
    result = subprocess.run(
        [
            "gh", "api",
            f"repos/{repo}/releases/latest",
            "--jq", ".tag_name",
        ],
        capture_output=True,
        text=True,
    )

    if result.returncode == 0:
        return result.stdout.strip() or None

    return None


def collect():
    print("=" * 56)
    print("REGULAR_HUMAN.exe — GitHub Data Collector")
    print("=" * 56)

    repositories = github_api(
        f"users/{username}/repos"
        "?per_page=100&sort=updated"
    )

    projects = []

    for repo in repositories:

        if repo["name"] == username:
            continue

        if repo.get("private") or repo.get("fork"):
            continue

        print(f"[SCAN] {repo['name']}")

        project = {
            "id": repo["id"],
            "name": repo["name"],
            "description": repo.get("description") or "",
            "url": repo["html_url"],
            "homepage": repo.get("homepage") or "",
            "language": repo.get("language") or "Other",
            "stars": repo["stargazers_count"],
            "forks": repo["forks_count"],
            "topics": repo.get("topics", []),
            "archived": repo.get("archived", False),
            "created_at": repo["created_at"],
            "updated_at": repo["updated_at"],
            "pushed_at": repo.get("pushed_at"),
            "release": latest_release(repo["full_name"]),
        }

        projects.append(project)

    projects.sort(
        key=lambda p: p["pushed_at"] or "",
        reverse=True,
    )

    data = {
        "schema_version": 1,
        "username": username,
        "generated_at": datetime.now(
            timezone.utc
        ).isoformat(),
        "total_projects": len(projects),
        "total_stars": sum(
            p["stars"] for p in projects
        ),
        "total_forks": sum(
            p["forks"] for p in projects
        ),
        "projects": projects,
    }

    OUTPUT.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temporary = OUTPUT.with_suffix(".tmp")

    temporary.write_text(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False,
        ) + "\n",
        encoding="utf-8",
    )

    temporary.replace(OUTPUT)

    print()
    print(f"[ OK ] {len(projects)} projects collected")
    print(f"[ OK ] {data['total_stars']} total stars")
    print(f"[ OK ] {data['total_forks']} total forks")
    print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    try:
        collect()
    except (subprocess.CalledProcessError, ValueError) as error:
        print(f"[ERROR] {error}", file=sys.stderr)
        sys.exit(1)
