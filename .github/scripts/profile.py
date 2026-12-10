"""Refresh the profile's two local SVGs. Only the Python standard library is required."""
import json
import os
import time
import urllib.request
from urllib.error import URLError
from collections import Counter
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

USER = "whoankitchauhan"
ASSETS = Path(__file__).resolve().parents[2] / "assets"
BG, INK, DIM = "#101329", "#f5f5ff", "#bec2dd"
CYAN, PINK, YELLOW, LILAC = "#62f5ed", "#ff83c1", "#ffd879", "#af9dff"


def fetch(url, payload=None, github=False, retries=3):
    headers = {"User-Agent": "ankit-profile", "Accept": "application/json"}
    if github:
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    data = None
    if payload:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload).encode()
    request = urllib.request.Request(url, data=data, headers=headers)
    for attempt in range(retries):
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return json.load(response)
        except (URLError, TimeoutError, json.JSONDecodeError):
            if attempt == retries - 1:
                raise
            time.sleep(2 ** attempt)


def leetcode_data():
    endpoints = [
        f"https://leetcode-api-pied.vercel.app/user/{USER}",
        f"https://alfa-leetcode-api.onrender.com/{USER}/solved",
    ]
    errors = []
    for url in endpoints:
        try:
            data = fetch(url)
            if "submitStats" in data:
                counts = {
                    item["difficulty"]: item["count"]
                    for item in data["submitStats"]["acSubmissionNum"]
                }
                data = {
                    "easySolved": counts["Easy"],
                    "mediumSolved": counts["Medium"],
                    "hardSolved": counts["Hard"],
                    "solvedProblem": counts["All"],
                }
            return data
        except (URLError, TimeoutError, json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
            errors.append(f"{url}: {error}")
    raise RuntimeError("Unable to fetch LeetCode activity; " + " | ".join(errors))


def calendar(start, today):
    days = {}
    query = """query($name:String!,$from:DateTime!,$to:DateTime!){
      user(login:$name){contributionsCollection(from:$from,to:$to){
        contributionCalendar{weeks{contributionDays{date contributionCount}}}
      }}
    }"""
    for year in range(start.year, today.year + 1):
        first = max(start, date(year, 1, 1))
        last = min(today, date(year, 12, 31))
        variables = {"name": USER, "from": f"{first}T00:00:00Z",
                     "to": f"{last}T23:59:59Z"}
        result = fetch("https://api.github.com/graphql", {"query": query, "variables": variables}, True)
        weeks = result["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
        for week in weeks:
            for item in week["contributionDays"]:
                day = date.fromisoformat(item["date"])
                if first <= day <= last:
                    days[day] = item["contributionCount"]
    if len(days) != (today - start).days + 1:
        raise ValueError("Incomplete GitHub calendar")
    return days


def svg(width, height, title, shapes):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
            f'viewBox="0 0 {width} {height}" role="img"><title>{escape(title)}</title>'
            f'<rect width="100%" height="100%" rx="16" fill="{BG}"/>'
            + "".join(shapes) + "</svg>\n")


def label(x, y, value, size=16, color=INK, weight=500):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" '
            f'font-family="system-ui,sans-serif">{escape(str(value))}</text>')


def streaks(days, today):
    current = longest = 0
    for day in sorted(days):
        current = current + 1 if days[day] else 0
        longest = max(current, longest)
        if day == today - timedelta(days=1):
            yesterday = current
    return (current if days.get(today) else locals().get("yesterday", 0)), longest


def github_card(start, today, days, public, original, languages):
    current, longest = streaks(days, today)
    s = [label(32, 37, "GITHUB  /  ENGINEERING ACTIVITY", 21, CYAN, 700),
         label(32, 64, f"Public activity through {today:%d %b %Y} UTC", 16, DIM)]
    for i, (number, name, color) in enumerate([
        ((today-start).days, "days since joining", CYAN),
        (current, "day current streak", PINK), (longest, "day best streak", YELLOW),
        (public, "public repos", LILAC)]):
        x = 32 + 215*i
        s += [label(x, 124, f"{number:,}", 46, color, 750), label(x, 151, name, 18)]
    s += [label(32, 204, "Last 26 weeks", 19, INK, 700)]
    monday = today - timedelta(days=today.weekday() + 25*7)
    colors = ["#282e48", "#345b74", "#397e90", "#4fbdbe", CYAN]
    for i in range(26*7):
        day = monday + timedelta(days=i)
        if day > today:
            break
        count = days.get(day, 0)
        level = sum(count >= cutoff for cutoff in [1, 3, 6, 10])
        x, y = 32 + i//7*15, 223 + i%7*15
        s.append(f'<rect x="{x}" y="{y}" width="12" height="12" rx="3" fill="{colors[level]}"><title>{day}: {count}</title></rect>')
    s.extend([label(470, 225, f"{sum(days.values()):,} lifetime contributions", 22, INK, 700),
              label(470, 258, f"{sum(n > 0 for n in days.values()):,} active days", 21, CYAN),
              label(470, 290, f"{original} non-fork public repositories", 18, DIM),
              label(32, 362, "Top primary languages by non-fork repository count", 17, DIM),
              label(32, 396, "    /    ".join(f"{lang}  {n}" for lang,n in languages.most_common(4)), 21, LILAC, 700)])
    return svg(900, 420, f"GitHub: {public} public repositories, {current} day streak, best {longest}", s)


def leetcode_card(today, data):
    counts = [data[key] for key in ("easySolved", "mediumSolved", "hardSolved")]
    total = data["solvedProblem"]
    if not all(type(n) is int and n >= 0 for n in counts) or sum(counts) != total:
        raise ValueError("Invalid LeetCode difficulty breakdown")
    s = [label(32, 39, "LEETCODE  /  PROBLEMS SOLVED", 21, YELLOW, 700),
         label(32, 105, total, 56, INK, 750), label(32, 136, "unique problems", 17, DIM)]
    left = 0
    for i, (name, count, color) in enumerate(zip(["Easy", "Medium", "Hard"], counts, [CYAN, YELLOW, PINK])):
        x = 298+i*190
        s += [label(x, 91, count, 37, color, 750), label(x, 123, name, 18, DIM)]
        width = 835*count/max(1,total)
        s.append(f'<rect x="{32+left:.2f}" y="163" width="{width:.2f}" height="9" fill="{color}"/>')
        left += width
    s.append(label(32, 208, f"@{USER}   /   Snapshot {today:%d %b %Y}", 16, DIM))
    return svg(900, 230, f"{total} LeetCode problems solved", s)


def refresh():
    today = datetime.now(timezone.utc).date()
    user = fetch(f"https://api.github.com/users/{USER}", github=True)
    start = date.fromisoformat(user["created_at"][:10])
    repos = []
    for page in range(1, user["public_repos"]//100 + 2):
        batch = fetch(f"https://api.github.com/users/{USER}/repos?per_page=100&page={page}", github=True)
        repos.extend(r for r in batch if not r["fork"])
        if len(batch) < 100:
            break
    languages = Counter(r["language"] for r in repos if r["language"])
    card = github_card(start, today, calendar(start, today), user["public_repos"], len(repos), languages)
    (ASSETS/"github.svg").write_text(card)
    data = leetcode_data()
    (ASSETS/"leetcode.svg").write_text(leetcode_card(today, data))


if __name__ == "__main__":
    refresh()
