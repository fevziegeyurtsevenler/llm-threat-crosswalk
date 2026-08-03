#!/usr/bin/env python3
"""Render every derived artifact in this repo FROM data/crosswalk.json.

Standard library only. `data/crosswalk.json` is the single source of truth. This
script regenerates, so they can never drift:

  * data/crosswalk.csv    - one row per crosswalk edge (flat, spreadsheet-ready)
  * data/crosswalk.jsonld - JSON-LD export using schema.org DefinedTerm nodes
  * data/crosswalk.yaml   - a YAML mirror of the JSON (convenience, not a parser)
  * README.md tables      - spliced between generated-content markers

Nothing here is invented: the script only reformats the hand-verified data file.

Usage:
  python build.py            regenerate all artifacts
  python build.py --check    exit non-zero if any artifact is out of date (CI)
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(ROOT, "data", "crosswalk.json")
CSV_PATH = os.path.join(ROOT, "data", "crosswalk.csv")
JSONLD_PATH = os.path.join(ROOT, "data", "crosswalk.jsonld")
YAML_PATH = os.path.join(ROOT, "data", "crosswalk.yaml")
README_PATH = os.path.join(ROOT, "README.md")

START = "<!-- CROSSWALK:START -->"
END = "<!-- CROSSWALK:END -->"

RELATION_GLYPH = {
    "official": "official",
    "interpretive": "interpretive",
    "unknown": "unknown",
}


# --------------------------------------------------------------------------- #
# Loading
# --------------------------------------------------------------------------- #
def load_data(path: str = DATA_PATH) -> dict:
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def _fw_name(data: dict, fw_id: str) -> str:
    for fw in data["frameworks"]:
        if fw["id"] == fw_id:
            return fw["name"]
    return fw_id


def _cat_name(data: dict, fw_id: str, cat_id: str) -> str:
    if cat_id == "unknown":
        return "(no confident mapping)"
    for cat in data["categories"].get(fw_id, []):
        if cat["id"] == cat_id:
            return cat["name"]
    return cat_id


# --------------------------------------------------------------------------- #
# CSV export
# --------------------------------------------------------------------------- #
def render_csv(data: dict) -> str:
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n")
    writer.writerow(
        [
            "from_id",
            "from_name",
            "to_framework",
            "to_id",
            "to_name",
            "relation",
            "source",
            "rationale",
        ]
    )
    for m in data["mappings"]:
        writer.writerow(
            [
                m["from"],
                _cat_name(data, data["meta"]["spine"], m["from"]),
                m["to_framework"],
                m["to"],
                _cat_name(data, m["to_framework"], m["to"]),
                m["relation"],
                m.get("source", ""),
                m.get("rationale", ""),
            ]
        )
    return buf.getvalue()


# --------------------------------------------------------------------------- #
# JSON-LD export (schema.org DefinedTerm graph)
# --------------------------------------------------------------------------- #
def render_jsonld(data: dict) -> str:
    meta = data["meta"]
    graph: list = []

    # One DefinedTermSet per framework, with its terms as DefinedTerm nodes.
    for fw in data["frameworks"]:
        graph.append(
            {
                "@type": "DefinedTermSet",
                "@id": f"framework:{fw['id']}",
                "name": fw["name"],
                "version": fw["version"],
                "url": fw["source"],
            }
        )
        for cat in data["categories"].get(fw["id"], []):
            graph.append(
                {
                    "@type": "DefinedTerm",
                    "@id": f"term:{fw['id']}/{cat['id']}",
                    "termCode": cat["id"],
                    "name": cat["name"],
                    "inDefinedTermSet": f"framework:{fw['id']}",
                    "url": cat["source"],
                }
            )

    # One node per crosswalk edge. relatedLink carries the source; the relation
    # type and rationale are preserved so nothing is lost versus the source file.
    spine = meta["spine"]
    for i, m in enumerate(data["mappings"]):
        node = {
            "@type": "PropertyValue",
            "@id": f"edge:{i}",
            "name": f"{m['from']} -> {m['to_framework']}:{m['to']}",
            "subjectOf": f"term:{spine}/{m['from']}",
            "value": (
                f"term:{m['to_framework']}/{m['to']}"
                if m["to"] != "unknown"
                else "unknown"
            ),
            "additionalType": m["relation"],
            "description": m.get("rationale", ""),
        }
        if m.get("source"):
            node["url"] = m["source"]
        graph.append(node)

    for i, x in enumerate(data.get("official_crosswalks", [])):
        graph.append(
            {
                "@type": "PropertyValue",
                "@id": f"official-crosswalk:{i}",
                "name": f"{x['from_framework']} <-> {x['to_framework']}",
                "subjectOf": f"framework:{x['from_framework']}",
                "value": f"framework:{x['to_framework']}",
                "additionalType": x["relation"],
                "description": x.get("note", ""),
                "url": x["source"],
            }
        )

    doc = {
        "@context": {
            "@vocab": "https://schema.org/",
            "framework": "https://schema.org/DefinedTermSet#",
            "term": "https://schema.org/DefinedTerm#",
            "edge": "https://schema.org/PropertyValue#",
        },
        "name": meta["title"],
        "description": meta["description"],
        "dateModified": meta["snapshot_date"],
        "@graph": graph,
    }
    return json.dumps(doc, indent=2, ensure_ascii=False) + "\n"


# --------------------------------------------------------------------------- #
# YAML export (deterministic emitter; not a parser)
# --------------------------------------------------------------------------- #
def _yaml_scalar(value) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if value is None:
        return "null"
    if isinstance(value, (int, float)):
        return str(value)
    s = str(value)
    # Always quote strings to keep the emitter simple and unambiguous.
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def _yaml_dump(value, indent: int = 0) -> list:
    pad = "  " * indent
    lines: list = []
    if isinstance(value, dict):
        for k, v in value.items():
            if isinstance(v, (dict, list)) and v:
                lines.append(f"{pad}{k}:")
                lines.extend(_yaml_dump(v, indent + 1))
            elif isinstance(v, (dict, list)):
                lines.append(f"{pad}{k}: {'{}' if isinstance(v, dict) else '[]'}")
            else:
                lines.append(f"{pad}{k}: {_yaml_scalar(v)}")
    elif isinstance(value, list):
        for item in value:
            if isinstance(item, dict):
                inner = _yaml_dump(item, indent + 1)
                # Hang the first key on the '-' marker.
                first = inner[0].lstrip()
                lines.append(f"{pad}- {first}")
                lines.extend(inner[1:])
            elif isinstance(item, list):
                lines.append(f"{pad}-")
                lines.extend(_yaml_dump(item, indent + 1))
            else:
                lines.append(f"{pad}- {_yaml_scalar(item)}")
    return lines


def render_yaml(data: dict) -> str:
    header = (
        "# GENERATED FROM data/crosswalk.json BY build.py - DO NOT EDIT BY HAND.\n"
        "# The JSON file is the source of truth; this YAML is a convenience mirror.\n"
    )
    return header + "\n".join(_yaml_dump(data)) + "\n"


# --------------------------------------------------------------------------- #
# README tables
# --------------------------------------------------------------------------- #
def _md(text: str) -> str:
    return str(text).replace("|", "\\|")


def render_readme_block(data: dict) -> str:
    meta = data["meta"]
    spine = meta["spine"]
    frameworks = [fw for fw in data["frameworks"] if fw["id"] != spine]

    lines: list = []
    lines.append(
        f"_Snapshot read on **{meta['snapshot_date']}**. Spine: "
        f"**{_fw_name(data, spine)} ({next(f['version'] for f in data['frameworks'] if f['id'] == spine)})**. "
        "Every cross-framework edge is `interpretive` unless marked otherwise; "
        "`unknown` marks a deliberate gap. See the relation legend below._"
    )
    lines.append("")

    # Legend.
    lines.append("**Relation legend**")
    lines.append("")
    lines.append("| Relation | Meaning |")
    lines.append("| --- | --- |")
    for rid, text in meta["relation_types"].items():
        lines.append(f"| `{rid}` | {_md(text)} |")
    lines.append("")

    # Frameworks table.
    lines.append("### Frameworks in this crosswalk")
    lines.append("")
    lines.append("| Framework | Version | Official source |")
    lines.append("| --- | --- | --- |")
    for fw in data["frameworks"]:
        role = " (spine)" if fw["id"] == spine else ""
        lines.append(
            f"| {_md(fw['name'])}{role} | {_md(fw['version'])} | <{fw['source']}> |"
        )
    lines.append("")

    # Summary matrix: one row per spine category, one column per target
    # framework, listing the target IDs mapped to it.
    lines.append("### Summary matrix")
    lines.append("")
    lines.append(
        "Each cell lists the target IDs this project links to the OWASP LLM entry. "
        "`unknown` means no confident mapping. Full per-edge sources and rationale "
        "follow in the next table."
    )
    lines.append("")
    header = ["OWASP LLM Top 10 (2025)"] + [fw["name"] for fw in frameworks]
    lines.append("| " + " | ".join(header) + " |")
    lines.append("| " + " | ".join(["---"] * len(header)) + " |")

    by_from_fw: dict = {}
    for m in data["mappings"]:
        by_from_fw.setdefault((m["from"], m["to_framework"]), []).append(m)

    for cat in data["categories"][spine]:
        row = [f"**{cat['id']}** {cat['name']}"]
        for fw in frameworks:
            edges = by_from_fw.get((cat["id"], fw["id"]), [])
            if not edges:
                row.append("unknown")
                continue
            ids = ", ".join(
                (e["to"] if e["to"] != "unknown" else "unknown") for e in edges
            )
            row.append(_md(ids))
        lines.append("| " + " | ".join(row) + " |")
    lines.append("")

    # Full edge table with sources.
    lines.append("### Per-edge mappings, relations and sources")
    lines.append("")
    lines.append(
        "Every non-`unknown` edge cites the public source that establishes the "
        "target concept. The relation column states whether the pairing is this "
        "project's interpretation or an official crosswalk."
    )
    lines.append("")
    lines.append(
        "| OWASP LLM | Target framework | Target ID | Target name | Relation | Source | Rationale |"
    )
    lines.append("| --- | --- | --- | --- | --- | --- | --- |")
    for cat in data["categories"][spine]:
        for fw in frameworks:
            for e in by_from_fw.get((cat["id"], fw["id"]), []):
                src = f"<{e['source']}>" if e.get("source") else "—"
                lines.append(
                    "| "
                    + " | ".join(
                        [
                            _md(e["from"]),
                            _md(fw["name"]),
                            _md(e["to"]),
                            _md(_cat_name(data, fw["id"], e["to"])),
                            f"`{e['relation']}`",
                            src,
                            _md(e.get("rationale", "")),
                        ]
                    )
                    + " |"
                )
    lines.append("")

    # Official framework-to-framework crosswalks.
    lines.append("### Official framework-to-framework crosswalks")
    lines.append("")
    lines.append(
        "First-party crosswalks published by a standards body. These are the only "
        "`official` cross-framework links in this repo; every edge above is this "
        "project's interpretation."
    )
    lines.append("")
    lines.append("| From | To | Relation | Source | Note |")
    lines.append("| --- | --- | --- | --- | --- |")
    for x in data.get("official_crosswalks", []):
        lines.append(
            "| "
            + " | ".join(
                [
                    _md(_fw_name(data, x["from_framework"])),
                    _md(_fw_name(data, x["to_framework"])),
                    f"`{x['relation']}`",
                    f"<{x['source']}>",
                    _md(x.get("note", "")),
                ]
            )
            + " |"
        )

    return "\n".join(lines)


def splice(readme_text: str, block: str) -> str:
    if START not in readme_text or END not in readme_text:
        raise SystemExit(
            f"README.md is missing the {START} / {END} markers; cannot render."
        )
    pre = readme_text.split(START)[0]
    post = readme_text.split(END)[1]
    return f"{pre}{START}\n{block}\n{END}{post}"


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #
def _artifacts(data: dict) -> dict:
    with open(README_PATH, "r", encoding="utf-8") as fh:
        readme_current = fh.read()
    return {
        CSV_PATH: (render_csv(data), CSV_PATH),
        JSONLD_PATH: (render_jsonld(data), JSONLD_PATH),
        YAML_PATH: (render_yaml(data), YAML_PATH),
        README_PATH: (splice(readme_current, render_readme_block(data)), README_PATH),
    }


def build(check: bool = False) -> int:
    data = load_data()
    artifacts = _artifacts(data)
    stale: list = []
    for path, (content, _) in artifacts.items():
        existing = None
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as fh:
                existing = fh.read()
        if existing != content:
            stale.append(os.path.relpath(path, ROOT))
            if not check:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(content)
    if check:
        if stale:
            sys.stderr.write(
                "Out of date with data/crosswalk.json: "
                + ", ".join(stale)
                + "\nRun `python build.py` and commit the result.\n"
            )
            return 1
        print("All artifacts are in sync with data/crosswalk.json.")
        return 0
    if stale:
        print("Regenerated: " + ", ".join(stale))
    else:
        print("All artifacts already up to date.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument(
        "--check",
        action="store_true",
        help="Exit non-zero if any generated artifact differs from the data (CI drift guard).",
    )
    args = ap.parse_args()
    return build(check=args.check)


if __name__ == "__main__":
    raise SystemExit(main())
