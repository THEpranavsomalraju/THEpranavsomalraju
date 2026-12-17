"""Builds contrib-<org>.svg: one sticker per organization that merged a pull request of mine, showing the
org's avatar, name, handle and live follower count. Each PR is checked as merged before its sticker is drawn."""
from __future__ import annotations

import base64
import json
import os
import urllib.request

TOKEN = os.environ["GITHUB_TOKEN"]

# (org login, name shown, a merged pull request of mine as owner/repo#number). For AWS the PR is in
# aws-powertools, AWS's own Powertools org; the card shows the main @aws org (human's call, 2026-12-17).
ORGS = [
    ("aws", "Amazon Web Services", "aws-powertools/powertools-lambda-python#8947"),
    ("google", "Google", "google/go-cloud#3854"),
    ("DataDog", "Datadog", "DataDog/datadog-agent#61776"),
]

W, H = 248, 114
MERGE = ("M5.45 5.154A4.25 4.25 0 0 0 9.25 7.5h1.378a2.251 2.251 0 1 1 0 1.5H9.25A5.734 5.734 0 0 1 5 7.123v3.505a2.25 2.25 "
         "0 1 1-1.5 0V5.372a2.25 2.25 0 1 1 1.95-.218ZM4.25 13.5a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm8.5-4.5a.75.75 0 1 0 "
         "0-1.5.75.75 0 0 0 0 1.5ZM5 3.25a.75.75 0 1 0 0 .005V3.25Z")
PEOPLE = ("M2 5.5a3.5 3.5 0 1 1 5.898 2.549 5.508 5.508 0 0 1 3.034 4.084.75.75 0 1 1-1.482.235 4 4 0 0 0-7.9 0 .75.75 0 0 "
          "1-1.482-.236A5.507 5.507 0 0 1 3.102 8.05 3.49 3.49 0 0 1 2 5.5ZM11 4a3.001 3.001 0 0 1 2.22 5.018 5.01 5.01 0 0 1 "
          "2.56 3.012.749.749 0 0 1-.885.954.752.752 0 0 1-.549-.514 3.507 3.507 0 0 0-2.522-2.372.75.75 0 0 1-.574-.73v-.352a.75.75 "
          "0 0 1 .416-.672A1.5 1.5 0 0 0 11 5.5.75.75 0 0 1 11 4Zm-5.5-.5a2 2 0 1 0-.001 3.999A2 2 0 0 0 5.5 3.5Z")


def get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"Authorization": f"bearer {TOKEN}", "User-Agent": "profile-stats"})
    with urllib.request.urlopen(req) as r:
        return r.read()


def short(n: int) -> str:
    return f"{n / 1000:.1f}k".replace(".0k", "k") if n >= 1000 else str(n)


def sticker(login: str, shown: str, pr: str) -> str:
    repo, number = pr.split("#")
    assert json.loads(get(f"https://api.github.com/repos/{repo}/pulls/{number}"))["merged_at"], f"{pr} is not merged"
    org = json.loads(get(f"https://api.github.com/orgs/{login}"))
    img = get(org["avatar_url"] + ("&" if "?" in org["avatar_url"] else "?") + "s=96")
    mime = "image/png" if img[:4] == b"\x89PNG" else "image/jpeg"
    avatar = f"data:{mime};base64,{base64.b64encode(img).decode()}"
    followers = short(org["followers"])
    size = min(20.0, round(156 / (0.54 * len(shown)), 1))  # long names shrink to fit beside the avatar
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<style>
.name {{ font: 700 {size}px 'Segoe UI', Ubuntu, Sans-Serif; fill: #F0F6FC; }}
.handle {{ font: 400 13px 'Segoe UI', Ubuntu, Sans-Serif; fill: #8B949E; }}
.meta {{ font: 600 13px 'Segoe UI', Ubuntu, Sans-Serif; fill: #C3D1D9; }}
.pill {{ font: 600 12px 'Segoe UI', Ubuntu, Sans-Serif; fill: #F0F6FC; }}
</style>
<defs>
<clipPath id="av"><rect x="18" y="18" width="44" height="44" rx="10"/></clipPath>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8957E5"/><stop offset="1" stop-color="#1F6FEB"/></linearGradient>
</defs>
<rect x="0.75" y="0.75" rx="12" width="{W - 1.5}" height="{H - 1.5}" fill="#0D1117" stroke="url(#edge)" stroke-width="1.5"/>
<rect x="17.5" y="17.5" width="45" height="45" rx="10.5" fill="#F0F6FC"/>
<image x="18" y="18" width="44" height="44" clip-path="url(#av)" href="{avatar}" xlink:href="{avatar}"/>
<text class="name" x="76" y="38">{shown}</text>
<text class="handle" x="76" y="57">@{login}</text>
<g transform="translate(18,78)">
<rect x="0" y="0" width="94" height="22" rx="11" fill="#8957E5"/>
<svg x="10" y="4" width="14" height="14" viewBox="0 0 16 16"><path fill="#F0F6FC" fill-rule="evenodd" d="{MERGE}"/></svg>
<text class="pill" x="29" y="15.5">Merged PR</text>
</g>
<g transform="translate({W - 18},89)">
<text class="meta" x="0" y="4.5" text-anchor="end">{followers}</text>
<svg x="{-len(followers) * 7.6 - 21:.0f}" y="-7.5" width="16" height="16" viewBox="0 0 16 16"><path fill="#8B949E" d="{PEOPLE}"/></svg>
</g>
</svg>
'''


for login, shown, pr in ORGS:
    path = f"contrib-{login.lower()}.svg"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(sticker(login, shown, pr))
    print("wrote", path)
