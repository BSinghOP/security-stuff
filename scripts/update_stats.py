#!/usr/bin/env python3
"""Regenerate the stats block in README.md from progress.yml and the writeups/ folder.

Usage: python3 scripts/update_stats.py
"""
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
START, END = "<!-- STATS:START -->", "<!-- STATS:END -->"

PHASES = [  # (first week, last week, focus) for the 10-week plan
    (1, 2, "Auth, access control, SQLi, XSS"),
    (3, 3, "CSRF, SSRF, Juice Shop + audit checklist"),
    (4, 4, "Linux privesc + VPS hardening"),
    (5, 5, "JWT, OAuth, GraphQL, API + sample report"),
    (6, 6, "Recon pipeline + start hunting"),
    (7, 8, "Cloud security"),
    (9, 10, "Hunting, LLM labs, writeups"),
]


def streak(days: set[date], today: date) -> int:
    d = today if today in days else today - timedelta(days=1)
    n = 0
    while d in days:
        n += 1
        d -= timedelta(days=1)
    return n


def main() -> None:
    data = yaml.safe_load((ROOT / "progress.yml").read_text()) or {}
    labs = data.get("labs") or []
    start = data.get("start_date") or date.today()
    if isinstance(start, str):
        start = date.fromisoformat(start)
    today = date.today()

    lab_days = {e["date"] if isinstance(e["date"], date) else date.fromisoformat(str(e["date"])) for e in labs}
    writeups = [p for p in (ROOT / "writeups").rglob("*.md") if p.name.lower() not in ("readme.md", "template.md")]
    hours = sum(int(e.get("time_min") or 0) for e in labs) / 60

    week = max(1, (today - start).days // 7 + 1) if today >= start else 0
    focus = next((f for a, b, f in PHASES if a <= week <= b), "Plan complete" if week > 10 else "Not started")
    last7 = sum(1 for d in (e["date"] for e in labs)
                if (today - (d if isinstance(d, date) else date.fromisoformat(str(d)))).days < 7)

    lines = [
        START,
        f"**Week {week}/10:** {focus}  ",
        f"_Updated {today.isoformat()}_",
        "",
        "| Labs solved | Writeups | Last 7 days | Streak | Hours logged |",
        "|---|---|---|---|---|",
        f"| {len(labs)} | {len(writeups)} | {last7} | {streak(lab_days, today)} days | {hours:.1f} |",
        "",
    ]

    courses = data.get("courses") or []
    if courses:
        lines.append("**Courses:** " + " · ".join(
            f"{c['name']} {len(c.get('modules_done') or [])}/{c['total_modules']} modules" for c in courses))
        lines.append("")

    by_topic = Counter(e.get("topic", "other") for e in labs)
    if by_topic:
        lines += ["| Topic | Labs |", "|---|---|"]
        lines += [f"| {t} | {n} |" for t, n in by_topic.most_common()]
        lines.append("")

    by_platform = Counter(e.get("platform", "other") for e in labs)
    if by_platform:
        lines.append("**By platform:** " + " · ".join(f"{p} {n}" for p, n in by_platform.most_common()))
        lines.append("")

    recent = sorted(labs, key=lambda e: str(e["date"]), reverse=True)[:5]
    if recent:
        lines += ["**Recent:**", ""]
        for e in recent:
            link = f" ([writeup]({e['writeup']}))" if e.get("writeup") else ""
            lines.append(f"- {e['date']} · {e.get('platform')} · {e['lab']}{link}")
        lines.append("")

    lines.append(END)
    block = "\n".join(lines)

    readme = ROOT / "README.md"
    text = readme.read_text()
    if START in text and END in text:
        pre, rest = text.split(START, 1)
        post = rest.split(END, 1)[1]
        text = pre + block + post
    else:
        text = text.rstrip() + "\n\n## Progress\n\n" + block + "\n"
    readme.write_text(text)
    print(f"Stats updated: {len(labs)} labs, {len(writeups)} writeups, week {week}")


if __name__ == "__main__":
    main()
