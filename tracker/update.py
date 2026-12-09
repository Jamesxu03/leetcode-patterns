#!/usr/bin/env python3
"""Rebuild the progress tracker.

Reads:
  tracker/log.csv      one row per problem I solved (I add these by hand)
  tracker/daily.csv    daily LeetCode submission counts (written by fetch_leetcode.py)
  tracker/profile.json LeetCode solved totals (written by fetch_leetcode.py)
  tracker/neetcode150.csv  the real NeetCode 150 list (from neetcode.io/practice)

Writes:
  tracker/heatmap.svg  daily activity since START
  tracker/weekly.svg   activity per week since START
  tracker/roadmap.svg  the NeetCode roadmap, each topic with my progress bar
  neetcode150.md       checklist of all 150 problems, ticked from log.csv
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

# The NeetCode roadmap (neetcode.io/roadmap): where each topic sits (column, row)
# and which topics must come first. Drawn by roadmap_svg().
ROADMAP = {
    "Arrays & Hashing": (2.5, 0), "Two Pointers": (2, 1), "Stack": (3.2, 1),
    "Binary Search": (1, 2), "Sliding Window": (2, 2), "Linked List": (3, 2),
    "Trees": (2, 3), "Tries": (1, 4), "Backtracking": (3, 4),
    "Heap / Priority Queue": (1.5, 5), "Graphs": (3, 5), "1-D Dynamic Programming": (4, 5),
    "Intervals": (0, 6), "Greedy": (1, 6), "Advanced Graphs": (2, 6),
    "2-D Dynamic Programming": (3.5, 6), "Bit Manipulation": (4.5, 6),
    "Math & Geometry": (4, 7),
}
EDGES = [
    ("Arrays & Hashing", "Two Pointers"), ("Arrays & Hashing", "Stack"),
    ("Two Pointers", "Binary Search"), ("Two Pointers", "Sliding Window"),
    ("Two Pointers", "Linked List"), ("Binary Search", "Trees"),
    ("Sliding Window", "Trees"), ("Linked List", "Trees"), ("Trees", "Tries"),
    ("Trees", "Heap / Priority Queue"), ("Trees", "Backtracking"),
    ("Backtracking", "Graphs"), ("Backtracking", "1-D Dynamic Programming"),
    ("Heap / Priority Queue", "Intervals"), ("Heap / Priority Queue", "Greedy"),
    ("Heap / Priority Queue", "Advanced Graphs"), ("Graphs", "Advanced Graphs"),
    ("Graphs", "2-D Dynamic Programming"), ("1-D Dynamic Programming", "2-D Dynamic Programming"),
    ("1-D Dynamic Programming", "Bit Manipulation"), ("2-D Dynamic Programming", "Math & Geometry"),
    ("Bit Manipulation", "Math & Geometry"),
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


def read_neetcode():
    """The 150 problems, in roadmap order: list of dicts with category/title/slug/difficulty."""
    with open(os.path.join(TRACKER, "neetcode150.csv"), newline="", encoding="utf-8") as f:
        return [{k: v.strip() for k, v in r.items()} for r in csv.DictReader(f)]


def categories(nc):
    """[(category, number of problems)] in the order of neetcode150.csv."""
    counts = Counter(p["category"] for p in nc)
    return [(c, counts[c]) for c in dict.fromkeys(p["category"] for p in nc)]


def fill_from_neetcode(log, nc):
    """Log rows only need a slug: fill in title, category and difficulty for NeetCode 150 problems."""
    by_slug = {p["slug"]: p for p in nc}
    for r in log:
        p = by_slug.get(r.get("slug", ""))
        if p:
            r["category"] = p["category"]
            r["title"] = r.get("title") or p["title"]
            r["difficulty"] = r.get("difficulty") or p["difficulty"]
    return log


def first_solved(log):
    """slug -> date first solved."""
    out = {}
    for r in sorted(log, key=lambda r: r["date"]):
        out.setdefault(r.get("slug", ""), parse_date(r["date"]))
    return out


def problem_folder(nc, p):
    """Folder for one problem: <NN-category>/<slug>."""
    cats = [c for c, _ in categories(nc)]
    i = cats.index(p["category"]) + 1
    return f"{category_folder(i, p['category'])}/{p['slug']}"


def has_worked_example(nc, p):
    folder = os.path.join(ROOT, problem_folder(nc, p))
    return all(os.path.exists(os.path.join(folder, f)) for f in ("README.md", "solution.py"))


def my_attempt(nc, p):
    """My own attempt file in the problem folder (attempt*.py), if I've written one."""
    folder = os.path.join(ROOT, problem_folder(nc, p))
    if not os.path.isdir(folder):
        return None
    names = sorted(n for n in os.listdir(folder) if n.startswith("attempt") and n.endswith(".py"))
    return f"{problem_folder(nc, p)}/{names[-1]}" if names else None


def worked_by_category(nc):
    return Counter(p["category"] for p in nc if has_worked_example(nc, p))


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


def solved_by_category(log, nc):
    slugs = {r.get("slug") for r in log}
    return Counter(p["category"] for p in nc if p["slug"] in slugs)


def progress_markdown(log, days, profile, nc):
    now = today()
    active = sum(1 for v in days.values() if v > 0)
    current, longest = streaks(days)
    in_list = {p["slug"] for p in nc}
    solved = solved_by_category(log, nc)
    worked = worked_by_category(nc)
    nc_difficulty = Counter(p["difficulty"] for p in nc if p["slug"] in {r.get("slug") for r in log})
    others = {r.get("slug") or r.get("title") for r in log if r.get("slug") not in in_list}
    lines = [
        f"_Last updated {now:%d %b %Y} by `tracker/update.py`._",
        "",
        f"| Since {START:%d %b %Y} | |",
        "|---|---|",
        f"| Worked examples written (solution, rationale, diagram) | {sum(worked.values())} / {len(nc)} |",
        f"| NeetCode 150 solved by me (from my log) | {sum(solved.values())} / {len(nc)} "
        f"(Easy {nc_difficulty.get('Easy', 0)}, Medium {nc_difficulty.get('Medium', 0)}, "
        f"Hard {nc_difficulty.get('Hard', 0)}) |",
        f"| Other problems logged | {len(others)} |",
        f"| Days active | {active} of {len(days)} |",
        f"| Current streak | {current} days |",
        f"| Longest streak | {longest} days |",
    ]
    if profile:
        s = profile["solved"]
        lines.append(f"| LeetCode profile total (all time, fetched {profile['fetched']}) | "
                     f"{s.get('All', 0)} (Easy {s.get('Easy', 0)}, Medium {s.get('Medium', 0)}, "
                     f"Hard {s.get('Hard', 0)}) |")
    lines += [
        "",
        "![NeetCode 150 roadmap with my progress](tracker/roadmap.svg)",
        "",
        "Every problem, with its worked example and my progress: **[neetcode150.md](neetcode150.md)**",
        "",
        "![Daily activity](tracker/heatmap.svg)",
        "",
        "![Activity per week](tracker/weekly.svg)",
        "",
        "| # | Category | Worked examples | Solved by me | Explanation |",
        "|---|---|---|---|---|",
    ]
    explained = 0
    cats = categories(nc)
    for i, (name, total) in enumerate(cats, 1):
        folder = category_folder(i, name)
        has_doc = os.path.exists(os.path.join(ROOT, folder, "README.md"))
        explained += has_doc
        doc = f"[{name} pattern]({folder}/README.md)" if has_doc else "—"
        w = worked.get(name, 0)
        mark = " ✅" if w == total else ""
        lines.append(f"| {i:02d} | {name} | {w} / {total}{mark} | {solved.get(name, 0)} / {total} | {doc} |")
    lines.append(f"| | **Total** | **{sum(worked.values())} / {len(nc)}** | "
                 f"**{sum(solved.values())} / {len(nc)}** | **{explained} / {len(cats)}** |")
    return "\n".join(lines)


def category_folder(i, name):
    slug = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return f"{i:02d}-{slug}"


def roadmap_svg(log, nc):
    """The NeetCode roadmap as a picture. Each topic has two bars:
    blue = worked examples written, green = solved by me."""
    node_w, node_h, col_w, row_h, pad = 150, 62, 165, 88, 20
    solved = solved_by_category(log, nc)
    worked = worked_by_category(nc)
    totals = dict(categories(nc))
    cols = max(c for c, _ in ROADMAP.values())
    rows = max(r for _, r in ROADMAP.values())
    width = int(pad * 2 + cols * col_w + node_w)
    height = int(pad * 2 + 30 + rows * row_h + node_h + 40)

    def box(name):
        c, r = ROADMAP[name]
        return pad + c * col_w, pad + 30 + r * row_h

    def bar(x, y, w, done, total, colour):
        parts = [f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="7" rx="3.5" fill="#d0d7de"/>']
        if done and total:
            parts.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w * min(done, total) / total:.1f}" '
                         f'height="7" rx="3.5" fill="{colour}"/>')
        return parts

    blue, green = "#0969da", "#2da44e"
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
           f'viewBox="0 0 {width} {height}" {FONT}>',
           f'<rect width="{width}" height="{height}" rx="10" fill="#ffffff"/>',
           f'<text x="{pad}" y="{pad + 8}" font-size="15" font-weight="700" fill="#24292f">'
           f'NeetCode 150 roadmap: {sum(worked.values())} worked examples, '
           f'{sum(solved.values())} solved by me</text>']
    for a, b in EDGES:
        ax, ay = box(a)
        bx, by = box(b)
        x1, y1, x2, y2 = ax + node_w / 2, ay + node_h, bx + node_w / 2, by
        mid = (y1 + y2) / 2
        out.append(f'<path d="M{x1:.0f},{y1:.0f} C{x1:.0f},{mid:.0f} {x2:.0f},{mid:.0f} {x2:.0f},{y2:.0f}" '
                   f'fill="none" stroke="#8c959f" stroke-width="1.6"/>')
    for name in ROADMAP:
        x, y = box(name)
        done, notes, total = solved.get(name, 0), worked.get(name, 0), totals.get(name, 0)
        if total and done >= total:
            fill, border = "#dafbe1", green
        elif total and notes >= total:
            fill, border = "#ddf4ff", blue
        else:
            fill, border = "#f6f8fa", "#6e7781"
        label = name.replace("Dynamic Programming", "DP").replace("&", "&amp;")
        out.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{node_w}" height="{node_h}" rx="8" '
                   f'fill="{fill}" stroke="{border}" stroke-width="1.5"/>')
        out.append(f'<text x="{x + node_w / 2:.0f}" y="{y + 19:.0f}" font-size="12" font-weight="600" '
                   f'text-anchor="middle" fill="#24292f">{label}</text>')
        bar_w = node_w - 58
        for row, (count, colour) in enumerate(((notes, blue), (done, green))):
            by = y + 30 + row * 14
            out += bar(x + 12, by, bar_w, count, total, colour)
            out.append(f'<text x="{x + node_w - 12:.0f}" y="{by + 7:.0f}" font-size="10" text-anchor="end" '
                       f'fill="#57606a">{count}/{total}</text>')
    ly = height - 34
    out.append(f'<rect x="{pad}" y="{ly}" width="18" height="7" rx="3.5" fill="{blue}"/>')
    out.append(f'<text x="{pad + 24}" y="{ly + 7}" font-size="11" fill="#24292f">worked example written</text>')
    out.append(f'<rect x="{pad + 170}" y="{ly}" width="18" height="7" rx="3.5" fill="{green}"/>')
    out.append(f'<text x="{pad + 194}" y="{ly + 7}" font-size="11" fill="#24292f">solved by me (from my log)</text>')
    out.append(f'<text x="{pad}" y="{height - 10}" font-size="10" fill="#57606a">'
               f'Layout and problem list from neetcode.io/roadmap. Learn the topic above a line before the one below it.</text>')
    out.append("</svg>")
    return "\n".join(out)


def checklist_markdown(log, nc):
    when = first_solved(log)
    solved = solved_by_category(log, nc)
    worked = worked_by_category(nc)
    lines = [
        "# NeetCode 150 checklist",
        "",
        "All 150 problems in roadmap order. Each problem links to its page in this repo: the problem in",
        "my words, a worked solution with its rationale, and diagrams. The **Solved by me** column comes",
        "from my own log in [`tracker/log.csv`](tracker/log.csv); put my own code in the problem's",
        "folder as `attempt.py` and it is linked here.",
        "",
        "This file is rebuilt by `tracker/update.py`; don't edit it.",
        "",
        f"_Last updated {today():%d %b %Y}: **{sum(worked.values())} / {len(nc)}** worked examples, "
        f"**{sum(solved.values())} / {len(nc)}** solved by me._",
        "",
    ]
    cats = categories(nc)
    for i, (cat, total) in enumerate(cats, 1):
        folder = category_folder(i, cat)
        pattern = (f" · [pattern explanation]({folder}/README.md)"
                   if os.path.exists(os.path.join(ROOT, folder, "README.md")) else "")
        lines += [f"## {i:02d}. {cat}", "",
                  f"Worked examples {worked.get(cat, 0)} / {total} · solved by me {solved.get(cat, 0)} / {total}{pattern}",
                  "",
                  "| Problem | Difficulty | Worked example | Solved by me | My attempt |",
                  "|---|---|---|---|---|"]
        for p in (p for p in nc if p["category"] == cat):
            d = when.get(p["slug"])
            pf = problem_folder(nc, p)
            title = f"[{p['title']}]({pf}/README.md)" if has_worked_example(nc, p) else p["title"]
            ex = f"✅ [solution]({pf}/solution.py)" if has_worked_example(nc, p) else "⬜"
            att = my_attempt(nc, p)
            lines.append(f"| {title} | {p['difficulty']} | {ex} | "
                         f"{'✅ ' + d.isoformat() if d else '⬜'} | {f'[code]({att})' if att else ''} |")
        lines.append("")
    return "\n".join(lines).rstrip()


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
    nc = read_neetcode()
    log = fill_from_neetcode(read_csv("log.csv"), nc)
    daily, profile = read_csv("daily.csv"), read_profile()
    days = daily_activity(log, daily)
    write(os.path.join(TRACKER, "heatmap.svg"), heatmap_svg(days))
    write(os.path.join(TRACKER, "weekly.svg"), weekly_svg(weekly_totals(days)))
    write(os.path.join(TRACKER, "roadmap.svg"), roadmap_svg(log, nc))
    write(os.path.join(ROOT, "neetcode150.md"), checklist_markdown(log, nc))
    replace_between(os.path.join(ROOT, "README.md"), "PROGRESS", progress_markdown(log, days, profile, nc))
    replace_between(os.path.join(ROOT, "review.md"), "REVIEW", review_markdown(log))
    solved = sum(solved_by_category(log, nc).values())
    print(f"Tracker updated: {solved}/{len(nc)} NeetCode 150 solved, {len(log)} log rows, "
          f"{sum(1 for v in days.values() if v)} active days.")


if __name__ == "__main__":
    main()
