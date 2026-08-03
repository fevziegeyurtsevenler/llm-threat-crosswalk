"""Validate data/crosswalk.json and the no-drift guarantee.

These tests enforce the honesty contract of the repo:

  * the file is schema-well-formed;
  * every mapping edge points at IDs that exist in the official category lists;
  * every non-"unknown" edge cites a real http(s) source URL;
  * the OWASP spine and agentic lists match the published official lists exactly,
    and other frameworks' IDs match their official ID shapes;
  * relation types are from the allowed vocabulary;
  * README.md and every export are exactly what build.py renders from the data.
"""
from __future__ import annotations

import importlib.util
import os
import re

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _load_build():
    spec = importlib.util.spec_from_file_location(
        "build", os.path.join(ROOT, "build.py")
    )
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


build = _load_build()
DATA = build.load_data()

RELATIONS = {"official", "interpretive", "unknown"}
URL_RE = re.compile(r"^https?://[^\s]+$")

# The official published lists we pin against. If OWASP revises these, the test
# fails loudly and forces a conscious data update rather than silent drift.
OWASP_LLM_2025_IDS = {
    "LLM01:2025", "LLM02:2025", "LLM03:2025", "LLM04:2025", "LLM05:2025",
    "LLM06:2025", "LLM07:2025", "LLM08:2025", "LLM09:2025", "LLM10:2025",
}
OWASP_AGENTIC_2026_IDS = {f"ASI{n:02d}" for n in range(1, 11)}


# --------------------------------------------------------------------------- #
# Schema
# --------------------------------------------------------------------------- #
def test_top_level_keys_present():
    for key in ("meta", "frameworks", "categories", "mappings", "official_crosswalks"):
        assert key in DATA, f"missing top-level key: {key}"


def test_meta_shape():
    meta = DATA["meta"]
    for key in ("title", "snapshot_date", "spine", "description", "relation_types"):
        assert key in meta, f"meta missing {key}"
    assert re.match(r"^\d{4}-\d{2}-\d{2}$", meta["snapshot_date"]), "snapshot_date must be ISO date"
    assert set(meta["relation_types"]) == RELATIONS


def test_frameworks_shape():
    ids = set()
    for fw in DATA["frameworks"]:
        for key in ("id", "name", "version", "source"):
            assert key in fw, f"framework missing {key}: {fw}"
        assert URL_RE.match(fw["source"]), f"framework source not a URL: {fw['source']}"
        assert fw["id"] not in ids, f"duplicate framework id: {fw['id']}"
        ids.add(fw["id"])
    assert DATA["meta"]["spine"] in ids, "spine must be a known framework"


def test_every_framework_has_categories():
    fw_ids = {fw["id"] for fw in DATA["frameworks"]}
    assert set(DATA["categories"]) == fw_ids, "categories keys must match framework ids exactly"


def test_categories_shape_and_unique_ids():
    for fw_id, cats in DATA["categories"].items():
        seen = set()
        for c in cats:
            for key in ("id", "name", "source"):
                assert key in c, f"category missing {key} in {fw_id}: {c}"
            assert URL_RE.match(c["source"]), f"category source not a URL: {c['source']}"
            assert c["id"] not in seen, f"duplicate category id {c['id']} in {fw_id}"
            seen.add(c["id"])


# --------------------------------------------------------------------------- #
# Official-list conformance
# --------------------------------------------------------------------------- #
def test_owasp_llm_ids_match_official_list():
    ids = {c["id"] for c in DATA["categories"]["owasp-llm-2025"]}
    assert ids == OWASP_LLM_2025_IDS


def test_owasp_agentic_ids_match_official_list():
    ids = {c["id"] for c in DATA["categories"]["owasp-agentic-2026"]}
    assert ids == OWASP_AGENTIC_2026_IDS


def test_atlas_ids_have_official_shape():
    for c in DATA["categories"]["mitre-atlas"]:
        assert re.match(r"^AML\.T\d{4}(\.\d{3})?$", c["id"]), f"bad ATLAS id: {c['id']}"


def test_nist_functions_are_the_four_official_functions():
    ids = {c["id"] for c in DATA["categories"]["nist-ai-rmf"]}
    assert ids == {"GOVERN", "MAP", "MEASURE", "MANAGE"}


def test_eu_ai_act_ids_have_official_shape():
    for c in DATA["categories"]["eu-ai-act"]:
        assert re.match(r"^Art\.\d+$", c["id"]), f"bad EU AI Act id: {c['id']}"


def test_iso_42001_ids_have_official_shape():
    for c in DATA["categories"]["iso-42001"]:
        assert re.match(r"^A\.\d+$", c["id"]), f"bad ISO 42001 id: {c['id']}"


# --------------------------------------------------------------------------- #
# Mapping integrity + honesty contract
# --------------------------------------------------------------------------- #
def _cat_ids(fw_id):
    return {c["id"] for c in DATA["categories"][fw_id]}


def test_every_mapping_from_is_a_spine_category():
    spine_ids = _cat_ids(DATA["meta"]["spine"])
    for m in DATA["mappings"]:
        assert m["from"] in spine_ids, f"mapping 'from' not a spine category: {m['from']}"


def test_every_mapping_targets_a_known_framework():
    fw_ids = {fw["id"] for fw in DATA["frameworks"]}
    for m in DATA["mappings"]:
        assert m["to_framework"] in fw_ids, f"unknown to_framework: {m['to_framework']}"
        assert m["to_framework"] != DATA["meta"]["spine"], "spine should not map to itself"


def test_every_mapping_target_id_exists_or_is_unknown():
    for m in DATA["mappings"]:
        if m["to"] == "unknown":
            continue
        valid = _cat_ids(m["to_framework"])
        assert m["to"] in valid, f"target id {m['to']} not in official {m['to_framework']} list"


def test_relation_vocabulary():
    for m in DATA["mappings"]:
        assert m["relation"] in RELATIONS, f"bad relation: {m['relation']}"


def test_non_unknown_edges_have_a_real_source_url():
    for m in DATA["mappings"]:
        if m["relation"] == "unknown":
            assert m.get("source", "") == "", "unknown edges must not fabricate a source"
            assert m["to"] == "unknown", "unknown relation must have to == 'unknown'"
        else:
            src = m.get("source", "")
            assert URL_RE.match(src), f"non-unknown edge missing/invalid source: {m}"


def test_every_edge_has_a_rationale():
    for m in DATA["mappings"]:
        assert m.get("rationale", "").strip(), f"edge without rationale: {m}"


def test_no_official_relation_on_interpretive_edges():
    # The per-edge crosswalk is, by construction, interpretive or unknown only.
    # 'official' links live in official_crosswalks with a first-party source.
    for m in DATA["mappings"]:
        assert m["relation"] in {"interpretive", "unknown"}, (
            "per-edge mappings must be interpretive or unknown; official links "
            "belong in official_crosswalks"
        )


def test_official_crosswalks_are_sourced():
    fw_ids = {fw["id"] for fw in DATA["frameworks"]}
    for x in DATA["official_crosswalks"]:
        assert x["from_framework"] in fw_ids
        assert x["to_framework"] in fw_ids
        assert x["relation"] == "official"
        assert URL_RE.match(x["source"]), f"official crosswalk needs a URL source: {x}"
        assert x.get("note", "").strip(), "official crosswalk needs an explanatory note"


def test_spine_is_fully_covered():
    # Every OWASP LLM entry must appear as a mapping source at least once.
    froms = {m["from"] for m in DATA["mappings"]}
    assert froms == OWASP_LLM_2025_IDS, "every OWASP LLM entry must be mapped"


# --------------------------------------------------------------------------- #
# No-drift: README and exports equal what build.py renders
# --------------------------------------------------------------------------- #
def test_readme_in_sync_with_data():
    assert build.build(check=True) == 0, "README/exports drifted from data; run `python build.py`"


def test_render_functions_are_deterministic():
    a = build.render_csv(DATA)
    b = build.render_csv(DATA)
    assert a == b
    assert build.render_jsonld(DATA) == build.render_jsonld(DATA)


def test_jsonld_is_valid_json():
    import json

    doc = json.loads(build.render_jsonld(DATA))
    assert "@graph" in doc and doc["@graph"], "JSON-LD must have a non-empty @graph"


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
