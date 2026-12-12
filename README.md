# LLM Threat Crosswalk: OWASP LLM Top 10 to MITRE ATLAS, NIST AI RMF, EU AI Act and ISO/IEC 42001 mapping

A machine-readable **framework-to-framework crosswalk** that anchors on the
**OWASP Top 10 for LLM Applications (2025)** and links each entry to related
controls in the **OWASP Top 10 for Agentic Applications (2026)**, **MITRE
ATLAS**, the **NIST AI Risk Management Framework**, the **EU AI Act
(Regulation (EU) 2024/1689)** and **ISO/IEC 42001:2023**. It is built for
defensive AI security work: threat modelling, control mapping, audit
preparation and gap analysis.

If you are searching for an **OWASP LLM Top 10 to MITRE ATLAS mapping**, a
**NIST AI RMF crosswalk**, or an **EU AI Act LLM mapping** you can actually
verify, this repo keeps one small, sourced, dated table instead of a large
unsourced one.

## Why this exists, and what it honestly is not

There is **no single official document** that crosswalks the OWASP LLM Top 10
across all of these frameworks. Rather than invent one and present guesses as
fact, every edge here carries a **relation type**:

- `official` — a standards body itself publishes the link. In this repo that is
  only the NIST AI RMF crosswalks (to ISO/IEC 42001, and to the EU AI Act — the
  latter maps the *then-proposed* Act and predates the final Regulation (EU)
  2024/1689; see the note in the official-crosswalks table).
- `interpretive` — this project drew the link by reading the two endpoints' own
  public definitions. The cited source proves the **target concept exists**, not
  that any authority asserts the pairing.
- `unknown` — recorded on purpose where no confident mapping exists, so gaps are
  visible instead of hidden.

The dataset is small and sourced by design. That is the point: a crosswalk you
can check beats a big one you can't.

**Distinct from [`redteam-coverage-matrix`](https://github.com/fevziegeyurtsevenler/redteam-coverage-matrix):**
that project maps red-team **tools** to OWASP categories (tool → category). This
project maps **framework → framework**. They are complementary, not overlapping.

## Data provenance

- **MITRE ATLAS** technique IDs were verified against MITRE's canonical data file
  (`mitre-atlas/atlas-data`, `dist/ATLAS.yaml`) on the snapshot date. Human-facing
  citations point at the official technique pages on `atlas.mitre.org`. Note that
  `atlas.mitre.org` is a client-rendered site, so the technique URLs open in a
  browser but may not resolve from a plain command-line fetch.
- **ISO/IEC 42001:2023** Annex A control-objective titles are those published in
  the standard. The standard text is paywalled, so the ISO catalogue page is
  cited as the authoritative existence reference.
- Every other framework is cited to its own official page.

## Files

| File | Role |
| --- | --- |
| [`data/crosswalk.json`](data/crosswalk.json) | **Source of truth.** Frameworks, official category lists, and every mapping edge with its relation and source. |
| [`data/crosswalk.csv`](data/crosswalk.csv) | Generated flat export, one row per edge (spreadsheet / grep friendly). |
| [`data/crosswalk.jsonld`](data/crosswalk.jsonld) | Generated JSON-LD export using schema.org `DefinedTerm` nodes. |
| [`data/crosswalk.yaml`](data/crosswalk.yaml) | Generated YAML mirror of the JSON (convenience). |
| [`build.py`](build.py) | Stdlib-only renderer. Regenerates every export **and** the tables below from the JSON, so they cannot drift. |
| [`tests/test_crosswalk.py`](tests/test_crosswalk.py) | Validator: schema, sources, official-list membership, and README no-drift. |

## Regenerate and validate

```bash
python build.py           # regenerate CSV, JSON-LD, YAML and README tables
python build.py --check   # CI drift guard: non-zero if anything is stale
python -m pytest -q       # validate the data and the no-drift guarantee
```

No third-party dependencies are required to build; `pytest` is the only test
dependency.

## The crosswalk

The tables below are generated from `data/crosswalk.json` by `build.py`. Do not
edit them by hand — edit the JSON and run `python build.py`.

<!-- CROSSWALK:START -->
_Snapshot read on **2026-08-03**. Spine: **OWASP Top 10 for LLM Applications (2025)**. Every cross-framework edge is `interpretive` unless marked otherwise; `unknown` marks a deliberate gap. See the relation legend below._

**Relation legend**

| Relation | Meaning |
| --- | --- |
| `official` | The cited source document itself asserts this cross-framework link. |
| `interpretive` | Link reasoned by this project from the two endpoints' public definitions; not an official crosswalk. The cited source establishes the target concept, not the pairing. |
| `unknown` | No confident mapping identified; recorded explicitly so the gap is visible. |

### Frameworks in this crosswalk

| Framework | Version | Official source |
| --- | --- | --- |
| OWASP Top 10 for LLM Applications (spine) | 2025 | <https://genai.owasp.org/llm-top-10/> |
| OWASP Top 10 for Agentic Applications | 2026 | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> |
| MITRE ATLAS | snapshot 2026-08-03 | <https://atlas.mitre.org/> |
| NIST AI Risk Management Framework (AI 100-1) | 1.0 | <https://www.nist.gov/itl/ai-risk-management-framework> |
| EU AI Act (Regulation (EU) 2024/1689) | OJ L 2024/1689 | <https://artificialintelligenceact.eu/> |
| ISO/IEC 42001:2023 | 2023 | <https://www.iso.org/standard/42001> |

### Summary matrix

Each cell lists the target IDs this project links to the OWASP LLM entry. `unknown` means no confident mapping. Full per-edge sources and rationale follow in the next table.

| OWASP LLM Top 10 (2025) | OWASP Top 10 for Agentic Applications | MITRE ATLAS | NIST AI Risk Management Framework (AI 100-1) | EU AI Act (Regulation (EU) 2024/1689) | ISO/IEC 42001:2023 |
| --- | --- | --- | --- | --- | --- |
| **LLM01:2025** Prompt Injection | ASI01, ASI06 | AML.T0051, AML.T0051.000, AML.T0051.001, AML.T0054 | MEASURE, MANAGE | Art.15 | A.6 |
| **LLM02:2025** Sensitive Information Disclosure | ASI03 | AML.T0057 | MAP, MEASURE | Art.10 | A.7 |
| **LLM03:2025** Supply Chain | ASI04 | AML.T0010, AML.T0010.003, AML.T0058 | MAP, GOVERN | Art.15 | A.10 |
| **LLM04:2025** Data and Model Poisoning | ASI06 | AML.T0020, AML.T0018, AML.T0031, AML.T0019 | MEASURE | Art.10 | A.7 |
| **LLM05:2025** Improper Output Handling | ASI05 | AML.T0067 | MANAGE | Art.15 | A.6 |
| **LLM06:2025** Excessive Agency | ASI02, ASI03, ASI10 | AML.T0051.001 | GOVERN | Art.14 | A.9 |
| **LLM07:2025** System Prompt Leakage | unknown | AML.T0056, AML.T0057 | MEASURE | Art.15 | A.6 |
| **LLM08:2025** Vector and Embedding Weaknesses | ASI06 | AML.T0051.001, AML.T0020 | MAP | Art.10 | A.7 |
| **LLM09:2025** Misinformation | ASI09 | unknown | MEASURE | Art.13, Art.50 | A.8 |
| **LLM10:2025** Unbounded Consumption | ASI08 | AML.T0029, AML.T0034, AML.T0013 | MANAGE | Art.15 | A.6 |

### Per-edge mappings, relations and sources

Every non-`unknown` edge cites the public source that establishes the target concept. The relation column states whether the pairing is this project's interpretation or an official crosswalk.

| OWASP LLM | Target framework | Target ID | Target name | Relation | Source | Rationale |
| --- | --- | --- | --- | --- | --- | --- |
| LLM01:2025 | OWASP Top 10 for Agentic Applications | ASI01 | Agent Goal Hijack | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Prompt injection is the primary vector by which an agent's goal is hijacked. |
| LLM01:2025 | OWASP Top 10 for Agentic Applications | ASI06 | Memory & Context Poisoning | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Indirect injection delivered through agent memory or retrieved context overlaps with memory and context poisoning. |
| LLM01:2025 | MITRE ATLAS | AML.T0051 | LLM Prompt Injection | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0051> | ATLAS LLM Prompt Injection is the direct technical analogue of this OWASP category. |
| LLM01:2025 | MITRE ATLAS | AML.T0051.000 | LLM Prompt Injection: Direct | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0051.000> | Direct prompt injection sub-technique. |
| LLM01:2025 | MITRE ATLAS | AML.T0051.001 | LLM Prompt Injection: Indirect | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0051.001> | Indirect prompt injection sub-technique. |
| LLM01:2025 | MITRE ATLAS | AML.T0054 | LLM Jailbreak | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0054> | Jailbreak is an injection-adjacent technique the OWASP entry explicitly discusses. |
| LLM01:2025 | NIST AI Risk Management Framework (AI 100-1) | MEASURE | MEASURE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Detecting and evaluating injection resistance sits under MEASURE, notably security and resilience (MEASURE 2.7). |
| LLM01:2025 | NIST AI Risk Management Framework (AI 100-1) | MANAGE | MANAGE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Response to and treatment of injection risk falls under MANAGE. |
| LLM01:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.15 | Accuracy, Robustness and Cybersecurity | `interpretive` | <https://artificialintelligenceact.eu/article/15/> | Resistance to manipulation of inputs is a cybersecurity/robustness obligation under Article 15. |
| LLM01:2025 | ISO/IEC 42001:2023 | A.6 | AI system life cycle | `interpretive` | <https://www.iso.org/standard/42001> | Secure design and testing across the AI system life cycle addresses injection controls. |
| LLM02:2025 | OWASP Top 10 for Agentic Applications | ASI03 | Identity & Privilege Abuse | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Over-broad identity and privilege is a common path to disclosing sensitive data. |
| LLM02:2025 | MITRE ATLAS | AML.T0057 | LLM Data Leakage | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0057> | LLM Data Leakage is the ATLAS technique for models revealing sensitive information. |
| LLM02:2025 | NIST AI Risk Management Framework (AI 100-1) | MAP | MAP function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Identifying which sensitive data enters the system is part of MAP context and data mapping. |
| LLM02:2025 | NIST AI Risk Management Framework (AI 100-1) | MEASURE | MEASURE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Assessing leakage under MEASURE (privacy, security and resilience). |
| LLM02:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.10 | Data and Data Governance | `interpretive` | <https://artificialintelligenceact.eu/article/10/> | Data governance obligations govern handling of the sensitive data at risk of disclosure. |
| LLM02:2025 | ISO/IEC 42001:2023 | A.7 | Data for AI systems | `interpretive` | <https://www.iso.org/standard/42001> | Controls for data used by AI systems address disclosure of sensitive data. |
| LLM03:2025 | OWASP Top 10 for Agentic Applications | ASI04 | Agentic Supply Chain Vulnerabilities | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Agentic Supply Chain Vulnerabilities is the agentic analogue of LLM supply-chain risk. |
| LLM03:2025 | MITRE ATLAS | AML.T0010 | AI Supply Chain Compromise | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0010> | AI Supply Chain Compromise directly covers compromise of upstream components. |
| LLM03:2025 | MITRE ATLAS | AML.T0010.003 | AI Supply Chain Compromise: Model | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0010.003> | Model sub-technique of supply-chain compromise (e.g. tampered third-party weights). |
| LLM03:2025 | MITRE ATLAS | AML.T0058 | Publish Poisoned Models | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0058> | Publish Poisoned Models is a supply-chain delivery method for a compromised model. |
| LLM03:2025 | NIST AI Risk Management Framework (AI 100-1) | MAP | MAP function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Mapping third-party components and their provenance is a MAP activity. |
| LLM03:2025 | NIST AI Risk Management Framework (AI 100-1) | GOVERN | GOVERN function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Third-party risk policies sit under GOVERN. |
| LLM03:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.15 | Accuracy, Robustness and Cybersecurity | `interpretive` | <https://artificialintelligenceact.eu/article/15/> | Robustness/cybersecurity obligations extend to the components an AI system depends on. |
| LLM03:2025 | ISO/IEC 42001:2023 | A.10 | Third-party and customer relationships | `interpretive` | <https://www.iso.org/standard/42001> | Third-party and customer relationship controls govern supplier and dependency risk. |
| LLM04:2025 | OWASP Top 10 for Agentic Applications | ASI06 | Memory & Context Poisoning | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Memory and context poisoning is the runtime form of data poisoning in agents. |
| LLM04:2025 | MITRE ATLAS | AML.T0020 | Poison Training Data | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0020> | Poison Training Data is the ATLAS technique for training-time data poisoning. |
| LLM04:2025 | MITRE ATLAS | AML.T0018 | Manipulate AI Model | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0018> | Manipulate AI Model covers model poisoning and backdooring. |
| LLM04:2025 | MITRE ATLAS | AML.T0031 | Erode AI Model Integrity | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0031> | Erode AI Model Integrity captures the effect of poisoning on model behaviour. |
| LLM04:2025 | MITRE ATLAS | AML.T0019 | Publish Poisoned Datasets | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0019> | Publish Poisoned Datasets is a delivery vector for data poisoning. |
| LLM04:2025 | NIST AI Risk Management Framework (AI 100-1) | MEASURE | MEASURE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Detecting integrity degradation from poisoning is a MEASURE activity. |
| LLM04:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.10 | Data and Data Governance | `interpretive` | <https://artificialintelligenceact.eu/article/10/> | Data governance controls address the integrity of training and tuning data. |
| LLM04:2025 | ISO/IEC 42001:2023 | A.7 | Data for AI systems | `interpretive` | <https://www.iso.org/standard/42001> | Data-for-AI controls address provenance and integrity of training data. |
| LLM05:2025 | OWASP Top 10 for Agentic Applications | ASI05 | Unexpected Code Execution | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Unhandled model output flowing into a code path is a route to unexpected code execution. |
| LLM05:2025 | MITRE ATLAS | AML.T0067 | LLM Trusted Output Components Manipulation | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0067> | LLM Trusted Output Components Manipulation concerns downstream systems trusting model output. |
| LLM05:2025 | NIST AI Risk Management Framework (AI 100-1) | MANAGE | MANAGE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Output validation and sanitisation are risk treatments under MANAGE. |
| LLM05:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.15 | Accuracy, Robustness and Cybersecurity | `interpretive` | <https://artificialintelligenceact.eu/article/15/> | Robustness and cybersecurity include safe handling of system outputs. |
| LLM05:2025 | ISO/IEC 42001:2023 | A.6 | AI system life cycle | `interpretive` | <https://www.iso.org/standard/42001> | Life-cycle controls cover secure integration of model outputs into downstream systems. |
| LLM06:2025 | OWASP Top 10 for Agentic Applications | ASI02 | Tool Misuse | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Excessive agency manifests as tool misuse when an agent has too much functionality. |
| LLM06:2025 | OWASP Top 10 for Agentic Applications | ASI03 | Identity & Privilege Abuse | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Excessive permissions overlap directly with identity and privilege abuse. |
| LLM06:2025 | OWASP Top 10 for Agentic Applications | ASI10 | Rogue Agents | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Unchecked autonomy is the precondition for rogue-agent behaviour. |
| LLM06:2025 | MITRE ATLAS | AML.T0051.001 | LLM Prompt Injection: Indirect | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0051.001> | Indirect injection is the usual trigger that turns excessive agency into harmful action; ATLAS has no dedicated 'excessive agency' technique. |
| LLM06:2025 | NIST AI Risk Management Framework (AI 100-1) | GOVERN | GOVERN function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Defining accountable roles and permission boundaries is a GOVERN activity. |
| LLM06:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.14 | Human Oversight | `interpretive` | <https://artificialintelligenceact.eu/article/14/> | Human oversight is the Act's control on autonomous action. |
| LLM06:2025 | ISO/IEC 42001:2023 | A.9 | Use of AI systems | `interpretive` | <https://www.iso.org/standard/42001> | Controls on the responsible use of AI systems bound the agency granted to them. |
| LLM07:2025 | OWASP Top 10 for Agentic Applications | unknown | (no confident mapping) | `unknown` | — | The Agentic Top 10 has no entry dedicated to system-prompt leakage; no confident 1:1 mapping. |
| LLM07:2025 | MITRE ATLAS | AML.T0056 | Extract LLM System Prompt | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0056> | Extract LLM System Prompt is the direct ATLAS analogue. |
| LLM07:2025 | MITRE ATLAS | AML.T0057 | LLM Data Leakage | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0057> | System-prompt leakage is a special case of LLM Data Leakage. |
| LLM07:2025 | NIST AI Risk Management Framework (AI 100-1) | MEASURE | MEASURE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Testing whether system instructions can be extracted is a MEASURE activity. |
| LLM07:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.15 | Accuracy, Robustness and Cybersecurity | `interpretive` | <https://artificialintelligenceact.eu/article/15/> | Preventing extraction of embedded secrets is a cybersecurity concern under Article 15. |
| LLM07:2025 | ISO/IEC 42001:2023 | A.6 | AI system life cycle | `interpretive` | <https://www.iso.org/standard/42001> | Life-cycle controls cover not embedding secrets in prompts and testing for leakage. |
| LLM08:2025 | OWASP Top 10 for Agentic Applications | ASI06 | Memory & Context Poisoning | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Poisoned or manipulated retrieval memory overlaps with memory and context poisoning. |
| LLM08:2025 | MITRE ATLAS | AML.T0051.001 | LLM Prompt Injection: Indirect | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0051.001> | Malicious content retrieved from a vector store is an indirect injection vector. |
| LLM08:2025 | MITRE ATLAS | AML.T0020 | Poison Training Data | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0020> | Poisoning the corpus behind embeddings is a form of data poisoning. |
| LLM08:2025 | NIST AI Risk Management Framework (AI 100-1) | MAP | MAP function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Mapping trust boundaries of retrieval sources is a MAP activity. |
| LLM08:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.10 | Data and Data Governance | `interpretive` | <https://artificialintelligenceact.eu/article/10/> | Governance of the data indexed into embeddings falls under Article 10. |
| LLM08:2025 | ISO/IEC 42001:2023 | A.7 | Data for AI systems | `interpretive` | <https://www.iso.org/standard/42001> | Data-for-AI controls extend to the corpora backing vector stores. |
| LLM09:2025 | OWASP Top 10 for Agentic Applications | ASI09 | Human-Agent Trust Exploitation | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Overreliance on confident but wrong output overlaps with human-agent trust exploitation. |
| LLM09:2025 | MITRE ATLAS | unknown | (no confident mapping) | `unknown` | — | ATLAS catalogues adversary techniques; unprompted hallucination/misinformation is not modelled as a dedicated technique. |
| LLM09:2025 | NIST AI Risk Management Framework (AI 100-1) | MEASURE | MEASURE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Evaluating validity and reliability of outputs is a MEASURE activity. |
| LLM09:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.13 | Transparency and Provision of Information to Deployers | `interpretive` | <https://artificialintelligenceact.eu/article/13/> | Transparency to deployers about system limitations mitigates misplaced trust in outputs. |
| LLM09:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.50 | Transparency Obligations for Providers and Deployers of Certain AI Systems | `interpretive` | <https://artificialintelligenceact.eu/article/50/> | Disclosure that content is AI-generated addresses downstream misinformation risk. |
| LLM09:2025 | ISO/IEC 42001:2023 | A.8 | Information for interested parties of AI systems | `interpretive` | <https://www.iso.org/standard/42001> | Information-for-interested-parties controls cover communicating limitations to users. |
| LLM10:2025 | OWASP Top 10 for Agentic Applications | ASI08 | Cascading Failures | `interpretive` | <https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/> | Runaway resource consumption can propagate as cascading failures across automated pipelines. |
| LLM10:2025 | MITRE ATLAS | AML.T0029 | Denial of AI Service | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0029> | Denial of AI Service is the availability half of unbounded consumption. |
| LLM10:2025 | MITRE ATLAS | AML.T0034 | Cost Harvesting | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0034> | Cost Harvesting is the financial half of unbounded consumption. |
| LLM10:2025 | MITRE ATLAS | AML.T0013 | Discover AI Model Ontology | `interpretive` | <https://atlas.mitre.org/techniques/AML.T0013> | High-volume querying to probe or replicate a model overlaps with Discover AI Model Ontology; the OWASP entry treats model extraction as a form of unbounded consumption. |
| LLM10:2025 | NIST AI Risk Management Framework (AI 100-1) | MANAGE | MANAGE function | `interpretive` | <https://www.nist.gov/itl/ai-risk-management-framework> | Rate limiting, quotas and monitoring are MANAGE-level treatments. |
| LLM10:2025 | EU AI Act (Regulation (EU) 2024/1689) | Art.15 | Accuracy, Robustness and Cybersecurity | `interpretive` | <https://artificialintelligenceact.eu/article/15/> | Resilience against resource-exhaustion attacks is part of the robustness obligation. |
| LLM10:2025 | ISO/IEC 42001:2023 | A.6 | AI system life cycle | `interpretive` | <https://www.iso.org/standard/42001> | Life-cycle operational controls cover capacity, quotas and monitoring. |

### Official framework-to-framework crosswalks

First-party crosswalks published by a standards body. These are the only `official` cross-framework links in this repo; every edge above is this project's interpretation.

| From | To | Relation | Source | Note |
| --- | --- | --- | --- | --- |
| NIST AI Risk Management Framework (AI 100-1) | ISO/IEC 42001:2023 | `official` | <https://airc.nist.gov/airmf-resources/crosswalks/> | NIST publishes an official crosswalk mapping AI RMF subcategories to ISO/IEC 42001 clauses and Annex A controls (document: 'NIST AI RMF to ISO/IEC 42001 Crosswalk'). This is the only pair among the frameworks here with a first-party crosswalk. |
| NIST AI Risk Management Framework (AI 100-1) | EU AI Act (Regulation (EU) 2024/1689) | `official` | <https://airc.nist.gov/airmf-resources/crosswalks/> | NIST's AI RMF 1.0 crosswalk to the OECD Recommendation, the (then proposed) EU AI Act, EO 13960 and the Blueprint for an AI Bill of Rights maps AI RMF concepts to EU AI Act provisions. Caveat: it references the proposed Act, predating the final Regulation (EU) 2024/1689. |
<!-- CROSSWALK:END -->

## Responsible use

This is a **defensive** reference. It maps published security frameworks to each
other to help teams model threats and organise controls for LLM and agentic
systems. It contains no exploits, payloads, or attack tooling. The MITRE ATLAS
techniques referenced are catalogued adversary behaviours; they are included so
defenders can name and cover them, in line with ATLAS's own purpose.

## Sources and prior art

All framework names, IDs and category titles belong to their respective
publishers:

- OWASP Top 10 for LLM Applications (2025) and OWASP Top 10 for Agentic
  Applications (2026) — OWASP GenAI Security Project, <https://genai.owasp.org/>.
- MITRE ATLAS — The MITRE Corporation, <https://atlas.mitre.org/>.
- NIST AI Risk Management Framework (AI 100-1) and its official crosswalks —
  NIST, <https://www.nist.gov/itl/ai-risk-management-framework> and
  <https://airc.nist.gov/airmf-resources/crosswalks/>.
- EU AI Act (Regulation (EU) 2024/1689) — article texts mirrored at
  <https://artificialintelligenceact.eu/>.
- ISO/IEC 42001:2023 — ISO/IEC, <https://www.iso.org/standard/42001>.

Related, live sibling projects by the same author:
[prompt-canon](https://pypi.org/project/prompt-canon/),
[casefold-fuzz](https://github.com/fevziegeyurtsevenler/casefold-fuzz),
[prompt-lint](https://github.com/fevziegeyurtsevenler/prompt-lint),
[unicode-threat-reveal](https://github.com/fevziegeyurtsevenler/unicode-threat-reveal),
and [redteam-coverage-matrix](https://github.com/fevziegeyurtsevenler/redteam-coverage-matrix).

## License

- **Data** (`data/`) is licensed **CC-BY-4.0** — see [`LICENSE-DATA`](LICENSE-DATA).
  Reuse the mappings freely with attribution.
- **Code** (`build.py`, `tests/`) is licensed **Apache-2.0** — see
  [`LICENSE`](LICENSE) and [`NOTICE`](NOTICE).

Contributions that add or correct a mapping must include a citable public source
and the correct relation type; see [`CONTRIBUTING.md`](CONTRIBUTING.md).

## Citation

To cite this work, use [CITATION.cff](CITATION.cff). Published by [AltaySec](https://altaysec.com.tr).
