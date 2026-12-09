#!/usr/bin/env python3
"""Rebuild the progress tracker.

Reads:
  tracker/log.csv      one row per problem I solved (I add these by hand)
  tracker/daily.csv    daily LeetCode submission counts (written by fetch_leetcode.py)
  tracker/profile.json LeetCode solved totals (written by fetch_leetcode.py)

Writes:
  tracker/heatmap.svg  daily activity since START
  tracker/weekly.svg   activity per week since START
  README.md            the section between the PROGRESS markers
  review.md            the section between the REVIEW markers

Run from anywhere:  python3 tracker/update.py
Only the Python standard library is used.
"""
import csv
import datetime as dt
import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRACKER = os.path.join(ROOT, "tracker")
START = dt.date(2026, 10, 7)
REDO_GAPS = [1, 3, 7, 21]  # days after first solve (spaced redo schedule)

# NeetCode 150 categories in roadmap order, with problem counts.
CATEGORIES = [
    ("Arrays and Hashing", 9), ("Two Pointers", 5), ("Sliding Window", 6),
    ("Stack", 7), ("Binary Search", 7), ("Linked List", 11), ("Trees", 15),
    ("Tries", 3), ("Heap / Priority Queue", 7), ("Backtracking", 9),
    ("Graphs", 13), ("Advanced Graphs", 6), ("1-D Dynamic Programming", 12),
    ("2-D Dynamic Programming", 11), ("Greedy", 8), ("Intervals", 6),
    ("Math and Geometry", 8), ("Bit Manipulation", 7),
]
GREENS = ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"]
FONT = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'


def today():
    override = os.environ.get("TRACKER_TODAY")
    return dt.date.fromisoformat(override) if override else dt.date.today()


def parse_date(text):
    return dt.date.fromisoformat(text.strip())


def read_csv(name):
    path = os.path.join(TRACKER, name)
    if not os.path.exists(path):
        return []
    with open(path, newline="", encoding="utf-8") as f:
        rows = [{k: (v or "").strip() for k, v in r.items()} for r in csv.DictReader(f)]
    return [r for r in rows if r.get("date") and not r["date"].startswith("#")]


def read_profile():
    path = os.path.join(TRACKER, "profile.json")
    if not os.path.exists(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def daily_activity(log, daily):
    """Activity per day: imported LeetCode submissions where we have them,
    otherwise the number of problems logged by hand that day."""
    logged = Counter(parse_date(r["date"]) for r in log)
    imported = {parse_date(r["date"]): int(r["submissions"] or 0) for r in daily}
    days = {}
    d, end = START, today()
    while d <= end:
        days[d] = imported[d] if d in imported else logged.get(d, 0)
        d += dt.timedelta(days=1)
    return days


def streaks(days):
    longest = run = 0
    for d in sorted(days):
        run = run + 1 if days[d] > 0 else 0
        longest = max(longest, run)
    current = 0
    d = max(days)
    if days[d] == 0:  # today not done yet: count the streak up to yesterday
        d -= dt.timedelta(days=1)
    while d in days and days[d] > 0:
        current += 1
        d -= dt.timedelta(days=1)
    return current, longest


def level(value, peak):
    if value <= 0 or peak <= 0:
        return 0
    return min(4, 1 + int(3 * value / peak))


def heatmap_svg(days):
    cell, gap, left, top = 13, 3, 34, 34
    first_monday = START - dt.timedelta(days=START.weekday())
    end = max(days)
    weeks = (end - first_monday).days // 7 + 1
    width = max(left + weeks * (cell + gap) + 10, 260)
    height = top + 7 * (cell + gap) + 34
    peak = max(days.values()) if days else 0
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" {FONT}>',
           f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
           f'<text x="{left}" y="14" font-size="12" font-weight="600" fill="#24292f">'
           f'Daily activity since {START:%d %b %Y}</text>']
    for row, name in ((0, "Mon"), (2, "Wed"), (4, "Fri")):
        y = top + row * (cell + gap) + cell - 2
        out.append(f'<text x="0" y="{y}" font-size="10" fill="#57606a">{name}</text>')
    last_month = None
    for w in range(weeks):
        week_start = first_monday + dt.timedelta(weeks=w)
        x = left + w * (cell + gap)
        shown = max(week_start, START)
        if shown.month != last_month and shown <= end:
            out.append(f'<text x="{x}" y="{top - 6}" font-size="10" fill="#57606a">{shown:%b}</text>')
            last_month = shown.month
        for r in range(7):
            d = week_start + dt.timedelta(days=r)
            if d < START or d > end:
                continue
            y = top + r * (cell + gap)
            fill = GREENS[level(days[d], peak)]
            out.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" fill="{fill}">'
                       f'<title>{d.isoformat()}: {days[d]}</title></rect>')
    ly = height - 14
    out.append(f'<text x="{left}" y="{ly + 10}" font-size="10" fill="#57606a">Less</text>')
    for i, colour in enumerate(GREENS):
        out.append(f'<rect x="{left + 30 + i * 16}" y="{ly}" width="{cell}" height="{cell}" rx="2" fill="{colour}"/>')
    out.append(f'<text x="{left + 30 + 5 * 16 + 4}" y="{ly + 10}" font-size="10" fill="#57606a">More</text>')
    out.append("</svg>")
    return "\n".join(out)


def weekly_totals(days):
    totals = {}
    for d, v in days.items():
        week_start = d - dt.timedelta(days=d.weekday())
        totals[week_start] = totals.get(week_start, 0) + v
    return sorted(totals.items())


def weekly_svg(weeks):
    bar, gap, left, top, chart_h = 30, 10, 36, 34, 140
    width = left + len(weeks) * (bar + gap) + 10
    height = top + chart_h + 40
    peak = max((v for _, v in weeks), default=0) or 1
    base = top + chart_h
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" {FONT}>',
           f'<rect width="{width}" height="{height}" fill="#ffffff"/>',
           f'<text x="{left}" y="14" font-size="12" font-weight="600" fill="#24292f">Activity per week</text>',
           f'<line x1="{left - 4}" y1="{base}" x2="{width - 6}" y2="{base}" stroke="#d0d7de"/>']
    for i, (week_start, v) in enumerate(weeks):
        x = left + i * (bar + gap)
        h = round(chart_h * v / peak)
        out.append(f'<rect x="{x}" y="{base - h}" width="{bar}" height="{h}" rx="3" fill="#40c463"/>')
        out.append(f'<text x="{x + bar / 2}" y="{base - h - 4}" font-size="10" text-anchor="middle" '
                   f'fill="#24292f">{v}</text>')
        out.append(f'<text x="{x + bar / 2}" y="{base + 14}" font-size="9" text-anchor="middle" '
                   f'fill="#57606a">{week_start:%d %b}</text>')
    out.append(f'<text x="{left}" y="{height - 4}" font-size="9" fill="#57606a">Week starting (Monday)</text>')
    out.append("</svg>")
    return "\n".join(out)


def progress_markdown(log, days, profile):
    now = today()
    active = sum(1 for v in days.values() if v > 0)
    current, longest = streaks(days)
    difficulty = Counter(r.get("difficulty", "").capitalize() or "Unknown" for r in log)
    by_category = Counter(r.get("category", "") for r in log)
    known = {name for name, _ in CATEGORIES}
    lines = [
        f"_Last updated {now:%d %b %Y} by `tracker/update.py`._",
        "",
        f"| Since {START:%d %b %Y} | |",
        "|---|---|",
        f"| Days active | {active} of {len(days)} |",
        f"| Current streak | {current} days |",
        f"| Longest streak | {longest} days |",
        f"| Problems logged here | {len(log)} (Easy {difficulty.get('Easy', 0)}, "
        f"Medium {difficulty.get('Medium', 0)}, Hard {difficulty.get('Hard', 0)}) |",
    ]
    if profile:
        s = profile["solved"]
        lines.append(f"| LeetCode profile total (all time, fetched {profile['fetched']}) | "
                     f"{s.get('All', 0)} (Easy {s.get('Easy', 0)}, Medium {s.get('Medium', 0)}, "
                     f"Hard {s.get('Hard', 0)}) |")
    lines += [
        "",
        "![Daily activity](tracker/heatmap.svg)",
        "",
        "![Activity per week](tracker/weekly.svg)",
        "",
        "| # | Category | Logged | Explanation |",
        "|---|---|---|---|",
    ]
    explained = 0
    for i, (name, target) in enumerate(CATEGORIES, 1):
        folder = _category_folder(i, name)
        has_doc = os.path.exists(os.path.join(ROOT, folder, "README.md"))
        explained += has_doc
        doc = f"[{folder}]({folder}/README.md)" if has_doc else "—"
        lines.append(f"| {i:02d} | {name} | {by_category.get(name, 0)} / {target} | {doc} |")
    other = sum(n for c, n in by_category.items() if c not in known)
    if other:
        lines.append(f"| | Other / not categorised | {other} | |")
    lines.append(f"| | **Total** | **{len(log)}** | **{explained} / {len(CATEGORIES)}** |")
    return "\n".join(lines)


def _category_folder(i, name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"{i:02d}-{slug}"


def review_markdown(log):
    now = today()
    due, upcoming = [], []
    for r in log:
        done = int(r.get("redos") or 0)
        if done >= len(REDO_GAPS):
            continue
        when = parse_date(r["date"]) + dt.timedelta(days=REDO_GAPS[done])
        item = (when, r, f"+{REDO_GAPS[done]}")
        if when <= now:
            due.append(item)
        elif when <= now + dt.timedelta(days=7):
            upcoming.append(item)
    finished = sum(1 for r in log if int(r.get("redos") or 0) >= len(REDO_GAPS))

    def table(items):
        if not items:
            return ["_Nothing here._"]
        rows = ["| Due | Redo | Problem | Category |", "|---|---|---|---|"]
        for when, r, gap in sorted(items, key=lambda t: t[0]):
            name = f"{r.get('number', '')}. {r.get('title', '')}".strip(". ")
            link = f"[{name}](https://leetcode.com/problems/{r['slug']}/)" if r.get("slug") else name
            rows.append(f"| {when:%a %d %b} | {gap} | {link} | {r.get('category', '')} |")
        return rows

    lines = [f"_Last updated {now:%d %b %Y}. {finished} problems have finished all four redos._", "",
             "### Due now", ""] + table(due) + ["", "### Next 7 days", ""] + table(upcoming)
    return "\n".join(lines)


def replace_between(path, name, body):
    start, end = f"<!-- {name}:START -->", f"<!-- {name}:END -->"
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if start not in text or end not in text:
        raise SystemExit(f"{os.path.relpath(path, ROOT)} is missing the {start} / {end} markers")
    pattern = re.compile(re.escape(start) + r".*?" + re.escape(end), re.S)
    new = pattern.sub(lambda _: f"{start}\n{body}\n{end}", text)
    if new != text:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)


def write(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    log, daily, profile = read_csv("log.csv"), read_csv("daily.csv"), read_profile()
    days = daily_activity(log, daily)
    write(os.path.join(TRACKER, "heatmap.svg"), heatmap_svg(days))
    write(os.path.join(TRACKER, "weekly.svg"), weekly_svg(weekly_totals(days)))
    replace_between(os.path.join(ROOT, "README.md"), "PROGRESS", progress_markdown(log, days, profile))
    replace_between(os.path.join(ROOT, "review.md"), "REVIEW", review_markdown(log))
    print(f"Tracker updated: {len(log)} problems logged, {sum(1 for v in days.values() if v)} active days.")


if __name__ == "__main__":
    main()
