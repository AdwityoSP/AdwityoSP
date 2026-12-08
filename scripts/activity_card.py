"""Render the profile's activity card from the public contribution calendar.

Reads the last year of contributions through the GitHub GraphQL API and
writes one SVG per colour scheme. Private contributions appear only as
counts, the same way they appear on the public profile page.

Usage: GITHUB_TOKEN=... python scripts/activity_card.py <login> <out_dir>
"""

from __future__ import annotations

import datetime as dt
import json
import os
import sys
import urllib.request
from pathlib import Path

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0E2730",
        "rule": "#21424C",
        "text": "#E6F1EE",
        "muted": "#8FB0AA",
        "trace": "#4FB3A9",
        "accent": "#F2B544",
    },
    "light": {
        "bg": "#EEF5F3",
        "rule": "#CFE0DC",
        "text": "#12333D",
        "muted": "#4D6B72",
        "trace": "#1E7F76",
        "accent": "#B7791F",
    },
}

WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


def fetch_days(login: str, token: str) -> tuple[int, list[tuple[dt.date, int]]]:
    body = json.dumps({"query": QUERY, "variables": {"login": login}}).encode()
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=body,
        headers={
            "Authorization": f"bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "profile-activity-card",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.load(resp)
    if payload.get("errors"):
        raise SystemExit(f"GraphQL error: {payload['errors']}")
    cal = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [
        (dt.date.fromisoformat(d["date"]), d["contributionCount"])
        for w in cal["weeks"]
        for d in w["contributionDays"]
    ]
    return cal["totalContributions"], days


def streaks(days: list[tuple[dt.date, int]]) -> tuple[int, int]:
    longest = run = 0
    for _, count in days:
        run = run + 1 if count > 0 else 0
        longest = max(longest, run)
    # Today may still be empty; the streak then counts up to yesterday.
    tail = days[:-1] if days and days[-1][1] == 0 else days
    current = 0
    for _, count in reversed(tail):
        if count == 0:
            break
        current += 1
    return current, longest


def weekly_totals(days: list[tuple[dt.date, int]]) -> list[int]:
    # Weeks start on Sunday, as on the GitHub contribution calendar.
    totals: dict[dt.date, int] = {}
    for d, c in days:
        start = d - dt.timedelta(days=(d.weekday() + 1) % 7)
        totals[start] = totals.get(start, 0) + c
    return [totals[k] for k in sorted(totals)]


def trace_path(values: list[int], x0: float, y0: float, w: float, h: float) -> str:
    top = max(values) or 1
    step = w / max(len(values) - 1, 1)
    pts = [(x0 + i * step, y0 + h - (v / top) * h) for i, v in enumerate(values)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def render(theme: dict[str, str], total: int, days: list[tuple[dt.date, int]]) -> str:
    _, longest = streaks(days)
    active = sum(1 for _, c in days if c > 0)
    by_weekday = [0] * 7
    for d, c in days:
        by_weekday[d.weekday()] += c
    busiest = WEEKDAYS[by_weekday.index(max(by_weekday))]
    weeks = weekly_totals(days)
    path = trace_path(weeks, 40, 150, 1120, 70)
    updated = days[-1][0].strftime("%d %b %Y") if days else ""

    stats = [
        (f"{total:,}", "contributions in the last year"),
        (f"{active}", "active days"),
        (f"{longest} days", "longest streak"),
        (f"{max(weeks):,}", "contributions in the busiest week"),
        (busiest, "busiest day of the week"),
    ]
    cells = []
    col = 1120 / len(stats)
    for i, (value, label) in enumerate(stats):
        x = 40 + i * col
        cells.append(
            f'<text x="{x:.0f}" y="78" class="value">{value}</text>'
            f'<text x="{x:.0f}" y="102" class="label">{label}</text>'
        )

    t = theme
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="250" viewBox="0 0 1200 250" role="img" aria-labelledby="title">
<title id="title">{total:,} contributions in the last year; longest streak {longest} days</title>
<style>
  .head {{ font: 600 15px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: {t['muted']}; }}
  .value {{ font: 700 30px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: {t['text']}; }}
  .label {{ font: 400 14px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: {t['muted']}; }}
  .note {{ font: 400 12px 'Segoe UI', 'Helvetica Neue', Arial, sans-serif; fill: {t['muted']}; }}
  .trace {{ fill: none; stroke: {t['trace']}; stroke-width: 2.2; stroke-linejoin: round; stroke-linecap: round;
           stroke-dasharray: 3000; stroke-dashoffset: 3000; animation: draw 2.4s ease-out forwards; }}
  @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  .dot {{ opacity: 0; animation: show 0.4s ease-out 2.4s forwards; }}
  @keyframes show {{ to {{ opacity: 1; }} }}
  @media (prefers-reduced-motion: reduce) {{ .trace {{ animation: none; stroke-dashoffset: 0; }} .dot {{ animation: none; opacity: 1; }} }}
</style>
<rect width="1200" height="250" rx="14" fill="{t['bg']}"/>
<text x="40" y="38" class="head">Activity on GitHub, most of it in private repositories</text>
{''.join(cells)}
<line x1="40" y1="128" x2="1160" y2="128" stroke="{t['rule']}"/>
<path d="{path}" class="trace"/>
<circle cx="{40 + 1120:.1f}" cy="{150 + 70 - (weeks[-1] / (max(weeks) or 1)) * 70:.1f}" r="4" fill="{t['accent']}" class="dot"/>
<text x="1160" y="242" class="note" text-anchor="end">Contributions per week, updated {updated}</text>
</svg>
"""


def main() -> None:
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    login, out_dir = sys.argv[1], Path(sys.argv[2])
    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        raise SystemExit("GITHUB_TOKEN is not set")
    total, days = fetch_days(login, token)
    if not days:
        raise SystemExit("The contribution calendar came back empty")
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, theme in THEMES.items():
        (out_dir / f"activity-{name}.svg").write_text(render(theme, total, days), encoding="utf-8")
    print(f"total={total} days={len(days)}")


if __name__ == "__main__":
    main()
