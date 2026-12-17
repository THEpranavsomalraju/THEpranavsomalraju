"""Draws pranav-net-6.svg: PRANAV spelled in network nodes, with a slow wave of activation moving through it.

The wave lights the nodes in place, left to right. There are deliberately no dots travelling along the edges:
those read as bugs crawling over the name."""
GLYPHS = {
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
}
WORD = "PRANAV"
W, H, S = 760, 190, 15          # card size, grid spacing
COLS, ROWS = 5 * len(WORD) + 2 * (len(WORD) - 1), 7
WAVE, DUR = 2.2, 5.0            # seconds for the wave to cross, seconds per cycle
HELLO, HELLO_GAP = "hey, i'm", 24  # the greeting over the P, and how far its baseline sits above the top row
ox, oy = (W - (COLS - 1) * S) / 2, (H - (ROWS - 1) * S) / 2 + HELLO_GAP / 2  # name and greeting centred as one block

lit, letter_of = set(), {}
for li, ch in enumerate(WORD):
    for r, row in enumerate(GLYPHS[ch]):
        for c, bit in enumerate(row):
            if bit == "1":
                gc = li * 7 + c
                lit.add((gc, r))
                letter_of[(gc, r)] = li
pos = lambda c, r: (ox + c * S, oy + r * S)

# faint background grid covering the whole card
bg = []
c0, c1 = -int(ox // S), int((W - ox) // S)
r0, r1 = -int(oy // S), int((H - oy) // S)
for c in range(c0, c1 + 1):
    for r in range(r0, r1 + 1):
        x, y = pos(c, r)
        clear = x < ox + 80 and oy - HELLO_GAP - 16 < y < oy - 6  # keep the grid out from under the greeting
        if 10 < x < W - 10 and 10 < y < H - 10 and (c, r) not in lit and not clear:
            bg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.1"/>')

# edges: neighbors inside a letter, and a few links from each letter to the next (like layers)
edges = []
for (c, r) in lit:
    for dc, dr in ((1, 0), (0, 1), (1, 1), (1, -1)):
        n = (c + dc, r + dr)
        if dc and dr and ((c + dc, r) in lit or (c, r + dr) in lit):
            continue                       # a straight edge already covers this step
        if n in lit and letter_of[n] == letter_of[(c, r)]:
            (x1, y1), (x2, y2) = pos(c, r), pos(*n)
            edges.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
links = []
DENSE = set(range(len(WORD) - 1))  # every pair of letters: link the outer node of every row, so the whole name looks even
for li in DENSE:
    pts_a = [p for p in lit if letter_of[p] == li]
    pts_b = [p for p in lit if letter_of[p] == li + 1]
    right = [max((p for p in pts_a if p[1] == r), key=lambda p: p[0]) for r in range(ROWS) if any(p[1] == r for p in pts_a)]
    left = [min((p for p in pts_b if p[1] == r), key=lambda p: p[0]) for r in range(ROWS) if any(p[1] == r for p in pts_b)]
    for a in right:
        for b in sorted(left, key=lambda q: abs(q[1] - a[1]))[:3]:
            (x1, y1), (x2, y2) = pos(*a), pos(*b)
            links.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
for li in range(len(WORD) - 1):
    if li in DENSE:
        continue
    right = [p for p in lit if letter_of[p] == li and p[0] == max(q[0] for q in lit if letter_of[q] == li)]
    left = [p for p in lit if letter_of[p] == li + 1 and p[0] == min(q[0] for q in lit if letter_of[q] == li + 1)]
    for a in right:
        for b in sorted(left, key=lambda q: abs(q[1] - a[1]))[:2]:
            (x1, y1), (x2, y2) = pos(*a), pos(*b)
            links.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')

last = len(WORD) - 1
# the outermost node of every row, so the start and end nodes get one link per row (7 each)
first_col = [min((p for p in lit if letter_of[p] == 0 and p[1] == r), key=lambda p: p[0]) for r in range(ROWS)]
last_col = [max((p for p in lit if letter_of[p] == last and p[1] == r), key=lambda p: p[0]) for r in range(ROWS)]
MID = oy + (ROWS - 1) * S / 2  # the name's middle row
IN = (ox - 50, MID)
OUT = (ox + (COLS - 1) * S + 50, MID)
for p in first_col:
    x, y = pos(*p)
    links.append(f'<line x1="{IN[0]:.1f}" y1="{IN[1]:.1f}" x2="{x:.1f}" y2="{y:.1f}"/>')
for p in last_col:
    x, y = pos(*p)
    links.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{OUT[0]:.1f}" y2="{OUT[1]:.1f}"/>')

def col(li, side):
    pts = [p for p in lit if letter_of[p] == li]
    edge = (min if side == "left" else max)(q[0] for q in pts)
    return [p for p in pts if p[0] == edge]

nodes = []
for (c, r) in sorted(lit):
    x, y = pos(c, r)
    t = (x - ox) / ((COLS - 1) * S) * WAVE
    nodes.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.6">'
                 f'<animate attributeName="fill" values="#0D1117;#79C0FF;#0D1117;#0D1117" keyTimes="0;0.08;0.3;1" '
                 f'dur="{DUR}s" begin="{t:.2f}s" repeatCount="indefinite"/></circle>')

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.bg circle {{ fill: #21262D; }}
.links line {{ stroke: #388BFD; stroke-width: 0.7; opacity: 0.4; }}
.edges line {{ stroke: #388BFD; stroke-width: 1.4; opacity: 0.8; }}
.io {{ fill: #0D1117; stroke: #79C0FF; stroke-width: 2.2; }}
.core {{ fill: #79C0FF; }}
.nodes circle {{ fill: #0D1117; stroke: #58A6FF; stroke-width: 1.4; }}
.hello {{ font: 600 16px 'Segoe UI', Ubuntu, "Helvetica Neue", Sans-Serif; fill: #8B949E; letter-spacing: 0.3px; }}
</style>
<rect x="0.5" y="0.5" rx="10" width="{W - 1}" height="{H - 1}" fill="#0D1117" stroke="#30363D"/>
<g class="bg">{"".join(bg)}</g>
<g class="links">{"".join(links)}</g>
<g class="edges">{"".join(edges)}</g>
<g class="nodes">{"".join(nodes)}</g>
<text class="hello" x="{ox - 3.6:.1f}" y="{oy - HELLO_GAP:.1f}">{HELLO}</text>
<circle class="io" cx="{IN[0]:.1f}" cy="{IN[1]:.1f}" r="8"/>
<circle class="io" cx="{OUT[0]:.1f}" cy="{OUT[1]:.1f}" r="8"/>
</svg>
'''
open("pranav-net-6.svg", "w").write(svg)
print(len(lit), "letter nodes")
