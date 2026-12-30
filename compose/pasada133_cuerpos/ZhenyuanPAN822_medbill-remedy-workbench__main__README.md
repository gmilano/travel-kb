# Medical-Bill Remedy Workbench

English | [中文](README.zh-CN.md)

> **Drop your medical bill. Find errors. Draft the appeal letter. All on your machine.**

An open-source local-first workbench that reads your US medical bill (and optionally your EOB), reconciles them line by line, classifies findings against the federal CMS billing-error taxonomy, applies federal No Surprises Act rules + 5-state-NSA logic, and drafts a regulation-cited appeal letter you can review and send — with deadlines tracked.

- 🔍 **Reads** the bill + EOB (paste text, or upload PDF/image with optional OCR).
- 🩺 **Finds errors** mapped to CMS classes — duplicate billing, amount mismatches, upcoding candidates, services-not-provided candidates, surprise balance bills.
- ⚖️ **Applies regulation** — federal No Surprises Act decision tree + state-NSA overlays (NY, CA, TX, FL, NJ).
- ✍️ **Drafts the letter** — fact-extracted, regulation-cited, ready to review and send.
- ⏰ **Tracks deadlines** — insurer 180-day, NSA-IDR 30-day, exportable to .ics.
- 🏠 **Local-first** — your data does not leave your machine by default.

> *Drafting aid — not legal advice. For complex situations consider consulting a patient advocate or healthcare attorney.*

## Quick Start

```bash
git clone <this-repo>
cd repo
pip install -e .
python -m app
# open http://localhost:8025
```

Or run the CLI:

```bash
python -m app.cli \
  --bill fixtures/F01_nsa_emergency_bill.txt \
  --eob fixtures/F01_nsa_emergency_eob.txt \
  --state NY --emergency yes --in-network yes --oon-provider yes \
  --letter ./letter.txt
```

Then run the smoke test on all 13 fixtures:

```bash
python scripts/smoke_test.py
# All 13 fixtures pass.
```

## Problem

Most US adults have received a medical bill that didn't look right — a surprise out-of-network charge, a duplicate item, an amount higher than what their EOB says they owe. The Kaiser Family Foundation estimates the federal No Surprises Act prevents about 10 million surprise bills per year — and that's only the protected slice. The full pool of disputable bills is larger.

But the dispute path is fragmented across 3+ entities (insurer, provider, state insurance office, federal NSA-IDR), each with its own deadline and format. Most patients either pay it, ignore it, or hire a paid advocate who takes a percentage of any savings. There is no good free DIY tool that handles the full pipeline.

## Why existing approaches are not enough

- **Paid bill-negotiation services** (Goodbill, Resolve) take a percentage of savings and target negotiation, not formal billing-error appeal.
- **CMS / KFF resource pages** explain the rules but do not draft anything for you.
- **Generic LLMs** can attempt a letter but have no rules engine, no NSA decision tree, no bill-vs-EOB reconciliation, and no regulation citations grounded in your specific bill.
- **Patient advocates** are humans charging $100–500 per case.

This project is the open-source middle path: rules + reconciliation + regulation citations + drafting, all local.

## What this project does

```text
Bill (paste/PDF/image)            ┐
EOB (optional)                    ├─→  Parser → LineItems with confidence
Context (state, ER, in-network)   ┘
                                       ↓
                           Bill ↔ EOB Reconciliation
                                       ↓
                           CMS Taxonomy Rules Engine
                                       ↓
                  No Surprises Act Decision Tree + State Overlay
                                       ↓
                Findings + NSA verdict + Deadline timeline
                                       ↓
              Fact-extracted, Regulation-cited Appeal Letter
```

## Key Features

- **Bill ↔ EOB reconciliation** (not just regex matching).
- **Closed-taxonomy rules engine** (duplicate, amount mismatch, upcoding candidate, service-not-provided candidate, balance bill candidate, missing EOB).
- **No Surprises Act decision tree** with citations (45 CFR § 149.110, § 149.120, § 149.510, ERISA § 2560.503-1).
- **5-state-NSA overlays** with citations (NY, CA, TX, FL, NJ); other states get a clear "see your state insurance department" prompt.
- **Confidence labels** on every finding (HIGH / MEDIUM / LOW) — never confident output from missing data.
- **Deadline timeline** with .ics calendar export.
- **Optional LLM polish** via NVIDIA NIM (or any OpenAI-compatible API) — mock by default; never sends raw PII.
- **CLI + JSON export** for power users / advocates.

## Demo / Screenshots

The Review page shows three panels side by side:

1. Reconciliation table — bill ↔ EOB with paired / mismatched / duplicate / missing rows.
2. Findings panel — severity badge + confidence dot + regulation citation per finding.
3. NSA verdict + state law + deadline timeline.

(Screenshots will be added before public launch.)

## Quick Start (full)

Requirements: Python 3.10+, pip.

```bash
pip install -e .                    # core
pip install -e ".[ocr]"             # optional OCR (Tesseract must be installed system-wide)
pip install -e ".[nim]"             # optional LLM polish via NIM
pip install -e ".[test]"            # for tests
python -m app                       # web app on localhost:8025
python -m unittest discover -s tests
python scripts/smoke_test.py
```

## Example Input / Output

```bash
$ python -m app.cli --bill fixtures/F01_nsa_emergency_bill.txt \
                    --eob fixtures/F01_nsa_emergency_eob.txt \
                    --state NY --emergency yes \
                    --in-network yes --oon-provider yes
```

Produces JSON with:

- 4 parsed bill line items + 4 parsed EOB items
- Reconciliation: 3 amount-mismatch + 1 matched
- Findings: amount_mismatch (×3) + surprise_balance_bill_candidate
- NSA verdict: protected (federal NSA emergency rules; 45 CFR § 149.110)
- State overlay: NY surprise-billing notes
- Deadlines: insurer 180-day, NSA-IDR 30-day, NY state window
- Letter: fact-extracted, regulation-cited, ready to review

## Use Cases

- **UC1 — Surprise OON ER bill** (NSA-IDR path)
- **UC2 — Duplicate billing**
- **UC3 — Service not provided**
- **UC4 — Upcoded procedure** (CPT mismatch)
- **UC5 — Bill / EOB amount mismatch**
- **UC6 — No EOB available** (degraded mode → "request EOB" letter)
- **UC7 — Caregiver multi-case** (in-session tabs + JSON export/import)

## How It Works

The mechanism is a deterministic pipeline of small modules:

| Module | What it does |
|---|---|
| `parser.py` | Heuristic regex parser → `LineItem` objects with confidence |
| `reconciler.py` | Pairs bill ↔ EOB lines on (date ± 1 day, CPT or fuzzy desc, ±10% amount) |
| `classifier.py` | Rules engine over CMS error taxonomy → `Finding` objects |
| `nsa.py` | Federal NSA decision tree → protected / unprotected / determination-needed |
| `state_overlay.py` | NY/CA/TX/FL/NJ overlays |
| `letter.py` | Template-driven letter assembly with regulation citations |
| `deadlines.py` | Insurer 180-day + NSA 30-day + state windows |
| `nim.py` | Optional LLM polish (mock-first, fail-soft) |

## Project Structure

```
app/                FastAPI + Jinja web app + CLI + pipeline
data/               (reserved for YAML rule data; rules currently in code)
fixtures/           13 realistic + edge + complex + no-issue bill/EOB fixtures
tests/              Unit + integration tests
scripts/            smoke_test.py — runs the full pipeline on all fixtures
```

## Roadmap

- All-50-state-NSA coverage (community PRs welcome).
- Direct insurer-portal e-filing (out of scope until secure architecture is settled).
- Spanish-language bills.
- Persistent server-side case storage with end-to-end encryption.
- Mobile-camera capture on top of file upload.
- HSA / FSA reimbursement assistance.
- Hospital chargemaster comparison.
- Non-developer install path (Replit template, Docker image, or hosted instance with end-to-end encryption).

## Limitations

- **Drafting aid, not legal advice.** Every output is labeled. Consult a patient advocate or attorney for complex cases.
- **US-only V1.** Federal NSA + 5 states; other states get general guidance.
- **OCR is enhancement-only.** Paste-text is the V1 default; OCR is best-effort and fails gracefully.
- **Rules current as of 2026-05.** Regulatory text changes; verify before relying on this for high-stakes decisions.
- **Fixtures are synthesized.** All sample bills/EOBs use `EXAMPLE_PATIENT` and fake IDs.
- **Insurer-portal integrations are roadmap.** V1 expects you to copy/paste or upload your bill and EOB.
- **No medical-record review.** Upcoding and services-not-provided are flagged as *candidates* requiring human review.

## License

MIT — see [LICENSE](LICENSE).

This project is a drafting aid and is not legal advice. The information and generated documents are based on publicly available regulations and are not a substitute for professional legal or healthcare-billing counsel.

---

**Helpful resources** (independent of this project):
- [CMS Medical Bill Rights](https://www.cms.gov/medical-bill-rights)
- [KFF Surprise Billing Resources](https://www.kff.org/health-costs/)
- Patient Rights Advocate · Patient Advocate Foundation
- Your state insurance department's consumer-assistance hotline
- CMS No Surprises Help Desk: 1-800-985-3059
