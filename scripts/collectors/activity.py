
from pathlib import Path
from datetime import datetime, timezone
import subprocess
import json

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "data/activity.json"

profile = json.loads(
    (ROOT / "data/profile.json").read_text(
        encoding="utf-8"
    )
)

username = profile["identity"]["username"]

QUERY = """
query($login: String!) {
  user(login: $login) {
    login
    createdAt

    followers {
      totalCount
    }

    following {
      totalCount
    }

    contributionsCollection {
      totalCommitContributions
      totalIssueContributions
      totalPullRequestContributions
      totalPullRequestReviewContributions

      contributionCalendar {
        totalContributions

        weeks {
          contributionDays {
            date
            contributionCount
            contributionLevel
            weekday
          }
        }
      }
    }
  }
}
"""

print("=" * 56)
print("REGULAR_HUMAN.exe — Activity Collector")
print("=" * 56)

result = subprocess.run(
    [
        "gh", "api", "graphql",
        "-f", f"query={QUERY}",
        "-f", f"login={username}",
    ],
    capture_output=True,
    text=True,
    check=True,
)

response = json.loads(result.stdout)

if response.get("errors"):
    raise RuntimeError(response["errors"])

user = response["data"]["user"]

if user is None:
    raise RuntimeError("GitHub user not found")

collection = user["contributionsCollection"]
calendar = collection["contributionCalendar"]

weeks = calendar["weeks"]

days = [
    day
    for week in weeks
    for day in week["contributionDays"]
]

active_days = sum(
    day["contributionCount"] > 0
    for day in days
)

peak = max(
    (day["contributionCount"] for day in days),
    default=0,
)

data = {
    "schema_version": 1,
    "username": username,
    "generated_at": datetime.now(
        timezone.utc
    ).isoformat(),

    "account_created_at": user["createdAt"],

    "followers": user["followers"]["totalCount"],
    "following": user["following"]["totalCount"],

    "total_contributions": calendar[
        "totalContributions"
    ],

    "commits": collection[
        "totalCommitContributions"
    ],

    "issues": collection[
        "totalIssueContributions"
    ],

    "pull_requests": collection[
        "totalPullRequestContributions"
    ],

    "reviews": collection[
        "totalPullRequestReviewContributions"
    ],

    "active_days": active_days,
    "peak_daily_contributions": peak,

    "weeks": weeks,
}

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

print(f"[ OK ] User: {username}")
print(f"[ OK ] {len(weeks)} calendar weeks")
print(f"[ OK ] {len(days)} calendar days")
print(
    f"[ OK ] {data['total_contributions']} "
    "contributions"
)
print(f"[ OK ] {active_days} active days")
print(f"[ OK ] Peak daily activity: {peak}")
print(f"[ OK ] Saved: {OUTPUT.relative_to(ROOT)}")
