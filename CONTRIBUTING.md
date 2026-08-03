# Contributing

This is a small, honesty-first reference. The bar for a change is not "is it
plausible" but "can a reader verify it from a public source."

## The one rule for mappings

Every mapping edge you add or change to `data/crosswalk.json` must:

1. Point `from` at an official OWASP LLM Top 10 (2025) ID and `to` at an ID that
   exists in the target framework's official list in the same file (or the
   literal string `unknown`).
2. Carry a `relation`:
   - `interpretive` — you drew the link yourself from the two definitions. Cite,
     in `source`, a public URL that establishes the **target** concept.
   - `unknown` — no confident mapping. Leave `source` empty and set `to` to
     `unknown`. This is a valid, encouraged contribution: making a gap explicit
     is worth as much as adding a link.
   - `official` — only in `official_crosswalks`, and only when a standards body
     itself publishes the link. Cite the first-party document.
3. Carry a one-sentence `rationale`.

Do **not** invent sources, and do not upgrade an `interpretive` link to
`official` unless a first-party crosswalk actually asserts it.

## Workflow

```bash
# edit data/crosswalk.json, then:
python build.py        # regenerate CSV, JSON-LD, YAML and the README tables
python -m pytest -q    # must pass: schema, sources, official lists, no-drift
git add -A && git commit -s -m "data: <what you changed>"
```

The `-s` flag adds a Developer Certificate of Origin sign-off, which is
required.

CI runs the same `pytest` suite and `python build.py --check`; a pull request
whose README or exports are out of sync with the data will fail.

## Updating a framework list

If a publisher revises an official list (for example a new OWASP release), the
pinned-list tests in `tests/test_crosswalk.py` will fail on purpose. Update both
the data and the pinned expectations in the same commit, and move the
`snapshot_date` in `meta`.
