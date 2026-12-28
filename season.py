import datetime as dt, os, random

F={'A':"01110 10001 10001 11111 10001 10001 10001",'B':"11110 10001 11110 10001 10001 10001 11110",'C':"01110 10001 10000 10000 10000 10001 01110",'D':"11110 10001 10001 10001 10001 10001 11110",'E':"11111 10000 11110 10000 10000 10000 11111",'H':"10001 10001 11111 10001 10001 10001 10001",'I':"11111 00100 00100 00100 00100 00100 11111",'K':"10001 10010 11100 10010 10001 10001 10001",'L':"10000 10000 10000 10000 10000 10000 11111",'M':"10001 11011 10101 10101 10001 10001 10001",'N':"10001 11001 10101 10011 10001 10001 10001",'O':"01110 10001 10001 10001 10001 10001 01110",'P':"11110 10001 10001 11110 10000 10000 10000",'R':"11110 10001 10001 11110 10100 10010 10001",'S':"01111 10000 01110 00001 00001 10001 01110",'T':"11111 00100 00100 00100 00100 00100 00100",'U':"10001 10001 10001 10001 10001 10001 01110",'V':"10001 10001 10001 10001 10001 01010 00100",'X':"10001 01010 00100 00100 00100 01010 10001",'Y':"10001 01010 00100 00100 00100 00100 00100",' ':"00000 "*7}

# season: (months, sky top, sky bottom, ground, ground edge, leaves, particle colours, accent)
SEASONS = {
 "winter": ((12,1,2), "#0b1437", "#3b5b8c", "#e8f4ff", "#b9d6f2", "#dcefff", ["#ffffff","#cfe8ff"], "#8fd3ff"),
 "spring": ((3,4,5), "#5b6fb5", "#f7b6cc", "#6cc04a", "#4c9a32", "#ffb7d0", ["#ffc4da","#ff9cc0"], "#ff9cc0"),
 "summer": ((6,7,8), "#10254a", "#e8875a", "#3f9b4a", "#2c7a38", "#2fae5b", ["#fff27a","#d9ff6b"], "#ffd84a"),
 "autumn": ((9,10,11), "#2b1b3f", "#d9783f", "#a9742f", "#8a5a24", "#e2622b", ["#f08a24","#d9482b","#f2c14e"], "#ff9d3c"),
}

def season():
    nepal = dt.datetime.now(dt.timezone.utc) + dt.timedelta(hours=5, minutes=45)
    return os.environ.get("SEASON") or next(k for k, v in SEASONS.items() if nepal.month in v[0])

NAME = season()
_, TOP, LOW, GROUND, EDGE, LEAF, BITS, ACCENT = SEASONS[NAME]

def R(x, y, w, h, c, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" {extra}/>'

def pixels(s, x, y, p, c):
    out = ""
    for ch in s:
        for j, row in enumerate(F[ch].split()):
            for i, bit in enumerate(row):
                if bit == "1":
                    out += R(x + i*p, y + j*p, p, p, c)
        x += 6*p
    return out

CSS = """text{font-family:ui-monospace,Menlo,Consolas,monospace}
.fall{animation:fall 7s linear infinite}@keyframes fall{from{transform:translate(0,-20px)}to{transform:translate(30px,320px)}}
.fly{animation:fly 4s ease-in-out infinite}@keyframes fly{0%,100%{opacity:.1}50%{opacity:1;transform:translate(8px,-14px)}}
.tw{animation:tw 3s ease-in-out infinite}@keyframes tw{50%{opacity:.2}}
.spin{animation:spin 24s linear infinite}@keyframes spin{to{transform:rotate(360deg)}}
.tail{animation:tail 2s steps(2) infinite}@keyframes tail{50%{transform:translateY(-6px)}}
.blink{animation:blink 4s steps(1) infinite}@keyframes blink{92%{opacity:0}96%{opacity:1}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}"""

def save(file, w, h, body, label):
    with open(file, "w") as f:
        f.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}"><style>{CSS}</style>{body}</svg>')

def fox(x, y, s):
    o, d, w, k = "#f08a2c", "#b85f1c", "#fff6ea", "#1b1420"
    body = '<g class="tail">' + R(44, 28, 22, 14, o) + R(60, 20, 14, 16, w) + "</g>"
    body += R(8, 22, 38, 24, o) + R(14, 28, 16, 18, w) + R(10, 42, 8, 6, k) + R(34, 42, 8, 6, k)
    body += R(2, 0, 40, 24, o) + R(2, -10, 10, 10, o) + R(32, -10, 10, 10, o) + R(5, -6, 4, 6, d) + R(35, -6, 4, 6, d)
    body += R(2, 15, 40, 9, w) + '<g class="blink">' + R(11, 9, 5, 5, k) + R(28, 9, 5, 5, k) + "</g>" + R(18, 15, 8, 5, k)
    if NAME == "winter":
        body += R(6, 24, 34, 6, "#e5484d") + R(32, 28, 8, 14, "#e5484d")
    return f'<g transform="translate({x},{y}) scale({s})">{body}</g>'

def tree(x):
    if NAME == "winter":
        out = R(x+18, 236, 12, 24, "#5b3d28")
        for i, w in enumerate((24, 40, 56, 72)):
            out += R(x+24-w//2, 156+i*20, w, 20, "#1f5c4a") + R(x+24-w//2, 156+i*20, w, 5, "#e8f4ff")
        return out
    out = R(x+18, 200, 12, 60, "#6b4423")
    if NAME == "summer":
        for dx, dy, w in ((-16,196,34), (30,196,34), (-4,184,28), (24,184,28), (10,176,28)):
            out += R(x+dx, dy, w, 12, LEAF)
        return out + R(x+14, 198, 9, 9, "#8a5a24") + R(x+26, 200, 9, 9, "#8a5a24")
    return out + R(x-8, 172, 64, 36, LEAF) + R(x+6, 156, 40, 20, LEAF) + R(x-20, 184, 16, 18, LEAF) + R(x+52, 182, 16, 20, LEAF)

def hero():
    rnd = random.Random(5)
    b = f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{TOP}"/><stop offset="1" stop-color="{LOW}"/></linearGradient></defs>'
    b += '<rect width="900" height="320" rx="10" fill="url(#sky)"/>'
    for i in range(40):
        b += R(rnd.randint(10, 890), rnd.randint(8, 130), 3, 3, "#fff", f'class="tw" style="animation-delay:-{rnd.random()*3:.1f}s"')
    b += R(786, 30, 44, 44, "#ffe9a8" if NAME == "summer" else "#f2f4ff")
    for cx, peak in ((180, 150), (430, 185), (700, 140)):
        for i in range((260-peak)//10):
            b += R(cx-10-i*14, peak+i*10, 20+i*28, 10, "#ffffff" if i < 2 else TOP, "" if i < 2 else 'opacity=".55"')
    # magic circle
    b += '<g transform="translate(450,120)" opacity=".5"><g class="spin">'
    b += f'<circle r="104" fill="none" stroke="{ACCENT}" stroke-width="3" stroke-dasharray="14 8"/><circle r="88" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
    for a in (0, 45):
        b += f'<rect x="-62" y="-62" width="124" height="124" fill="none" stroke="{ACCENT}" stroke-width="2" transform="rotate({a})"/>'
    b += "</g></g>"
    b += pixels("ANUMESH", 270, 92, 9, "#1b1430") + pixels("ANUMESH", 265, 87, 9, "#ffffff")
    b += R(0, 260, 900, 60, GROUND) + R(0, 260, 900, 8, EDGE)
    b += tree(60) + tree(800) + fox(590, 214, 1) 
    for i in range(46):
        x, y, c = rnd.randint(0, 890), rnd.randint(0, 300), rnd.choice(BITS)
        delay = f'style="animation-delay:-{rnd.random()*7:.1f}s"'
        if NAME == "summer":
            b += R(x, 140 + y//2, 4, 4, c, f'class="fly" {delay}')
        else:
            size = rnd.choice([4, 5, 7])
            b += R(x, 0, size, size if NAME == "winter" else size-1, c, f'class="fall" {delay}')
    save("hero.svg", 900, 320, b, f"Anumesh: a pixel fox in a {NAME} fairytale scene")

def card(file, title, line1, line2, stack):
    b = f'<rect x="2" y="2" width="436" height="156" rx="10" fill="#111629" stroke="{ACCENT}" stroke-width="2"/>'
    b += fox(358, 24, .7)
    b += f'<text x="22" y="46" font-size="20" font-weight="bold" fill="#fff">{title}</text>'
    b += f'<text x="22" y="86" font-size="13" fill="#c5cbe0">{line1}</text><text x="22" y="108" font-size="13" fill="#c5cbe0">{line2}</text>'
    b += f'<text x="22" y="140" font-size="13" fill="{ACCENT}">{stack}</text>'
    for i, x in enumerate((300, 326, 410)):
        b += R(x, 112 + (i % 2)*20, 5, 5, BITS[0], f'class="tw" style="animation-delay:-{i}s"')
    save(file, 440, 160, b, f"{title}: {line1} {line2}")

hero()
card("imposter.svg", "Imposter Game", "Real-time multiplayer deduction.", "Find who got the different word.", "Python · WebSockets")
card("signal.svg", "Signal Reader", "Steer browser racing games", "with hand gestures.", "Python · OpenCV · MediaPipe")
card("call.svg", "CallAnuu", "A portal that sends messages", "straight to me.", "Python · HTML · ntfy.sh")
card("secret.svg", "Secret Spellbook", "Private: a few JavaScript web games,", "one with a mystery main character.", "Sealed")
