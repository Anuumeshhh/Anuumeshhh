import datetime as dt, os, re, urllib.request

USER = os.environ.get("GH_USER", "Anuumeshhh")
CSS = """text{font-family:ui-monospace,Menlo,Consolas,monospace;fill:#8b949e;font-size:12px}
.v{fill:#f0f6fc;font-size:28px;font-weight:bold}.g{fill:#39d353}
.c{animation:pop .4s ease backwards}@keyframes pop{from{opacity:0;transform:translateY(-8px)}}
.s{animation:shine 4s ease-in-out infinite}@keyframes shine{0%,30%,100%{opacity:0}15%{opacity:.55}}
.bar{transform-box:fill-box;transform-origin:50% 100%;animation:grow .7s ease backwards}@keyframes grow{from{transform:scaleY(0)}}
.f{animation:flick .6s steps(2) infinite}@keyframes flick{50%{opacity:.6}}
.b{animation:breathe 3s ease-in-out infinite}@keyframes breathe{50%{transform:translateY(-2px)}}
.z{animation:blink 4s steps(1) infinite}@keyframes blink{92%{opacity:0}96%{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}"""
COLORS = ["#161b22", "#0e4429", "#006d32", "#26a641", "#39d353"]

def fetch():
    req = urllib.request.Request(f"https://github.com/users/{USER}/contributions",
        headers={"X-Requested-With": "XMLHttpRequest", "User-Agent": "profile-stats"})
    html = urllib.request.urlopen(req, timeout=30).read().decode()
    counts = {}
    for target, tip in re.findall(r'<tool-tip[^>]*\bfor="([^"]+)"[^>]*>\s*([^<]+)', html):
        number = re.match(r"([\d,]+) contribution", tip)
        counts[target] = int(number.group(1).replace(",", "")) if number else 0
    days = []
    for tag in re.findall(r"<td[^>]*data-date[^>]*>", html):
        attr = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
        if attr["id"] not in counts:
            raise SystemExit("Missing day counts; GitHub may have changed the page.")
        days.append((dt.date.fromisoformat(attr["data-date"]), int(attr["data-level"]), counts[attr["id"]]))
    if not days:
        raise SystemExit("No contribution days found; GitHub may have changed the page.")
    return sorted(days)

def R(x, y, w, h, fill, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" {extra}/>'

def T(x, y, s, extra=""):
    return f'<text x="{x}" y="{y}" {extra}>{s}</text>'

def save(name, h, body, label):
    with open(name, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 {h}" width="860" height="{h}" role="img" aria-label="{label}"><style>{CSS}</style><rect width="860" height="{h}" rx="10" fill="#0d1117"/>{body}</svg>')

def fox(x, y):
    o, d, w = "#e8822c", "#b85f1c", "#f4efe6"
    return (f'<g transform="translate({x},{y})">' + R(30, 30, 24, 12, o) + R(48, 30, 9, 12, w)
        + '<g class="b">' + R(6, 20, 24, 22, o) + R(12, 26, 12, 16, w)
        + R(2, 0, 32, 22, o) + R(2, -8, 8, 8, d) + R(26, -8, 8, 8, d) + R(2, 14, 32, 8, w)
        + '<g class="z">' + R(9, 8, 4, 4, "#0d1117") + R(23, 8, 4, 4, "#0d1117") + "</g>"
        + R(15, 14, 6, 4, "#0d1117") + "</g></g>")

def robot(x, y):
    m, d = "#9aa7b4", "#5f6b78"
    return (f'<g transform="translate({x},{y})">' + R(2, 34, 30, 8, d)
        + '<g class="b">' + R(6, 18, 24, 18, m) + R(14, 23, 8, 8, "#39d353", 'class="f"')
        + R(3, -4, 30, 22, m) + R(7, 1, 22, 11, "#0d1117")
        + '<g class="z">' + R(11, 4, 4, 4, "#6ee7e0") + R(21, 4, 4, 4, "#6ee7e0") + "</g>"
        + R(17, -10, 2, 6, d) + R(15, -14, 6, 5, "#ff6b5e", 'class="f"') + "</g></g>")

def draw_graph(days):
    ground = 96
    body = R(20, ground, 820, 6, "#5aad3c") + R(20, ground + 6, 820, 8, "#8a5a36")
    for i in range(34):
        body += R(30 + (i * 137) % 600, 14 + (i * 53) % 66, 2, 2, "#c9d1d9", f'class="f" style="animation-delay:-{i % 7 * .3:.1f}s;animation-duration:3s"')
    body += R(64, 22, 24, 24, "#e6ebf1") + R(70, 28, 6, 6, "#cdd5de") + R(78, 37, 6, 6, "#cdd5de")
    body += fox(660, ground - 42) + R(729, 66, 30, 30, "#7d8189") + R(735, 73, 7, 7, "#6f737b") + R(747, 84, 7, 7, "#8b8f97")
    body += R(741, 50, 6, 16, "#6b4423") + R(739, 40, 10, 11, "#ff9d2e", 'class="f"') + R(742, 43, 4, 6, "#ffe56b")
    body += robot(777, ground - 42)

    first = days[0][0]
    sunday = first - dt.timedelta(days=(first.weekday() + 1) % 7)
    month, last_x = first.month, -99
    for date, level, count in days:
        week, row = divmod((date - sunday).days, 7)
        x, y = 54 + week * 14.8, 138 + row * 15
        if date.month != month:
            month = date.month
            if x - last_x > 30:
                body += T(x, 130, date.strftime("%b"))
                last_x = x
        delay = f'style="animation-delay:{(week + row) * .03:.2f}s"'
        body += f'<g class="c" {delay}>' + R(x, y, 12, 12, COLORS[level]) + R(x, y, 12, 2, "#fff", 'opacity=".12"') + R(x, y + 10, 12, 2, "#000", 'opacity=".3"') + f"<title>{date}: {count}</title></g>"
        if level:
            body += R(x, y, 12, 12, "#c8ffd8", f'class="s" opacity="0" style="animation-delay:{week * .06:.2f}s"')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        body += T(22, 148 + row * 15, name)
    total = sum(c for _, _, c in days)
    body += T(54, 264, f"{total:,} contributions in the last year")
    save("activity.svg", 280, body, f"{total} contributions in the last year")

def draw_stats(days):
    total = sum(c for _, _, c in days)
    active = sum(1 for _, _, c in days if c)
    best = max(days, key=lambda d: d[2])
    longest = run = 0
    for _, _, c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    current = 0
    # an empty today does not break the streak yet
    for _, _, c in reversed(days if days[-1][2] else days[:-1]):
        if not c:
            break
        current += 1
    tiles = [("current streak", current, "days"), ("longest streak", longest, "days"),
             ("contributions", f"{total:,}", "last year"), ("active days", active, f"of {len(days)}"),
             ("best day", best[2], best[0].strftime("%b %d")),
             ("per active day", f"{total / active if active else 0:.1f}", "contributions")]
    body = ""
    for i, (label, value, note) in enumerate(tiles):
        x, y = 14 + i % 3 * 280, 14 + i // 3 * 100
        body += (f'<g class="c" style="animation-delay:{i * .12:.2f}s">' + R(x, y, 272, 90, "#11161d", 'rx="8" stroke="#21262d"')
                 + T(x + 14, y + 24, "$ " + label) + T(x + 14, y + 57, value, 'class="v g"' if i == 0 else 'class="v"')
                 + T(x + 14, y + 78, note) + "</g>")
    months = {}
    for date, _, c in days:
        months[(date.year, date.month)] = months.get((date.year, date.month), 0) + c
    top = max(months.values()) or 1
    body += R(14, 216, 832, 160, "#11161d", 'rx="8" stroke="#21262d"') + T(28, 240, "$ contributions per month")
    for i, ((year, month), value) in enumerate(sorted(months.items())):
        x, h = 36 + i * 804 / len(months), max(2, value / top * 84)
        body += R(x, 350 - h, 28, h, "#39d353" if value == top else "#26a641", f'class="bar" style="animation-delay:{.6 + i * .06:.2f}s"')
        body += T(x + 14, 344 - h, value or "", 'text-anchor="middle"') + T(x + 14, 367, dt.date(year, month, 1).strftime("%b"), 'text-anchor="middle"')
    save("stats.svg", 390, body, f"Current streak {current} days, longest {longest}, {total} contributions")

if __name__ == "__main__":
    data = fetch()
    draw_graph(data)
    draw_stats(data)
