"""Draws hero.svg: the header card. A small greeting, the name large in the blue-to-purple of the contribution
cards, one tagline, on the same dark card with a faint dot grid."""

GREETING = "hey, i'm"
NAME = "Pranav Somalraju"
TAGLINE = ["CS + Neuroscience @ UNC", "ML research", "Backend"]
W, H, S = 760, 210, 15  # card size, dot grid spacing

dots = "".join(f'<circle cx="{x + 2.5}" cy="{y + 5}" r="1.1"/>'
               for x in range(S, W - 5, S) for y in range(S, H - 10, S))
tagline = '<tspan class="sep">  ·  </tspan>'.join(TAGLINE)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.dots circle {{ fill: #21262D; }}
.hello {{ font: 600 18px 'Segoe UI', Ubuntu, "Helvetica Neue", Sans-Serif; fill: #8B949E; letter-spacing: 0.3px; }}
.name {{ font: 800 60px 'Segoe UI', Ubuntu, "Helvetica Neue", Sans-Serif; letter-spacing: -0.5px; }}
.tag {{ font: 600 16px 'Segoe UI', Ubuntu, "Helvetica Neue", Sans-Serif; fill: #C3D1D9; }}
.sep {{ fill: #484F58; }}
</style>
<defs>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8957E5"/><stop offset="1" stop-color="#1F6FEB"/></linearGradient>
<linearGradient id="ink" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#79C0FF"/><stop offset="1" stop-color="#A371F7"/></linearGradient>
<radialGradient id="fade" cx="0.5" cy="0.5" r="0.6"><stop offset="0.35" stop-color="#0D1117" stop-opacity="1"/><stop offset="1" stop-color="#0D1117" stop-opacity="0"/></radialGradient>
</defs>
<rect x="0.75" y="0.75" rx="12" width="{W - 1.5}" height="{H - 1.5}" fill="#0D1117" stroke="url(#edge)" stroke-width="1.5"/>
<g class="dots">{dots}</g>
<ellipse cx="{W / 2}" cy="{H / 2 + 4}" rx="{W * 0.42}" ry="{H * 0.42}" fill="url(#fade)"/>
<text class="hello" x="{W / 2}" y="66" text-anchor="middle">{GREETING}</text>
<text class="name" x="{W / 2}" y="132" text-anchor="middle" fill="url(#ink)">{NAME}</text>
<text class="tag" x="{W / 2}" y="170" text-anchor="middle" xml:space="preserve">{tagline}</text>
</svg>
'''
with open("hero.svg", "w", encoding="utf-8", newline="\n") as f:
    f.write(svg)
print("wrote hero.svg")
