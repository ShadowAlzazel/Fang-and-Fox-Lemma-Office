#!/usr/bin/env python3
"""Build the Office's public site from the repository into _site/.

    pip install markdown==3.7
    python3 scripts/build_site.py            # writes _site/
    python3 scripts/build_site.py --out DIR

The site is generated from main: the catalogue home page with search and filters,
one overview page per result folder (from its README front matter and body), its
proof, Lean and review pages, and the catalogue documents. Every committed file is
copied as well, so story pages, figures and lanterns keep their addresses. The
hand-made board (the old index.html) moves to board.html, and a story page at
results/<slug>/index.html moves to results/<slug>/story.html.

Math in Markdown is kept as TeX and typeset in the browser by KaTeX.
"""
from __future__ import annotations

import argparse
import html
import json
import os
import posixpath
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalogue  # noqa: E402

ROOT = catalogue.ROOT
REPO = catalogue.REPO
SITE_NAME = "Fang & Fox Lemma Office"
DOC_PAGES = {  # repository Markdown -> site page
    "CONTENTS.md": ("catalogue/index.html", "Catalogue"),
    "HISTORY.md": ("history/index.html", "History"),
    "AGENTS.md": ("rules/index.html", "Rules for adding a result"),
    "docs/verification.md": ("docs/verification/index.html", "Verification"),
    "docs/lean-status.md": ("docs/lean-status/index.html", "Lean status"),
    "ml-ai/README.md": ("ml-ai/index.html", "ML/AI desk"),
    "ml-ai/notes/README.md": ("ml-ai/notes/index.html", "ML/AI notes"),
    "ml-ai/notes/complementary-learning-systems.md": ("ml-ai/notes/complementary-learning-systems/index.html", "Complementary Learning Systems"),
    "ml-ai/notes/sparse-reward-subsystem.md": ("ml-ai/notes/sparse-reward-subsystem/index.html", "Sparse Reward Subsystem"),
    "ml-ai/notes/llm-jepa.md": ("ml-ai/notes/llm-jepa/index.html", "LLM-JEPA"),
    "ml-ai/notes/hopfield-networks.md": ("ml-ai/notes/hopfield-networks/index.html", "Hopfield Networks is All You Need"),
    "ml-ai/research/README.md": ("ml-ai/research/index.html", "ML research"),
    "ml-ai/research/IDEAS.md": ("ml-ai/research/ideas/index.html", "ShadowAlzazel's ideas"),
    "ml-ai/research/jepa.md": ("ml-ai/research/jepa/index.html", "JEPA, as we talked it through"),
    "ml-ai/research/lucid-dreamer.md": ("ml-ai/research/lucid-dreamer/index.html", "The lucid dreamer"),
    "ml-ai/research/attracting-cycles-toy.md": ("ml-ai/research/attracting-cycles-toy/index.html", "Memories as attracting cycles"),
    "ml-ai/research/complex-attractor-memory.md": ("ml-ai/research/complex-attractor-memory/index.html", "Complex attractor memory"),
    "ml-ai/research/JOURNAL.md": ("ml-ai/research/journal/index.html", "The Abbey journal"),
}
NAV = [("Results", "index.html"), ("Partial results", "index.html#partial"), ("Research desk", "index.html#research"),
       ("ML/AI", "ml-ai/index.html"), ("Verification", "docs/verification/index.html"),
       ("Lean status", "docs/lean-status/index.html")]
CURRENT = ' aria-current="page"'
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist"

# Light/dark toggle. The head script runs before paint so a saved choice never flashes.
THEME_HEAD_JS = ("try{var t=localStorage.getItem('lo-theme');"
                 "if(t==='light'||t==='dark')document.documentElement.dataset.theme=t}catch(e){}")
THEME_BODY_JS = """(function(){
var root=document.documentElement,btn=document.getElementById('theme-toggle');
if(!btn)return;
var mq=window.matchMedia('(prefers-color-scheme: dark)');
function current(){return root.dataset.theme||(mq.matches?'dark':'light')}
function show(){var dark=current()==='dark';
document.getElementById('theme-icon').textContent=dark?'\u2600':'\u263E';
document.getElementById('theme-label').textContent=dark?'Light mode':'Dark mode';
btn.setAttribute('aria-label',dark?'Switch to light mode':'Switch to dark mode')}
btn.addEventListener('click',function(){var next=current()==='dark'?'light':'dark';
root.dataset.theme=next;try{localStorage.setItem('lo-theme',next)}catch(e){}show()});
if(mq.addEventListener)mq.addEventListener('change',show);
show()})();"""

CSS = """
:root{--paper:#f5f6f9;--surface:#fff;--ink:#1b2230;--soft:#3a4354;--muted:#586275;--rule:#d8dde7;--line:#2563b8;
--petal:#cf5428;--proven:#14613f;--proven-bg:#e3f3ea;--open:#7a4a0e;--open-bg:#f8ecd9;--none-bg:#eceff4;--code:#1b2230;--code-ink:#e3e7ef}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){--paper:#10141c;--surface:#171d28;--ink:#e3e7ef;--soft:#c5cdd9;--muted:#9aa4b5;--rule:#29313f;
--line:#73a9ee;--petal:#f0804f;--proven:#5fcf98;--proven-bg:#173226;--open:#e6b25c;--open-bg:#3a2c15;--none-bg:#242b38;--code:#0b0f16}}
:root[data-theme=dark]{--paper:#10141c;--surface:#171d28;--ink:#e3e7ef;--soft:#c5cdd9;--muted:#9aa4b5;--rule:#29313f;
--line:#73a9ee;--petal:#f0804f;--proven:#5fcf98;--proven-bg:#173226;--open:#e6b25c;--open-bg:#3a2c15;--none-bg:#242b38;--code:#0b0f16}
:root{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark}}
.theme{display:inline-flex;align-items:center;gap:6px;font:inherit;font-size:14px;color:var(--muted);background:transparent;border:1px solid var(--rule);border-radius:999px;padding:5px 12px;cursor:pointer}
.theme:hover{color:var(--ink);border-color:var(--muted)}.theme:focus-visible{outline:2px solid var(--line);outline-offset:2px}
.headright{display:flex;flex-wrap:wrap;gap:12px 22px;align-items:center}
*{box-sizing:border-box}
body{margin:0;background:var(--paper);color:var(--ink);font-family:"Instrument Sans",system-ui,sans-serif}
a{color:var(--line)}a:hover{color:var(--ink)}
.wrap{max-width:1080px;margin:0 auto;padding:0 32px}
.skip{position:absolute;left:-999px}.skip:focus{left:8px;top:8px;background:var(--surface);padding:8px}
header.site{background:var(--surface);border-bottom:1px solid var(--rule)}
header.site .wrap{display:flex;flex-wrap:wrap;gap:16px;align-items:center;justify-content:space-between;padding-top:18px;padding-bottom:18px}
.brand{display:flex;gap:12px;align-items:center;text-decoration:none;color:var(--ink)}
.mark{width:34px;height:34px;border-radius:8px;background:#1b2230;color:#f0804f;display:flex;align-items:center;justify-content:center;font-family:"STIX Two Text",serif;font-size:20px}
.brand span:last-child{font-family:"STIX Two Text",serif;font-size:24px}
nav.main{display:flex;flex-wrap:wrap;gap:6px 22px;font-size:15px}
nav.main a{color:var(--muted);text-decoration:none;padding:4px 0}nav.main a[aria-current]{color:var(--petal);font-weight:600}
main{padding:48px 0 80px}
h1{margin:0;font-family:"STIX Two Text",serif;font-weight:400;font-size:clamp(36px,6vw,56px);line-height:1.08}
.lede{margin:18px 0 0;max-width:720px;font-size:18px;line-height:1.55;color:var(--soft)}
.stats{margin:14px 0 0;font-size:14px;color:var(--muted)}
.filters{margin-top:40px;padding:20px 0;border-top:1px solid var(--rule);border-bottom:1px solid var(--rule);display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end}
.filters label{display:flex;flex-direction:column;gap:6px;font-size:13px;color:var(--muted)}
.filters input,.filters select{height:44px;padding:0 12px;border:1px solid var(--rule);border-radius:6px;font:inherit;font-size:15px;color:var(--ink);background:var(--surface)}
.count{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;padding:14px 0;font-size:14px;color:var(--muted)}
.card{display:flex;flex-wrap:wrap;gap:20px 40px;padding:26px 0;border-top:1px solid var(--rule)}
.card .body{flex:999 1 480px;min-width:0}.card .side{flex:1 1 220px;display:flex;flex-direction:column;gap:10px;align-items:flex-start}
.subject{font-size:13px;color:var(--muted)}
.card h2{margin:6px 0 0;font-family:"STIX Two Text",serif;font-weight:400;font-size:27px;line-height:1.2}.card h2 a{color:var(--ink);text-decoration:none}
.card p{margin:10px 0 0;font-family:"STIX Two Text",serif;font-size:18px;line-height:1.55;color:var(--soft)}
.links{display:flex;flex-wrap:wrap;gap:16px;font-size:14px}
.chip{display:inline-block;padding:5px 10px;border-radius:4px;font-size:13px;background:var(--none-bg);color:var(--soft)}
.chip.full{background:var(--proven-bg);color:var(--proven)}.chip.partial,.chip.credit{background:var(--open-bg);color:var(--open)}
section.block{margin-top:64px}section.block h2{margin:0;font-family:"STIX Two Text",serif;font-weight:400;font-size:34px}
section.block>p{margin:10px 0 20px;max-width:720px;font-size:16px;line-height:1.55;color:var(--soft)}
.tablebox table{min-width:640px}
.tablebox{overflow-x:auto;border:1px solid var(--rule);border-radius:8px;background:var(--surface)}
table{width:100%;border-collapse:collapse;font-size:15px}th,td{padding:12px 16px;border-bottom:1px solid var(--rule);text-align:left;vertical-align:top}
th{font-size:13px;color:var(--muted);font-weight:600}tr:last-child td{border-bottom:0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px}
.tile{padding:20px;background:var(--surface);border:1px solid var(--rule);border-radius:8px}
.tile .tag{font-size:13px;color:var(--open);font-weight:600}.tile h3{margin:8px 0 6px;font-family:"STIX Two Text",serif;font-weight:400;font-size:22px}
.tile h3 a{color:var(--ink);text-decoration:none}.tile p{margin:0;font-size:15px;line-height:1.5;color:var(--soft)}
.crumb{font-size:14px;color:var(--muted)}
.chips{margin-top:20px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}
details.what{margin-top:14px;font-size:15px}details.what summary{cursor:pointer;padding:12px 0}
details.what p{margin:4px 0 0;max-width:720px;line-height:1.55;color:var(--soft)}
.layout{margin-top:28px;border-top:1px solid var(--rule);padding-top:32px;display:flex;flex-wrap:wrap;gap:40px}
aside.side{flex:1 1 200px;display:flex;flex-direction:column;gap:28px;font-size:15px}
aside.side h2{margin:0 0 10px;font-size:14px;font-weight:600}aside.side ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
aside.side a{color:var(--soft);text-decoration:none}aside.side a[aria-current]{color:var(--petal)}
aside.side nav+nav{border-top:1px solid var(--rule);padding-top:20px}
article.doc{flex:999 1 560px;min-width:0;background:var(--surface);border:1px solid var(--rule);border-radius:8px;padding:36px 40px;
font-family:"STIX Two Text",serif;font-size:19px;line-height:1.6;overflow-wrap:break-word}
article.doc h2{font-weight:400;font-size:30px;margin:36px 0 0}article.doc h2:first-child{margin-top:0}
article.doc h1{font-weight:400;font-size:34px;margin:0 0 12px}
article.doc h3{font-weight:600;font-size:21px;margin:28px 0 0}
article.doc table{font-family:"Instrument Sans",sans-serif;font-size:14px;display:block;overflow-x:auto}
article.doc img{max-width:100%;height:auto}
article.doc .katex-display{overflow-x:auto;overflow-y:hidden}
article.doc pre{padding:14px 16px;background:var(--code);color:var(--code-ink);border-radius:6px;overflow-x:auto;font-size:14px;line-height:1.5}
code{font-family:"IBM Plex Mono",ui-monospace,monospace;font-size:.85em}
footer.site{border-top:1px solid var(--rule);background:var(--surface)}
footer.site .wrap{padding-top:24px;padding-bottom:24px;display:flex;flex-wrap:wrap;gap:12px 24px;justify-content:space-between;font-size:14px;color:var(--muted)}
footer.site span{display:flex;flex-wrap:wrap;gap:18px}
@media (max-width:640px){.wrap{padding:0 18px}article.doc{padding:24px 20px}article.doc table{font-size:13px}article.doc th,article.doc td{padding:8px 10px}article.doc h3{font-size:19px}article.doc ul,article.doc ol{padding-left:20px}}
"""

HOME_JS = """
const data = JSON.parse(document.getElementById('catalogue-data').textContent);
const q = document.getElementById('q'), subj = document.getElementById('subject'), lean = document.getElementById('lean');
function apply(){
  const term = q.value.trim().toLowerCase(); let n = 0;
  for (const card of document.querySelectorAll('#results .card')) {
    const d = data[card.dataset.slug];
    const ok = (!term || d.text.includes(term)) && (subj.value === 'all' || d.subject === subj.value) && (lean.value === 'all' || d.lean === lean.value);
    card.hidden = !ok; if (ok) n++;
  }
  document.getElementById('count').textContent = n === 1 ? '1 result' : n + ' results';
}
for (const el of [q, subj, lean]) el.addEventListener('input', apply);
apply();
"""


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def rel(target: str, page: str) -> str:
    """Relative URL from site page `page` to site path `target` (both posix, from the site root)."""
    base = posixpath.dirname(page) or "."
    path, _, frag = target.partition("#")
    if path.endswith("index.html"):
        path = path[: -len("index.html")]
    r = posixpath.relpath(path or ".", base) if path else posixpath.relpath(".", base)
    if (path == "" or path.endswith("/")) and not r.endswith("/"):
        r += "/"
    if r == "./":
        r = "./"
    return r + (f"#{frag}" if frag else "")


def page(title: str, path: str, body: str, current: str = "", desc: str = "", extra_head: str = "", script: str = "") -> str:
    nav = "".join(
        f'<a href="{esc(rel(href, path))}"{CURRENT if label == current else ""}>{esc(label)}</a>'
        for label, href in NAV) + f'<a href="{REPO}">GitHub</a>'
    full_title = title if title == SITE_NAME else f"{title} | {SITE_NAME}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(full_title)}</title>
<meta name="description" content="{esc(desc or 'Proofs of open problems and known results, written for a reader and checked in Lean 4.')}">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;500;600;700&family=STIX+Two+Text:ital,wght@0,400;0,600;1,400&family=IBM+Plex+Mono&display=swap">
<link rel="stylesheet" href="{rel('assets/site.css', path)}">
<script>{THEME_HEAD_JS}</script>
{extra_head}</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="{rel('index.html', path)}"><span class="mark" aria-hidden="true">∎</span><span>{SITE_NAME}</span></a>
<div class="headright"><nav class="main" aria-label="Main navigation">{nav}</nav>
<button type="button" class="theme" id="theme-toggle" aria-label="Switch colour theme"><span aria-hidden="true" id="theme-icon">◐</span><span id="theme-label">Theme</span></button></div>
</div></header>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer class="site"><div class="wrap">
<span>By ShadowAlzazel, Alo and Kumi-San. Proofs are unrefereed unless marked.</span>
<span><a href="{rel('catalogue/index.html', path)}">Catalogue and sources</a><a href="{rel('history/index.html', path)}">History</a><a href="{rel('rules/index.html', path)}">Rules</a><a href="{rel('board.html', path)}">The board</a></span>
</div></footer>
<script>{THEME_BODY_JS}</script>
{script}</body>
</html>
"""


MATH = re.compile(r"\$\$.+?\$\$|\\\[.+?\\\]|\\\(.+?\\\)", re.S)
KATEX_HEAD = (f'<link rel="stylesheet" href="{KATEX}/katex.min.css">\n'
              f'<script defer src="{KATEX}/katex.min.js"></script>\n'
              f'<script defer src="{KATEX}/contrib/auto-render.min.js" onload="renderMathInElement(document.body,'
              "{delimiters:[{left:'$$',right:'$$',display:true},{left:'\\\\[',right:'\\\\]',display:true},"
              "{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false})\"></script>\n")


def strip_front_matter(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---\n", 4)
        if end >= 0:
            return text[end + 5:]
    return text


class Renderer:
    def __init__(self, entries: list[dict], files: set[str]):
        self.entries = {m["slug"]: m for m in entries}
        self.files = files
        self.md_map = {"README.md": "index.html"}
        for src, (dest, _) in DOC_PAGES.items():
            self.md_map[src] = dest
        for m in entries:
            base = f"results/{m['slug']}/"
            self.md_map[base + "README.md"] = base + "index.html"
            for key in ("proof", "review"):
                if m.get(key, "").endswith(".md"):
                    self.md_map[posixpath.normpath(base + m[key])] = f"{base}{key}/index.html"

    def site_target(self, repo_path: str) -> str | None:
        """Where a repository path lives on the site, or None to link to GitHub."""
        repo_path = posixpath.normpath(repo_path)
        if repo_path in self.md_map:
            return self.md_map[repo_path]
        if repo_path + "/README.md" in self.md_map:
            return self.md_map[repo_path + "/README.md"]
        if repo_path == "index.html":
            return "board.html"
        parts = repo_path.split("/")
        if len(parts) == 3 and parts[0] == "results" and parts[2] == "index.html" and parts[1] in self.entries:
            return f"results/{parts[1]}/story.html"
        if repo_path.endswith(".md"):
            return None
        if repo_path in self.files:
            return repo_path
        if len(parts) == 2 and parts[0] == "results" and parts[1] in self.entries:
            return f"results/{parts[1]}/index.html"
        return None

    def rewrite(self, rendered: str, src_dir: str, page_path: str) -> str:
        def fix(match):
            attr, url = match.group(1), html.unescape(match.group(2))
            if re.match(r"^[a-z][a-z0-9+.-]*:|^#|^/", url, re.I):
                return match.group(0)
            path, _, frag = url.partition("#")
            repo_path = posixpath.normpath(posixpath.join(src_dir, path)) if path else None
            if repo_path is None:
                return match.group(0)
            target = self.site_target(repo_path)
            if target is None:
                kind = "tree" if url.endswith("/") or "." not in posixpath.basename(repo_path) else "blob"
                new = f"{REPO}/{kind}/main/{repo_path}" + (f"#{frag}" if frag else "")
            else:
                new = rel(target + (f"#{frag}" if frag else ""), page_path)
            return f'{attr}="{esc(new)}"'
        return re.sub(r'\b(href|src)="([^"]*)"', fix, rendered)

    def markdown(self, text: str, src_dir: str, page_path: str) -> tuple[str, list[tuple[str, str]]]:
        stash: list[str] = []

        def hide(m):
            stash.append(m.group(0))
            return f"@@MATH{len(stash) - 1}@@"
        text = MATH.sub(hide, text)
        md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
        out = md.convert(text)
        out = re.sub(r"@@MATH(\d+)@@", lambda m: esc(stash[int(m.group(1))]), out)
        heads = [(t["id"], t["name"]) for tok in md.toc_tokens for t in [tok] if t["level"] == 2]
        if not heads:
            heads = [(c["id"], c["name"]) for tok in md.toc_tokens for c in tok.get("children", []) if c["level"] == 2]
        return self.rewrite(out, src_dir, page_path), heads


def chip(m: dict) -> str:
    icon, label = catalogue.LEAN[m["lean"]]
    return f'<span class="chip {m["lean"]}">{esc(label)}</span>'


def credit_chip(m: dict) -> str:
    c = m.get("credit", "")
    if c.startswith("Credited"):
        return '<span class="chip credit">Left to Solve: credited</span>'
    return ""


def build_home(entries: list[dict]) -> str:
    path = "index.html"
    results = [m for m in entries if m["kind"] in ("result", "known")]
    partial = [m for m in entries if m["kind"] == "partial"]
    research = [m for m in entries if m["kind"] == "research"]
    full = sum(1 for m in results if m["lean"] == "full")
    part = sum(1 for m in results if m["lean"] == "partial")
    credited = sum(1 for m in entries if m.get("credit", "").startswith("Credited") or "(credited)" in m.get("credit", ""))
    stats = (f"{len(results)} results and known theorems · {full} fully formalized in Lean · {part} partial · "
             f"{credited} credited on Left to Solve · {len(partial)} partial results · {len(research)} research campaigns")
    subjects = sorted({m["subject"] for m in results})
    cards = []
    for m in results:
        base = f"results/{m['slug']}/"
        links = [f'<a href="{rel(base + "index.html", path)}">Read result</a>']
        if m.get("proof", "").endswith(".md"):
            links.append(f'<a href="{rel(base + "proof/index.html", path)}">Proof</a>')
        if m["lean_files"]:
            links.append(f'<a href="{rel(base + "lean/index.html", path)}">Lean</a>')
        kind_note = " · known result" if m["kind"] == "known" else ""
        cards.append(f"""<article class="card" data-slug="{esc(m['slug'])}">
<div class="body"><div class="subject">{esc(m['subject'])}{kind_note}</div>
<h2><a href="{rel(base + 'index.html', path)}">{esc(m['title'])}</a></h2>
<p>{esc(m['summary'])}</p></div>
<div class="side">{chip(m)}{credit_chip(m)}<div class="links">{''.join(links)}</div></div>
</article>""")
    prow = "".join(
        f'<tr><td><a href="{rel("results/" + m["slug"] + "/index.html", path)}">{esc(m["title"])}</a></td>'
        f'<td>{esc(m["summary"])}</td><td>{esc(catalogue.LEAN[m["lean"]][1][6:].capitalize())}</td></tr>' for m in partial)
    tiles = "".join(
        f'<div class="tile"><div class="tag">Open · {esc(m["subject"])}</div>'
        f'<h3><a href="{rel("results/" + m["slug"] + "/index.html", path)}">{esc(m["title"])}</a></h3>'
        f'<p>{esc(m["summary"])}</p></div>' for m in research)
    data = {m["slug"]: {"subject": m["subject"], "lean": m["lean"],
                        "text": f"{m['title']} {m['summary']} {m['slug']} {m.get('lefttosolve', '')}".lower()} for m in results}
    options = "".join(f'<option value="{esc(s)}">{esc(s)}</option>' for s in subjects)
    body = f"""<h1>Lemma Office results</h1>
<p class="lede">Proofs of open problems and known results, each written for a reader and checked in Lean 4. Intuition first, Lean as the receipt.</p>
<p class="stats">{esc(stats)}</p>
<div class="filters">
<label style="flex:3 1 300px">Search results<input id="q" type="search" placeholder="Problem, OEIS number or Left to Solve id"></label>
<label style="flex:1 1 200px">Subject<select id="subject"><option value="all">All subjects</option>{options}</select></label>
<label style="flex:1 1 200px">Lean status<select id="lean"><option value="all">All statuses</option><option value="full">Formalized stated result</option><option value="partial">Partial formalization</option><option value="none">Not formalized</option></select></label>
</div>
<div class="count"><span id="count" aria-live="polite">{len(results)} results</span><a href="{rel('catalogue/index.html', path)}">Full catalogue and sources</a></div>
<div id="results">{''.join(cards)}</div>
<section class="block" id="partial"><h2>Partial results on open problems</h2>
<p>Precise theorems and computer-assisted checks that advance an open problem without settling it. Each page states its exact scope and what stays open.</p>
<div class="tablebox"><table><thead><tr><th>Result</th><th>Scope</th><th>Lean</th></tr></thead><tbody>{prow}</tbody></table></div></section>
<section class="block" id="research"><h2>Research desk</h2>
<p>Campaigns in progress. Nothing here is claimed as a result, and none of it counts toward the totals above.</p>
<div class="grid">{tiles}</div></section>
<script type="application/json" id="catalogue-data">{json.dumps(data, ensure_ascii=False).replace('</', '<' + chr(92) + '/')}</script>"""
    return page(SITE_NAME, path, body, current="Results", script=f"<script>{HOME_JS}</script>\n")


def result_pages(m: dict, r: Renderer) -> dict[str, str]:
    slug, base = m["slug"], f"results/{m['slug']}/"
    pages: dict[str, tuple[str, str, str]] = {}  # path -> (label, md text or html, kind)
    readme = strip_front_matter((ROOT / base / "README.md").read_text(encoding="utf-8"))
    readme = re.sub(r"\A\s*#[^\n]*\n", "", readme)  # title is shown above
    readme = re.sub(r"\A\s*\[Collection\][^\n]*\n", "", readme)
    sub = [("Result overview", base + "index.html")]
    if m.get("proof", "").endswith(".md"):
        sub.append(("Proof", base + "proof/index.html"))
    if m["lean_files"]:
        sub.append(("Lean details", base + "lean/index.html"))
    if m.get("review", "").endswith(".md"):
        sub.append(("Review", base + "review/index.html"))
    if m.get("story") and m["story"].endswith(".html"):
        story = "story.html" if m["story"] == "index.html" else m["story"]
        sub.append(("Story page", base + story))

    def wrap(path: str, label: str, content: str, heads: list[tuple[str, str]]) -> str:
        side = "".join(f'<li><a href="{rel(href, path)}"{CURRENT if href == path else ""}>{esc(lab)}</a></li>' for lab, href in sub)
        onpage = "".join(f'<li><a href="#{esc(i)}">{esc(n)}</a></li>' for i, n in heads)
        chips = chip(m) + credit_chip(m)
        if m["kind"] in ("partial", "research", "known"):
            chips += f'<span class="chip">{esc(catalogue.KINDS[m["kind"]].rstrip("s").replace("Known results we formalized", "Known result"))}</span>'
        what = ""
        if m.get("lean_note"):
            what = f'<details class="what"><summary>What Lean checks</summary><p>{esc(m["lean_note"])}</p></details>'
        crumbs = f'<a href="{rel("index.html", path)}">All results</a> / <a href="{rel(base + "index.html", path)}">{esc(m["title"])}</a>'
        if label != "Result overview":
            crumbs += f" / {esc(label)}"
        body = f"""<nav class="crumb" aria-label="Breadcrumb">{crumbs}</nav>
<h1 style="margin-top:18px;max-width:820px">{esc(m['title'])}</h1>
<div class="chips">{chips}<a href="{rel('docs/lean-status/index.html', path)}">Exact checked scope</a></div>
{what}
<div class="layout"><aside class="side"><nav aria-label="Result pages"><h2>Result</h2><ul>{side}</ul></nav>
{f'<nav aria-label="On this page"><h2>On this page</h2><ul>{onpage}</ul></nav>' if onpage else ''}</aside>
<article class="doc">{content}</article></div>"""
        return page(f"{m['title']}{'' if label == 'Result overview' else ' · ' + label}", path, body,
                    current="Results", desc=m["summary"], extra_head=KATEX_HEAD)

    out = {}
    p = base + "index.html"
    content, heads = r.markdown(readme, base.rstrip("/"), p)
    out[p] = wrap(p, "Result overview", content, heads)
    for key, label in (("proof", "Proof"), ("review", "Review")):
        if m.get(key, "").endswith(".md"):
            src = posixpath.normpath(base + m[key])
            p = f"{base}{key}/index.html"
            text = (ROOT / src).read_text(encoding="utf-8")
            text = re.sub(r"\A\s*#[^\n]*\n", "", strip_front_matter(text))  # title is shown above
            content, heads = r.markdown(text, posixpath.dirname(src), p)
            out[p] = wrap(p, label, content, heads)
    if m["lean_files"]:
        p = base + "lean/index.html"
        parts = []
        if m.get("lean_note"):
            parts.append(f"<p>{esc(m['lean_note'])}</p>")
        for f in m["lean_files"]:
            code = (ROOT / base / f).read_text(encoding="utf-8")
            fid = re.sub(r"[^a-z0-9]+", "-", f.lower()).strip("-")
            parts.append(f'<h2 id="{fid}">{esc(f)}</h2><p><a href="{esc(rel(base + f, p))}">Raw file</a> · '
                         f'<a href="{REPO}/blob/main/{base}{esc(f)}">On GitHub</a></p><pre><code>{esc(code)}</code></pre>')
        out[p] = wrap(p, "Lean details", "\n".join(parts), [(re.sub(r"[^a-z0-9]+", "-", f.lower()).strip("-"), f) for f in m["lean_files"]])
    return out


def build_doc(src: str, dest: str, title: str, r: Renderer) -> str:
    text = (ROOT / src).read_text(encoding="utf-8")
    text = re.sub(r"\A\s*#[^\n]*\n", "", text)
    content, heads = r.markdown(text, posixpath.dirname(src), dest)
    current = {"Verification": "Verification", "Lean status": "Lean status"}.get(title, "")
    if src.startswith("ml-ai/"):
        current = "ML/AI"
    body = f"""<nav class="crumb" aria-label="Breadcrumb"><a href="{rel('index.html', dest)}">All results</a> / {esc(title)}</nav>
<h1 style="margin-top:18px">{esc(title)}</h1>
<div class="layout">{'<aside class="side"><nav aria-label="On this page"><h2>On this page</h2><ul>' + ''.join(f'<li><a href="#{esc(i)}">{esc(n)}</a></li>' for i, n in heads) + '</ul></nav></aside>' if heads else ''}
<article class="doc">{content}</article></div>"""
    return page(title, dest, body, current=current, extra_head=KATEX_HEAD)


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [f for f in out.decode().split("\0") if f and not f.startswith(".github/")]


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the public site into _site/.")
    parser.add_argument("--out", default=str(ROOT / "_site"))
    args = parser.parse_args()
    entries, errors = catalogue.load()
    if errors:
        for e in errors:
            print(f"error: {e}")
        return 1
    out = Path(args.out)
    if out.exists():
        shutil.rmtree(out)
    files = tracked_files()
    stories = {f"results/{m['slug']}/index.html" for m in entries if (ROOT / "results" / m["slug"] / "index.html").exists()}
    for f in files:
        if f == "index.html":
            dest = "board.html"
        elif f in stories:
            dest = f[: -len("index.html")] + "story.html"
        else:
            dest = f
        (out / dest).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / f, out / dest)
    r = Renderer(entries, set(files))
    generated = {"index.html": build_home(entries), "assets/site.css": CSS.strip() + "\n", ".nojekyll": ""}
    for m in entries:
        generated.update(result_pages(m, r))
    for src, (dest, title) in DOC_PAGES.items():
        generated[dest] = build_doc(src, dest, title, r)
    for path, text in generated.items():
        (out / path).parent.mkdir(parents=True, exist_ok=True)
        (out / path).write_text(text, encoding="utf-8")
    print(f"site: {len(generated)} pages generated, {len(files)} files copied into {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
