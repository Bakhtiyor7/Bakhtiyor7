#!/usr/bin/env python3
"""Build the GitHub profile README and its SVG tiles.

Edit the content below, then run from the repo root:

    python3 scripts/build.py

Every tile is written twice (assets/<name>-dark.svg and -light.svg) and the
README swaps them with <picture> + prefers-color-scheme. The SVGs follow
GitHub's image rules: no JS, no external fonts, no links inside.
Logos: Simple Icons (CC0 1.0), stored in scripts/icons.json.
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
ICONS = json.loads((Path(__file__).resolve().parent / "icons.json").read_text())["icons"]

SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans', Helvetica, Arial, sans-serif"

# ------------------------------------------------------------------ content

NAME, ALIAS = "Bakhtiyor Akhatov", "Call me Leo"
ROLE = "Software engineer in Seoul with about 4 years of experience."
WORK = "I build backend services and AI features, mostly with TypeScript."
AVAILABILITY = "Open to international teams · Remote or relocation"
EMAIL = "bakhtiyor.akhatov@outlook.com"
SITE = "https://bakhtiyor.dev"
LINKEDIN = "https://www.linkedin.com/in/bakhtiyor-akhatov"

# (area, [(label, Simple Icons slug or None)])
SKILLS = [
    ("AI", [("Claude API", "claude"), ("OpenAI API", None), ("RAG", None)]),
    ("AI tools", [("Claude Code", "claude"), ("Codex", None), ("MCP", "modelcontextprotocol")]),
    ("Backend", [("TypeScript", "typescript"), ("Node.js", "nodedotjs"), ("NestJS", "nestjs"),
                 ("Express", "express"), ("WebSockets", None)]),
    ("Frontend", [("Next.js", "nextdotjs"), ("React", "react"), ("Tailwind CSS", "tailwindcss")]),
    ("Data", [("MySQL", "mysql"), ("PostgreSQL", "postgresql"), ("Prisma", "prisma"), ("Supabase", "supabase")]),
    ("DevOps", [("Docker", "docker"), ("AWS", None), ("Nginx", "nginx"), ("GitHub Actions", "githubactions")]),
]

CURRENT = dict(
    company="Triup", title="Full Stack Engineer", period="2025 – present",
    summary=["I build CMS and CRM software for clinics in Korea.",
             "I lead frontend work on a CRM for managing patients."],
    built=["A shared inbox for WhatsApp, Instagram, Messenger and LINE",
           "A RAG pipeline that drafts replies using each clinic's own data",
           "AI translation of website content into four languages",
           "Automated pull request reviews using the Claude and OpenAI APIs",
           "Blue-green deployments with automatic rollback"],
)
PREVIOUS = [
    dict(company="Seoul Labs", title="Backend Engineer", period="2024 – 2025",
         summary="Backend for a blockchain explorer and node monitoring tools"),
    dict(company="NportVerse", title="Backend Developer", period="2023 – 2024",
         summary="Game backend APIs"),
]

PROJECTS = [
    dict(slug="claude-setup", name="claude-setup", url="https://github.com/Bakhtiyor7/claude-setup",
         desc="My Claude Code setup includes agents, hooks, skills, commands and a project template.",
         tags=["Claude Code", "Shell"], glow="#ffb38a"),
    dict(slug="loadline", name="loadline", url="https://github.com/Bakhtiyor7/loadline",
         desc="Simulates traffic spikes on a cloud architecture to find bottlenecks and compare the cost of fixes.",
         tags=["React", "TypeScript", "Supabase"], glow="#7cc4ff"),
    dict(slug="redline-dispatch", name="redline-dispatch", url="https://github.com/Bakhtiyor7/redline-dispatch",
         desc="A live dispatch board for a fictional emergency medical service, built at Supabase Builder Day Seoul.",
         tags=["React", "TypeScript", "Supabase"], glow="#ff7a85"),
    dict(slug="devgarden", name="DevGarden", url="https://devgarden.dev/",
         desc="A blog platform where developers publish what they're learning.",
         tags=["Next.js", "NestJS", "GraphQL", "PostgreSQL"], glow="#6cc04a"),
    dict(slug="matchum", name="Matchum", url="https://matchum.site/",
         desc="An AI writing tool that translates and edits work messages between English and Korean.",
         tags=["LLM", "Translation"], glow="#a78bfa"),
    dict(slug="whoisworking", name="whoisworking", url="https://github.com/Bakhtiyor7/whoisworking",
         desc="Shows in the MacBook notch which coding-agent sessions are working, waiting for you, or done.",
         tags=["macOS", "Agent tooling"], glow="#5ee0c2"),
]

# ------------------------------------------------------------------ theme

THEMES = {
    "dark": dict(card="#0e1117", edge="#ffffff", edge_top_op=0.16, edge_op=0.07,
                 text="#f2f4f8", body="#bdc0c6", sec="#8d9199", sky="#7cc4ff", violet="#a78bfa",
                 green="#5ee0a0", warm="#ffb38a", glow_op=0.34),
    "light": dict(card="#ffffff", edge="#0f1420", edge_top_op=0.10, edge_op=0.10,
                  text="#0f1420", body="#3b4252", sec="#636b7d", sky="#0a6fc2", violet="#6d4fd8",
                  green="#1a8a55", warm="#a84615", glow_op=0.18),
}

# Logos that need a different fill to stay visible on a theme's card.
ICON_FILL = {
    "dark": {"nextdotjs": "text", "express": "text", "modelcontextprotocol": "text", "prisma": "text",
             "mysql": "sky", "postgresql": "sky"},
    "light": {"react": "#087887", "tailwindcss": "#087887", "supabase": "#087887"},
}

# ------------------------------------------------------------------ helpers


def esc(s):
    return escape(s, quote=True)


def wrap(text, max_chars):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if len(trial) > max_chars and cur:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    return lines + ([cur] if cur else [])


def text(x, y, s, size, fill, weight=400, anchor=None):
    a = f' text-anchor="{anchor}"' if anchor else ""
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{a}>{esc(s)}</text>')


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(label)}">\n<title>{esc(label)}</title>\n{body}\n</svg>\n')


def frame(w, h, c, glows=(), uid="t"):
    """Rounded glass card with optional soft color glows, clipped to the card."""
    defs = [
        f'<linearGradient id="{uid}e" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{c["edge"]}" stop-opacity="{c["edge_top_op"]}"/>'
        f'<stop offset="1" stop-color="{c["edge"]}" stop-opacity="{c["edge_op"]}"/></linearGradient>',
        f'<clipPath id="{uid}c"><rect width="{w}" height="{h}" rx="22"/></clipPath>',
    ]
    shapes = []
    for i, (gx, gy, r, color) in enumerate(glows):
        defs.append(f'<radialGradient id="{uid}g{i}"><stop offset="0" stop-color="{color}" stop-opacity="{c["glow_op"]}"/>'
                    f'<stop offset="1" stop-color="{color}" stop-opacity="0"/></radialGradient>')
        shapes.append(f'<circle cx="{gx}" cy="{gy}" r="{r}" fill="url(#{uid}g{i})"/>')
    return (f'<defs>{"".join(defs)}</defs>'
            f'<g clip-path="url(#{uid}c)"><rect width="{w}" height="{h}" fill="{c["card"]}"/>{"".join(shapes)}</g>'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="21.5" fill="none" stroke="url(#{uid}e)"/>')


def rule(x1, x2, y, c):
    return f'<path d="M{x1} {y}H{x2}" stroke="{c["text"]}" stroke-opacity=".12"/>'


# ------------------------------------------------------------------ tiles


def intro(theme):
    c = THEMES[theme]
    w, h = 840, 236
    body = [
        frame(w, h, c, [(824, 0, 282, c["violet"]), (696, 278, 228, c["sky"])], "in"),
        # the alias follows the name as a tspan, so it never collides whatever the font
        f'<text x="34" y="72" font-family="{SANS}"><tspan font-size="46" font-weight="700" fill="{c["text"]}">{esc(NAME)}</tspan>'
        f'<tspan dx="18" font-size="21" font-weight="550" fill="{c["sky"]}">{esc(ALIAS)}</tspan></text>',
        text(36, 118, ROLE, 21, c["text"], 500),
        text(36, 150, WORK, 21, c["body"]),
        f'<circle cx="42" cy="195" r="5" fill="{c["green"]}"/>',
        text(60, 201, AVAILABILITY, 18, c["text"], 500),
    ]
    return svg(w, h, "\n".join(body), f"{NAME} ({ALIAS[8:]}). {ROLE} {WORK} {AVAILABILITY}.")


def skills(theme):
    c = THEMES[theme]
    w = 840
    h = 102 + 48 * len(SKILLS) - 22
    body = [frame(w, h, c, uid="sk"), text(36, 51, "Skills", 28, c["text"], 650)]
    columns = [150 + 132 * j for j in range(5)]  # even columns keep names aligned across rows
    for i, (area, items) in enumerate(SKILLS):
        y = 102 + 48 * i
        body.append(rule(36, 804, y - 30, c))
        body.append(text(36, y, area, 17, c["sky"], 600))
        for j, (label, slug) in enumerate(items):
            x = columns[j]
            if slug:
                fill = ICON_FILL[theme].get(slug, ICONS[slug]["hex"])
                fill = c.get(fill, fill)
                body.append(f'<svg x="{x}" y="{y-16}" width="20" height="20" viewBox="0 0 24 24">'
                            f'<path d="{ICONS[slug]["path"]}" fill="{fill}"/></svg>')
            else:  # no official logo available: a quiet dot keeps the name aligned
                body.append(f'<circle cx="{x+10}" cy="{y-6}" r="3.5" fill="{c["sec"]}"/>')
            body.append(text(x + 28, y, label, 16, c["text"], 500))
    label = "Skills. " + " ".join(f"{a}: {', '.join(l for l, _ in it)}." for a, it in SKILLS)
    return svg(w, h, "\n".join(body), label)


def experience(theme):
    c = THEMES[theme]
    w = 840
    body = [text(36, 51, "Experience", 28, c["text"], 650), rule(36, 804, 72, c)]

    def job_head(y, job, current=False):
        out = [f'<text x="36" y="{y}" font-family="{SANS}">'
               f'<tspan font-size="20" font-weight="650" fill="{c["text"]}">{esc(job["company"])}</tspan>'
               f'<tspan dx="12" font-size="17" fill="{c["body"]}">{esc(job["title"])}</tspan></text>',
               text(804, y, job["period"], 15, c["green"] if current else c["sec"], 500, "end")]
        return out

    y = 110
    body += job_head(y, CURRENT, current=True)
    for line in CURRENT["summary"]:
        y += 30
        body.append(text(36, y, line, 17, c["text"]))
    y += 14
    for item in CURRENT["built"]:
        y += 30
        body.append(f'<circle cx="42" cy="{y-6}" r="3.5" fill="{c["sky"]}"/>')
        body.append(text(58, y, item, 17, c["body"]))
    for job in PREVIOUS:
        y += 30
        body.append(rule(36, 804, y, c))
        y += 38
        body += job_head(y, job)
        y += 30
        body.append(text(36, y, job["summary"], 17, c["body"]))
    h = y + 36
    body.insert(0, frame(w, h, c, [(840, -60, 260, c["sky"]), (0, h + 40, 220, c["violet"])], "ex"))
    label = (f"Experience. {CURRENT['company']}, {CURRENT['title']}, {CURRENT['period']}. "
             + " ".join(CURRENT["summary"]) + " Built: " + "; ".join(CURRENT["built"]) + ". "
             + " ".join(f"{j['company']}, {j['title']}, {j['period']}: {j['summary']}." for j in PREVIOUS))
    return svg(w, h, "\n".join(body), label)


def project(p, theme):
    c = THEMES[theme]
    w, h = 412, 204
    body = [
        frame(w, h, c, [(406, -32, 164, p["glow"])], "p"),
        text(26, 45, p["name"], 23, c["text"], 650),
        f'<path d="M372 43l13-13m-12 0h12v12" stroke="{c["text"]}" stroke-width="2" fill="none" '
        'stroke-linecap="round" stroke-linejoin="round"/>',
    ]
    for i, line in enumerate(wrap(p["desc"], 36)[:3]):
        body.append(text(26, 82 + i * 24, line, 17, c["body"]))
    body.append(rule(26, 386, 154, c))
    body.append(text(26, 182, " · ".join(p["tags"]), 15, c["body"], 500))
    return svg(w, h, "\n".join(body), f'{p["name"]}: {p["desc"]} {", ".join(p["tags"])}')


def contact(theme):
    c = THEMES[theme]
    w, h = 840, 108
    body = [
        frame(w, h, c, [(10, 150, 200, c["violet"])], "ct"),
        text(36, 63, "Email", 23, c["text"], 600),
        text(154, 64, EMAIL, 31, c["sky"], 600),
    ]
    return svg(w, h, "\n".join(body), f"Email {EMAIL}")


# ------------------------------------------------------------------ README


def picture(name, alt, width=None):
    w = f' width="{width}"' if width else ""
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{name}-dark.svg">'
            f'<source media="(prefers-color-scheme: light)" srcset="assets/{name}-light.svg">'
            f'<img alt="{esc(alt)}" src="assets/{name}-light.svg"{w}></picture>')


def readme():
    rows = []
    for i in range(0, len(PROJECTS), 2):
        cells = "\n".join(f'  <a href="{p["url"]}">{picture("project-" + p["slug"], p["name"] + ": " + p["desc"], "49%")}</a>'
                          for p in PROJECTS[i:i + 2])
        rows.append(f"<p>\n{cells}\n</p>")
    parts = [
        "<!-- Generated by scripts/build.py. Edit that file and run: python3 scripts/build.py -->",
        "<p>" + picture("intro", f"{NAME} (Leo). {ROLE} {WORK}") + "</p>",
        "<p>" + picture("skills", "Skills: " + ", ".join(l for _, it in SKILLS for l, _ in it)) + "</p>",
        "<p>" + picture("experience", "Experience at Triup, Seoul Labs and NportVerse") + "</p>",
        "\n\n".join(rows),
        f'<p><a href="mailto:{EMAIL}">' + picture("contact", f"Email {EMAIL}") + "</a></p>",
        f'<p align="center"><a href="{SITE}">bakhtiyor.dev</a>&nbsp;&nbsp;/&nbsp;&nbsp;'
        f'<a href="{LINKEDIN}">LinkedIn</a>&nbsp;&nbsp;/&nbsp;&nbsp;<a href="mailto:{EMAIL}">Email</a></p>',
    ]
    return "\n\n".join(parts) + "\n"


def main():
    ASSETS.mkdir(exist_ok=True)
    for old in ASSETS.glob("*.svg"):
        old.unlink()
    tiles = {"intro": intro, "skills": skills, "experience": experience, "contact": contact}
    for theme in THEMES:
        for name, fn in tiles.items():
            (ASSETS / f"{name}-{theme}.svg").write_text(fn(theme), encoding="utf-8")
        for p in PROJECTS:
            (ASSETS / f"project-{p['slug']}-{theme}.svg").write_text(project(p, theme), encoding="utf-8")
    (ROOT / "README.md").write_text(readme(), encoding="utf-8")
    print(f"wrote README.md and {len(list(ASSETS.glob('*.svg')))} SVGs")


if __name__ == "__main__":
    main()
