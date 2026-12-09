#!/usr/bin/env python3
"""Import my real LeetCode activity from my public profile.

Writes:
  tracker/daily.csv    submissions per day since START (what LeetCode's own calendar shows)
  tracker/profile.json solved totals by difficulty

With --add-recent it also appends my most recent accepted problems (LeetCode only
exposes the last ~20) to tracker/log.csv, with the category left blank for me to fill in.

Usage:
  python3 tracker/fetch_leetcode.py <leetcode-username> [--add-recent]
  LEETCODE_USERNAME=<name> python3 tracker/fetch_leetcode.py

The profile must be public. Only the Python standard library is used.
"""
import csv
import datetime as dt
import json
import os
import sys
import urllib.request

from update import START, TRACKER, today

URL = "https://leetcode.com/graphql"
HEADERS = {
    "Content-Type": "application/json",
    "Referer": "https://leetcode.com",
    "User-Agent": "Mozilla/5.0 (leetcode-patterns tracker)",
}

PROFILE_QUERY = """
query profile($username: String!, $year: Int) {
  matchedUser(username: $username) {
    submitStatsGlobal { acSubmissionNum { difficulty count } }
    userCalendar(year: $year) { submissionCalendar }
  }
}"""

RECENT_QUERY = """
query recent($username: String!, $limit: Int!) {
  recentAcSubmissionList(username: $username, limit: $limit) { title titleSlug timestamp }
}"""

QUESTION_QUERY = """
query question($titleSlug: String!) {
  question(titleSlug: $titleSlug) { questionFrontendId difficulty }
}"""


def graphql(query, variables):
    body = json.dumps({"query": query, "variables": variables}).encode()
    req = urllib.request.Request(URL, data=body, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=30) as resp:
        data = json.load(resp)
    if data.get("errors"):
        raise SystemExit(f"LeetCode returned an error: {data['errors'][0].get('message')}")
    return data["data"]


def fetch_profile(username):
    calendar, solved = {}, {}
    for year in range(START.year, today().year + 1):
        user = graphql(PROFILE_QUERY, {"username": username, "year": year})["matchedUser"]
        if user is None:
            raise SystemExit(f"No public LeetCode profile called {username!r}.")
        for ts, count in json.loads(user["userCalendar"]["submissionCalendar"] or "{}").items():
            day = dt.datetime.fromtimestamp(int(ts), dt.timezone.utc).date()
            calendar[day] = calendar.get(day, 0) + int(count)
        solved = {s["difficulty"]: s["count"] for s in user["submitStatsGlobal"]["acSubmissionNum"]}
    return calendar, solved


def write_daily(calendar):
    path = os.path.join(TRACKER, "daily.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["date", "submissions"])
        d = START
        while d <= today():
            w.writerow([d.isoformat(), calendar.get(d, 0)])
            d += dt.timedelta(days=1)
    return path


def add_recent(username):
    path = os.path.join(TRACKER, "log.csv")
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fields, rows = reader.fieldnames, list(reader)
    seen = {(r["date"], r["slug"]) for r in rows}
    recent = graphql(RECENT_QUERY, {"username": username, "limit": 20})["recentAcSubmissionList"]
    added = 0
    for item in sorted(recent, key=lambda s: int(s["timestamp"])):
        day = dt.datetime.fromtimestamp(int(item["timestamp"]), dt.timezone.utc).date()
        key = (day.isoformat(), item["titleSlug"])
        if day < START or key in seen:
            continue
        q = graphql(QUESTION_QUERY, {"titleSlug": item["titleSlug"]})["question"] or {}
        rows.append({
            "date": key[0], "number": q.get("questionFrontendId", ""), "title": item["title"],
            "slug": item["titleSlug"], "difficulty": q.get("difficulty", ""), "category": "",
            "minutes": "", "hint": "", "redos": "0", "notes": "imported from LeetCode recent accepted",
        })
        seen.add(key)
        added += 1
    rows.sort(key=lambda r: r["date"])
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    return added


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    username = args[0] if args else os.environ.get("LEETCODE_USERNAME", "")
    if not username:
        raise SystemExit("Give a LeetCode username: python3 tracker/fetch_leetcode.py <username>")
    calendar, solved = fetch_profile(username)
    write_daily(calendar)
    with open(os.path.join(TRACKER, "profile.json"), "w", encoding="utf-8") as f:
        json.dump({"username": username, "fetched": today().isoformat(), "solved": solved}, f, indent=2)
    since = sum(v for d, v in calendar.items() if START <= d <= today())
    print(f"{username}: {solved.get('All', 0)} solved in total; {since} submissions since {START}.")
    if "--add-recent" in sys.argv:
        print(f"Added {add_recent(username)} recent accepted problems to tracker/log.csv.")


if __name__ == "__main__":
    main()
