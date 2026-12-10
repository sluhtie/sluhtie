#!/usr/bin/env python3
"""Generates every SVG in ../assets in a dark and a light variant.

Edit the content below and run:  python3 scripts/build_assets.py
The README picks the right variant with <picture> + prefers-color-scheme,
which GitHub maps to the viewer's GitHub theme.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(exist_ok=True)

SANS = "Inter, 'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"

THEMES = {
    "dark": dict(
        bg1="#0b0a12", bg2="#100d1c", card="#0e0c16", border="#2a2440",
        text="#f4f2ff", muted="#a09bb8", faint="#5f5a78", grid="#ffffff",
        grid_op="0.045", glow_op="0.55", chip="#1a1628", chip_text="#d9d4f5",
    ),
    "light": dict(
        bg1="#ffffff", bg2="#f6f4ff", card="#ffffff", border="#e2ddf3",
        text="#16131f", muted="#5c5770", faint="#a39fb6", grid="#2b2540",
        grid_op="0.06", glow_op="0.28", chip="#f1eefc", chip_text="#3b3452",
    ),
}

VIOLET, PINK, BLUE = "#7c6cff", "#ec5fb5", "#4cc9f0"


def svg(w, h, body, title, style=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
        f'viewBox="0 0 {w} {h}" fill="none" role="img" aria-label="{escape(title)}">'
        f"<title>{escape(title)}</title><style>{style}"
        "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"
        f"</style>{body}</svg>\n"
    )


def write(name, fn):
    for mode, t in THEMES.items():
        (OUT / f"{name}-{mode}.svg").write_text(fn(t, mode), encoding="utf-8")


def grad(id_, *stops, x2="1", y2="0"):
    s = "".join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{s}</linearGradient>'


# ---------------------------------------------------------------- header ---
def header(t, mode):
    W, H = 1280, 420
    style = f"""
    .spin{{transform-box:view-box;transform-origin:1010px 210px;animation:spin linear infinite}}
    .s1{{animation-duration:26s}} .s2{{animation-duration:40s;animation-direction:reverse}} .s3{{animation-duration:60s}}
    @keyframes spin{{to{{transform:rotate(360deg)}}}}
    .drift{{animation:drift 14s ease-in-out infinite alternate}}
    .drift2{{animation:drift 18s ease-in-out infinite alternate-reverse}}
    @keyframes drift{{from{{transform:translate(0,0)}}to{{transform:translate(40px,-25px)}}}}
    .pulse{{transform-box:fill-box;transform-origin:center;animation:pulse 2.4s ease-out infinite}}
    @keyframes pulse{{0%{{transform:scale(1);opacity:.7}}100%{{transform:scale(3);opacity:0}}}}
    .in{{opacity:0;animation:in .9s cubic-bezier(.2,.7,.2,1) forwards}}
    @keyframes in{{from{{opacity:0;transform:translateY(14px)}}to{{opacity:1;transform:none}}}}
    .d1{{animation-delay:.1s}}.d2{{animation-delay:.3s}}.d3{{animation-delay:.5s}}.d4{{animation-delay:.7s}}
    .shine{{animation:shine 6s linear infinite}}
    @keyframes shine{{from{{transform:translateX(-1280px)}}to{{transform:translateX(1280px)}}}}
    """
    planets = [
        (150, 62, "s1", VIOLET, 7),
        (110, 44, "s2", PINK, 5),
        (190, 78, "s3", BLUE, 4),
    ]
    orbit = []
    for rx, ry, cls, col, r in planets:
        orbit.append(
            f'<ellipse cx="1010" cy="210" rx="{rx}" ry="{rx}" stroke="{t["muted"]}" '
            f'stroke-opacity="0.4" stroke-dasharray="2 7"/>'
        )
        orbit.append(
            f'<g><animateTransform attributeName="transform" type="rotate" from="{0 if cls != "s2" else 360} 1010 210" to="{360 if cls != "s2" else 0} 1010 210" dur="{ {"s1": 26, "s2": 40, "s3": 60}[cls] }s" repeatCount="indefinite"/><circle cx="{1010 + rx}" cy="210" r="{r}" fill="{col}"/>'
            f'<circle cx="{1010 + rx}" cy="210" r="{r * 2.6}" fill="{col}" opacity="0.18"/></g>'
        )
    body = f"""
<defs>
  {grad("bg", (0, t["bg1"]), (1, t["bg2"]), x2="1", y2="1")}
  {grad("name", (0, VIOLET), (0.55, PINK), (1, "#ff9f6b"))}
  {grad("core", (0, VIOLET), (1, PINK), x2="1", y2="1")}
  {grad("sh", (0, "#fff0"), (0.5, "#ffffff22" if mode == "dark" else "#ffffff99"), (1, "#fff0"))}
  <radialGradient id="g1"><stop offset="0" stop-color="{VIOLET}"/><stop offset="1" stop-color="{VIOLET}" stop-opacity="0"/></radialGradient>
  <radialGradient id="g2"><stop offset="0" stop-color="{PINK}"/><stop offset="1" stop-color="{PINK}" stop-opacity="0"/></radialGradient>
  <pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" stroke="{t["grid"]}" stroke-opacity="{t["grid_op"]}"/>
  </pattern>
  <linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="gm"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="28"/></clipPath>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg)"/>
  <rect width="{W}" height="{H}" fill="url(#grid)" mask="url(#gm)"/>
  <g opacity="{t["glow_op"]}">
    <circle class="drift" cx="980" cy="160" r="300" fill="url(#g1)"/>
    <circle class="drift2" cx="200" cy="420" r="260" fill="url(#g2)" opacity="0.7"/>
  </g>
  {''.join(orbit)}
  <circle cx="1010" cy="210" r="38" fill="url(#core)"/>
  <circle cx="1010" cy="210" r="38" fill="none" stroke="#fff" stroke-opacity="0.25"/>
  <path d="M993 210a17 17 0 1 0 34 0a17 17 0 1 0-34 0" stroke="#fff" stroke-opacity="0.35" stroke-width="2"/>
  <g transform="skewX(-20)"><rect class="shine" x="0" y="0" width="420" height="{H}" fill="url(#sh)" opacity="0.6"/></g>
</g>
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="28" stroke="{t["border"]}"/>

<g font-family="{MONO}" class="in d1">
  <text x="80" y="110" font-size="20" fill="{t["muted"]}">~/sluhtie <tspan fill="{VIOLET}">❯</tspan> hamburg, de</text>
</g>
<text class="in d2" x="76" y="198" font-family="{SANS}" font-size="88" font-weight="800" letter-spacing="-3" fill="url(#name)">Connor Welge</text>
<text class="in d3" x="80" y="250" font-family="{SANS}" font-size="30" font-weight="600" fill="{t["text"]}">Creative Developer &amp; Designer</text>
<text class="in d3" x="80" y="290" font-family="{SANS}" font-size="20" fill="{t["muted"]}">Websites, Discord bots, Minecraft plugins &amp; native apps.</text>
<g class="in d4">
  <rect x="80" y="322" width="248" height="42" rx="21" fill="{t["chip"]}" stroke="{t["border"]}"/>
  <circle class="pulse" cx="104" cy="343" r="6" fill="#3ddc84"/>
  <circle cx="104" cy="343" r="6" fill="#3ddc84"/>
  <text x="122" y="349" font-family="{SANS}" font-size="17" font-weight="600" fill="{t["chip_text"]}">available for projects</text>
</g>
"""
    return svg(W, H, body, "Connor Welge — Creative Developer & Designer", style)


# -------------------------------------------------------- section titles ---
def section(num, title):
    def fn(t, mode):
        W, H = 900, 72
        style = """
        .run{animation:run 3.5s ease-in-out infinite}
        @keyframes run{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(560px);opacity:0}}
        """
        tw = len(title) * 17 + 120
        body = f"""
<defs>{grad("ln", (0, VIOLET), (0.5, PINK), (1, PINK + "00"))}</defs>
<text x="0" y="46" font-family="{MONO}" font-size="18" font-weight="700" fill="{VIOLET}">{num}</text>
<text x="44" y="47" font-family="{SANS}" font-size="30" font-weight="800" letter-spacing="-0.5" fill="{t["text"]}">{escape(title)}</text>
<rect x="{tw}" y="39" width="{W - tw}" height="2" rx="1" fill="url(#ln)" opacity="0.7"/>
<circle class="run" cx="{tw}" cy="40" r="3.5" fill="{PINK}"/>
"""
        return svg(W, H, body, title, style)

    return fn


# --------------------------------------------------------------- terminal ---
def terminal(t, mode):
    W = 900
    rows = [
        ("cmd", "whoami"),
        ("out", "Connor Welge · half developer, half designer · Hamburg, DE"),
        ("cmd", "cat now.txt"),
        ("arrow", "building ORBT & Beeograph together with Beeomatic"),
        ("arrow", "running shulker.studio, my Minecraft plugin studio"),
        ("arrow", "working on Reborn, a native Steam client in Rust"),
        ("arrow", "designing & shipping websites for clients at cwcodes.de"),
        ("cmd", "cat off-screen.txt"),
        ("out", "dark r&b & phonk · minecraft & valorant · english & german"),
    ]
    H = 92 + len(rows) * 34 + 50
    style = ".ln{opacity:0;animation:ln .35s ease-out forwards}@keyframes ln{to{opacity:1}}" \
            ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"
    out, y, delay = [], 104, 0.3
    for kind, txt in rows:
        if kind == "cmd":
            if y > 104:
                y += 10
            body_ = f'<tspan fill="{VIOLET}">❯</tspan> <tspan fill="{t["text"]}" font-weight="700">{escape(txt)}</tspan>'
        elif kind == "arrow":
            body_ = f'<tspan fill="{PINK}">→</tspan> <tspan fill="{t["muted"]}">{escape(txt)}</tspan>'
        else:
            body_ = f'<tspan fill="{t["muted"]}">{escape(txt)}</tspan>'
        out.append(f'<text class="ln" style="animation-delay:{delay:.2f}s" x="40" y="{y}">{body_}</text>')
        y += 34
        delay += 0.45 if kind == "cmd" else 0.2
    y += 10
    out.append(
        f'<text class="ln" style="animation-delay:{delay:.2f}s" x="40" y="{y}"><tspan fill="{VIOLET}">❯</tspan></text>'
        f'<rect class="cur" x="62" y="{y - 17}" width="11" height="21" fill="{PINK}"/>'
    )
    H = y + 40
    body = f"""
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="20" fill="{t["card"]}" stroke="{t["border"]}"/>
<path d="M0.5 56.5h{W - 1}" stroke="{t["border"]}"/>
<circle cx="32" cy="28" r="6.5" fill="#ff5f57"/><circle cx="54" cy="28" r="6.5" fill="#febc2e"/><circle cx="76" cy="28" r="6.5" fill="#28c840"/>
<text x="{W / 2}" y="33" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{t["faint"]}">connor@cwcodes — zsh</text>
<g font-family="{MONO}" font-size="17">{''.join(out)}</g>
"""
    return svg(W, H, body, "About Connor", style)


# ------------------------------------------------------------------ stack ---
STACK = [
    ("Build", VIOLET, ["Next.js", "React", "TypeScript", "Tailwind CSS", "Node.js", "Bun"]),
    ("Ship", BLUE, ["Docker", "Vercel", "Cloudflare", "Hetzner", "Git"]),
    ("Design", PINK, ["Figma", "GSAP", "UI / UX", "Motion"]),
    ("Also", "#ff9f6b", ["Rust", "Java", "Python", "Claude Code"]),
]


def stack(t, mode):
    """Compact, label-free tool list: chips flow into as few rows as fit."""
    W, H_CHIP, GAP, ROW = 900, 34, 7, 44
    chips = [(it, col) for _, col, items in STACK for it in items]
    rows, row, x = [], [], 0
    for it, col in chips:
        w = len(it) * 7.5 + 34 + sum(c.isupper() for c in it) * 1.6
        if row and x + w > W:
            rows.append((row, x - GAP)); row, x = [], 0
        row.append((it, col, w)); x += w + GAP
    rows.append((row, x - GAP))
    out = []
    for r, (items, total) in enumerate(rows):
        x, y = (W - total) / 2, r * ROW + 1
        for it, col, w in items:
            out.append(
                f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="{H_CHIP}" rx="17" fill="{t["chip"]}" stroke="{t["border"]}"/>'
                f'<circle cx="{x + 17:.0f}" cy="{y + 17}" r="4" fill="{col}"/>'
                f'<text x="{x + 28:.0f}" y="{y + 22}" font-family="{SANS}" font-size="14.5" font-weight="600" '
                f'fill="{t["chip_text"]}">{escape(it)}</text>'
            )
            x += w + GAP
    H = len(rows) * ROW - (ROW - H_CHIP) + 2
    return svg(W, H, "".join(out), "Tools: " + ", ".join(i for i, _ in chips))


# ---------------------------------------------------------------- buttons ---
def ico_globe(c):
    return f'<circle cx="0" cy="0" r="9" stroke="{c}" stroke-width="2"/><ellipse cx="0" cy="0" rx="4" ry="9" stroke="{c}" stroke-width="2"/><path d="M-9 0h18" stroke="{c}" stroke-width="2"/>'


def ico_in(c):
    return f'<rect x="-9" y="-9" width="18" height="18" rx="4" fill="{c}"/><path d="M-5 -1v6M-5 -4.5v.1M-1 5v-6M-1 1.5c0-2 1-2.8 2.4-2.8S4.5-.5 4.5 1.5V5" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'


def ico_x(c):
    return f'<path d="M-7.5-8h4.5l11 16h-4.5zM7-8L-6.5 8" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'


def ico_insta(c):
    return f'<rect x="-9" y="-9" width="18" height="18" rx="5.5" stroke="{c}" stroke-width="2"/><circle r="4" stroke="{c}" stroke-width="2"/><circle cx="4.8" cy="-4.8" r="1.2" fill="{c}"/>'


def ico_mail(c):
    return f'<rect x="-10" y="-7.5" width="20" height="15" rx="3" stroke="{c}" stroke-width="2"/><path d="M-9-5.5l9 6.5 9-6.5" stroke="{c}" stroke-width="2" stroke-linejoin="round"/>'


BUTTONS = [
    ("portfolio", "cwcodes.de", ico_globe, VIOLET),
    ("linkedin", "LinkedIn", ico_in, "#0a66c2"),
    ("x", "@_sluhtie", ico_x, None),
    ("instagram", "@connorhmb_", ico_insta, "#e1306c"),
    ("mail", "Mail", ico_mail, PINK),
]


def button(label, ico, col):
    def fn(t, mode):
        c = col or t["text"]
        W = int(len(label) * 9.4 + 70)
        H = 48
        body = f"""
<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="24" fill="{t["chip"]}" stroke="{t["border"]}"/>
<g transform="translate(30 24)">{ico(c)}</g>
<text x="52" y="30" font-family="{SANS}" font-size="16" font-weight="700" fill="{t["text"]}">{escape(label)}</text>
"""
        return svg(W, H, body, label)

    return fn


# ----------------------------------------------------------------- footer ---
def footer(t, mode):
    W, H = 1280, 140
    style = """
    .wave{animation:wave 10s linear infinite}@keyframes wave{to{transform:translateX(-640px)}}
    .wave2{animation:wave 16s linear infinite reverse}
    """
    def wpath(y, amp):
        d = f"M0 {y}"
        for i in range(0, 1920 + 640, 320):
            d += f" q80 {-amp} 160 0 t160 0"
        return d
    body = f"""
<defs>{grad("wv", (0, VIOLET), (0.5, PINK), (1, VIOLET))}
<linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".2" stop-color="#fff"/><stop offset=".8" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<mask id="m"><rect width="{W}" height="{H}" fill="url(#fd)"/></mask></defs>
<g mask="url(#m)">
  <path class="wave" d="{wpath(46, 22)}" stroke="url(#wv)" stroke-width="2.5" opacity="0.9"/>
  <path class="wave2" d="{wpath(56, 14)}" stroke="url(#wv)" stroke-width="1.5" opacity="0.4"/>
</g>
<text x="{W / 2}" y="118" text-anchor="middle" font-family="{MONO}" font-size="19" fill="{t["muted"]}">crafted with care in Hamburg · thanks for stopping by</text>
"""
    return svg(W, H, body, "Thanks for stopping by", style)


if __name__ == "__main__":
    write("header", header)
    write("terminal", terminal)
    write("stack", stack)
    write("footer", footer)
    for num, key, title in [("01", "about", "About me"), ("02", "stack", "Tech & tools"),
                            ("03", "connect", "Let's connect")]:
        write(f"title-{key}", section(num, title))
    for key, label, ico, col in BUTTONS:
        write(f"btn-{key}", button(label, ico, col))
    print("written:", len(list(OUT.glob("*.svg"))), "svg files")
