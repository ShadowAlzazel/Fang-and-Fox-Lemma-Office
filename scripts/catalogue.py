#!/usr/bin/env python3
"""Keep the Office's catalogue in step with the result folders.

Every folder under results/ has a README.md that starts with front matter:

    ---
    title: The triangle that doubles (OEIS A127752)
    subject: Integer sequences
    kind: result            # result | known | partial | research
    rank: 4                 # order within its section (lower first)
    lean: full              # full | partial | none
    summary: One sentence for the catalogue.
    ...
    ---

This script reads those fields and writes the generated blocks of README.md,
CONTENTS.md, HISTORY.md, docs/lean-status.md and docs/verification.md (between
<!-- catalogue:NAME:start --> and <!-- catalogue:NAME:end --> markers).

    python3 scripts/catalogue.py           # check: exit 1 if anything is invalid or stale
    python3 scripts/catalogue.py --write   # rewrite the generated blocks

Standard library only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
REPO = "https://github.com/ShadowAlzazel/Fang-and-Fox-Lemma-Office"

KINDS = {
    "result": "Results",
    "known": "Known results we formalized",
    "partial": "Partial results on open problems",
    "research": "Research desk",
}
LEAN = {"full": ("✅", "Lean: formalized stated result"),
        "partial": ("🟡", "Lean: partial formalization"),
        "none": ("⬜", "Lean: not formalized")}
REQUIRED = ("title", "subject", "kind", "lean", "summary")
KNOWN_KEYS = set(REQUIRED) | {"rank", "lean_files", "lean_note", "credit", "lefttosolve", "proof",
                              "story", "review", "verify", "added", "blackswan"}
PATH_KEYS = ("proof", "story", "review")


def parse_front_matter(text: str) -> dict | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    meta = {}
    for line in text[4:end].splitlines():
        if not line.strip():
            continue
        key, sep, value = line.partition(":")
        if not sep:
            raise ValueError(f"bad front matter line: {line!r}")
        meta[key.strip()] = value.strip()
    return meta


def load() -> tuple[list[dict], list[str]]:
    entries, errors = [], []
    for folder in sorted(p for p in RESULTS.iterdir() if p.is_dir()):
        readme = folder / "README.md"
        where = f"results/{folder.name}/README.md"
        if not readme.exists():
            errors.append(f"{where}: missing (every result folder needs one)")
            continue
        try:
            meta = parse_front_matter(readme.read_text(encoding="utf-8"))
        except ValueError as exc:
            errors.append(f"{where}: {exc}")
            continue
        if meta is None:
            errors.append(f"{where}: no front matter")
            continue
        for key in REQUIRED:
            if not meta.get(key):
                errors.append(f"{where}: missing {key}")
        for key in meta:
            if key not in KNOWN_KEYS:
                errors.append(f"{where}: unknown key {key}")
        if meta.get("kind") not in KINDS:
            errors.append(f"{where}: kind must be one of {', '.join(KINDS)}")
        if meta.get("lean") not in LEAN:
            errors.append(f"{where}: lean must be one of {', '.join(LEAN)}")
        if meta.get("lean") in ("full", "partial") and not meta.get("lean_files"):
            errors.append(f"{where}: lean is {meta.get('lean')} but lean_files is empty")
        for key in PATH_KEYS:
            value = meta.get(key, "")
            if value and not value.startswith("pending") and not (folder / value).exists():
                errors.append(f"{where}: {key} points to missing {value}")
        files = [f.strip() for f in meta.get("lean_files", "").split(",") if f.strip()]
        for f in files:
            if not (folder / f).exists():
                errors.append(f"{where}: lean file missing: {f}")
        meta["lean_files"] = files
        meta["slug"] = folder.name
        meta["rank"] = int(meta["rank"]) if meta.get("rank", "").isdigit() else 999
        entries.append(meta)
    entries.sort(key=lambda m: (list(KINDS).index(m["kind"]) if m["kind"] in KINDS else 9, m["rank"], m["title"]))
    return entries, errors


def cell(text: str) -> str:
    return text.replace("|", "\\|")


def link(m: dict, prefix: str = "") -> str:
    return f"[{cell(m['title'])}]({prefix}results/{m['slug']}/)"


def lts(m: dict) -> str:
    if not m.get("lefttosolve"):
        return "—"
    slug = m["lefttosolve"].rstrip("/").rsplit("/", 1)[-1]
    return f"[{cell(slug)}]({m['lefttosolve']})"


def by_kind(entries, kind):
    return [m for m in entries if m["kind"] == kind]


def readme_block(entries) -> str:
    out = ["✅ Lean: formalized stated result · 🟡 partial formalization · ⬜ not formalized. "
           "Credits are for Left to Solve. Full list with sources: [CONTENTS.md](CONTENTS.md).", ""]
    for kind in ("result", "known", "partial"):
        rows = by_kind(entries, kind)
        if not rows:
            continue
        out += [f"### {KINDS[kind]}", "", "| Problem | Lean | Left to Solve | Credit |", "| :--- | :---: | :--- | :--- |"]
        for i, m in enumerate(rows, 1):
            out.append(f"| **{i}.** {link(m)} | {LEAN[m['lean']][0]} | {lts(m)} | {cell(m.get('credit') or '—')} |")
        out.append("")
    rows = by_kind(entries, "research")
    if rows:
        out += [f"### {KINDS['research']}", "", "Campaigns in progress. Nothing here is claimed as a result.", ""]
        out += [f"- {link(m)}: {m['summary']}" for m in rows]
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def contents_block(entries) -> str:
    out = []
    for kind, heading in KINDS.items():
        rows = by_kind(entries, kind)
        if not rows:
            continue
        out += [f"## {heading}", "", "| Result | Subject | Scope | Lean | Evidence |", "| --- | --- | --- | --- | --- |"]
        for m in rows:
            base = f"results/{m['slug']}/"
            ev = []
            if m.get("proof"):
                ev.append(f"[Proof]({base}{m['proof']})")
            if m.get("story"):
                ev.append(f"[Story]({base}{m['story']})")
            if m.get("review") and not m["review"].startswith("pending"):
                ev.append(f"[Review]({base}{m['review']})")
            if m["lean_files"]:
                ev.append(f"[Lean]({base}{m['lean_files'][0]})")
            if m.get("lefttosolve"):
                ev.append(f"[Left to Solve]({m['lefttosolve']})")
            if m.get("blackswan"):
                ev.append(f"[Black Swan]({m['blackswan']})")
            out.append(f"| {link(m)} | {cell(m['subject'])} | {cell(m['summary'])} | {LEAN[m['lean']][0]} {LEAN[m['lean']][1][6:]} | {' · '.join(ev) or '—'} |")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def lean_block(entries) -> str:
    out = []
    for m in entries:
        if m["kind"] == "research" and m["lean"] == "none":
            continue
        out += [f"## {m['title']}", "", f"{LEAN[m['lean']][0]} **{LEAN[m['lean']][1]}.** {m.get('lean_note', '')}".rstrip(), ""]
        if m["lean_files"]:
            out.append("Files: " + ", ".join(f"[`{f}`](../results/{m['slug']}/{f})" for f in m["lean_files"]))
            out.append("")
    return "\n".join(out).rstrip() + "\n"


def verification_block(entries) -> str:
    out = []
    for m in entries:
        if m["kind"] == "research":
            continue
        out += [f"## {m['title']}", ""]
        if m.get("verify"):
            out += ["Run from the repository root:", "", "```bash", m["verify"], "```", ""]
        else:
            out += ["No standalone checker yet. See the [result page](../results/" + m["slug"] + "/) for what exists.", ""]
        review = m.get("review", "")
        if review.startswith("pending"):
            out += [f"Review: {review}.", ""]
        elif review:
            out += [f"Review: [{review}](../results/{m['slug']}/{review}).", ""]
    return "\n".join(out).rstrip() + "\n"


def history_block(entries) -> str:
    out = []
    for m in sorted(entries, key=lambda m: (m.get("added", ""), m["title"]), reverse=True):
        out.append(f"- {m.get('added', 'undated')} · {link(m)} ({KINDS[m['kind']].lower()})")
    return "\n".join(out) + "\n"


BLOCKS = {
    "README.md": ("results", readme_block),
    "CONTENTS.md": ("contents", contents_block),
    "HISTORY.md": ("history", history_block),
    "docs/lean-status.md": ("lean", lean_block),
    "docs/verification.md": ("verification", verification_block),
}


def replace_block(text: str, name: str, body: str) -> str | None:
    start, end = f"<!-- catalogue:{name}:start -->", f"<!-- catalogue:{name}:end -->"
    pattern = re.compile(re.escape(start) + r"\n.*?" + re.escape(end), re.S)
    if not pattern.search(text):
        return None
    return pattern.sub(lambda _: f"{start}\n{body}{end}", text)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--write", action="store_true", help="rewrite the generated blocks")
    args = parser.parse_args()
    entries, errors = load()
    stale = []
    for rel, (name, render) in BLOCKS.items():
        path = ROOT / rel
        if not path.exists():
            errors.append(f"{rel}: missing")
            continue
        old = path.read_text(encoding="utf-8")
        new = replace_block(old, name, render(entries))
        if new is None:
            errors.append(f"{rel}: no <!-- catalogue:{name}:start/end --> markers")
        elif new != old:
            if args.write:
                path.write_text(new, encoding="utf-8")
            else:
                stale.append(rel)
    for e in errors:
        print(f"error: {e}")
    for s in stale:
        print(f"stale: {s} (run python3 scripts/catalogue.py --write)")
    if errors or stale:
        return 1
    print(f"catalogue ok: {len(entries)} entries")
    return 0


if __name__ == "__main__":
    sys.exit(main())
