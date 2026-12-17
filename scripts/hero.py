"""Draws hero-dark.svg and hero-light.svg: the header, like a Notion page title. Plain type on a transparent
background, no card: the title, then one quiet line. Two files so it reads in GitHub's dark and light themes."""

TITLE = "hey, i'm pranav"
LINE = ["cs + neuroscience @ unc", "ml research", "backend"]
W, H = 760, 112
THEMES = {
    "dark": {"title": "#F0F6FC", "line": "#8B949E", "sep": "#484F58"},
    "light": {"title": "#1F2328", "line": "#656D76", "sep": "#D0D7DE"},
}

for theme, c in THEMES.items():
    line = f'<tspan fill="{c["sep"]}">  /  </tspan>'.join(LINE)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.title {{ font: 700 44px ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, Sans-Serif; letter-spacing: -0.8px; fill: {c["title"]}; }}
.line {{ font: 400 16px ui-sans-serif, -apple-system, 'Segoe UI', Helvetica, Arial, Sans-Serif; fill: {c["line"]}; }}
</style>
<text class="title" x="{W / 2}" y="56" text-anchor="middle">{TITLE}</text>
<text class="line" x="{W / 2}" y="92" text-anchor="middle" xml:space="preserve">{line}</text>
</svg>
'''
    with open(f"hero-{theme}.svg", "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(f"wrote hero-{theme}.svg")
