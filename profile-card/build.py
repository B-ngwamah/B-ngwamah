"""Builds the terminal-style card on Beni's GitHub profile.

Edit INFO or CONTACT below, then run:  python profile-card/build.py

terminal_dark.svg / terminal_light.svg : a neofetch-style card (ASCII portrait + info)
"""
from __future__ import annotations

from pathlib import Path
from xml.sax.saxutils import escape


HERE = Path(__file__).parent
WIDTH_CHARS = 58          # every info line is padded to this many characters

INFO = [
    ("Role", "Founder & CEO, Prem Deploy"),
    ("Focus", "AI agents and AI deployment"),
    ("Regions", "Europe, Africa, US"),
    ("Education", "MSc, University of Oxford"),
    ("Scholarship", "Black Academic Futures Scholar"),
    ("Led", "Oxford AI Labs"),
    ("Previously", "Y Combinator (Deep Interactions), Uber"),
    None,
    ("Languages.Code", "Python, SQL"),
    ("Languages.Spoken", "English, French, Lingala"),
    ("Toolkit", "Claude, OpenAI, Supabase, Cloudflare"),
    ("Building", "agent-engineering-lab"),
]
CONTACT = [
    ("Email", "beni@premdeploy.com"),
    ("LinkedIn", "beni-ngwamah"),
    ("GitHub", "B-ngwamah"),
]

THEMES = {
    "dark": dict(bg="#161b22", border="#30363d", text="#c9d1d9", key="#ffa657",
                 value="#a5d6ff", dots="#616e7f", art="#c9d1d9", accent="#3fb950"),
    "light": dict(bg="#f6f8fa", border="#d0d7de", text="#24292f", key="#953800",
                  value="#0a3069", dots="#c2cfde", art="#24292f", accent="#1a7f37"),
}


def line(key: str, value: str) -> tuple[str, str, str]:
    """Pad with dot leaders so key + dots + value always fill WIDTH_CHARS."""
    dots = WIDTH_CHARS - len(key) - len(value) - 4
    return key, " " + "." * max(dots, 2) + " ", value


def header(title: str) -> str:
    return title + " " + "\u2014" * (WIDTH_CHARS - len(title) - 1)


def terminal_svg(theme: str) -> str:
    t = THEMES[theme]
    art = (HERE / f"ascii_{theme}.txt").read_text().split("\n")
    lh, fs, ax, ix = 18, 14, 22, 440
    rows: list[str] = []
    y = 34

    def kv(key: str, value: str, vid: str | None = None):
        nonlocal y
        k, d, v = line(key, value)
        idattr = f' id="{vid}"' if vid else ""
        rows.append(
            f'<tspan x="{ix}" y="{y}" class="cc">. </tspan><tspan class="key">{escape(k)}</tspan>'
            f'<tspan class="cc">:{escape(d)}</tspan><tspan class="value"{idattr}>{escape(v)}</tspan>')
        y += lh

    def blank():
        nonlocal y
        rows.append(f'<tspan x="{ix}" y="{y}" class="cc">.</tspan>')
        y += lh

    def head(text: str):
        nonlocal y
        rows.append(f'<tspan x="{ix}" y="{y}">{escape(header(text))}</tspan>')
        y += lh

    head("beni@ngwamah")
    for item in INFO:
        blank() if item is None else kv(*item)
    blank()
    head("- Contact")
    for item in CONTACT:
        kv(*item)

    height = max(y, 34 + len(art) * lh) + 16
    art_rows = "\n".join(
        f'<tspan x="{ax}" y="{34 + i * lh}">{escape(r)}</tspan>' for i, r in enumerate(art))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="985" height="{height}" viewBox="0 0 985 {height}" font-family="Consolas, 'SFMono-Regular', Menlo, 'Courier New', monospace" font-size="15px">
<style>
.key {{fill: {t['key']};}}
.value {{fill: {t['value']};}}
.cc {{fill: {t['dots']};}}
text, tspan {{white-space: pre;}}
</style>
<rect x="0.5" y="0.5" width="984" height="{height - 1}" rx="14" fill="{t['bg']}" stroke="{t['border']}"/>
<text xml:space="preserve" font-size="{fs}px" fill="{t['art']}">
{art_rows}
</text>
<text xml:space="preserve" fill="{t['text']}">
{chr(10).join(rows)}
</text>
</svg>
"""


if __name__ == "__main__":
    for theme in THEMES:
        (HERE.parent / f"terminal_{theme}.svg").write_text(terminal_svg(theme))
    print("built terminal_dark.svg and terminal_light.svg")
