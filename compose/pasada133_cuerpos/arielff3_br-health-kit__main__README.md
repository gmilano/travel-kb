# br-health-kit

> Open source infrastructure for Brazilian healthcare data.

[![CI](https://github.com/arielff3/br-health-kit/actions/workflows/ci.yml/badge.svg)](https://github.com/arielff3/br-health-kit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](./LICENSE)
[![Node](https://img.shields.io/badge/node-%3E%3D20-brightgreen.svg)](#requirements)

CID-10, TUSS, SIGTAP, TISS, CNES, FHIR/RNDS and the ANS register of health
plan operators, as typed TypeScript packages that are versioned and traceable
back to the official source.

---

## The problem

Every Brazilian healthtech reimplements the same things: a TISS parser, CID
lookup, TUSS search, downloading a spreadsheet from DATASUS, normalising a
regulatory table. Each company solves it from scratch, and the result is
duplicated effort, inconsistency between systems, and stale data that nobody
notices has aged.

Time spent building healthcare software should go into the product — not into
writing XML parsers and scraping government portals.

**This project does not own the data. It owns how the data is consumed.**
Every source is official and traceable; every dataset carries its origin,
checksum and publication date; and anyone can reproduce a dataset by running
the pipeline.

---

## Install

```bash
npm install @br-health-kit/cid10
# or: pnpm add / yarn add / bun add
```

Each standard is an independent package. Install only what you use.

## Usage

```ts
import { cid10 } from '@br-health-kit/cid10'

cid10.find('J45')
// { kind: 'category', code: 'J45', description: 'Asma',
//   chapter: 10, group: 'J40-J47', hasSubcategories: true, ... }

cid10.search('asma')     // ranked, accent and case insensitive
cid10.isValid('J45.9')   // true  — exists in the dataset
cid10.isValid('J45.7')   // false — well formed, not a real CID-10 code
cid10.childrenOf('J45')  // ['J45.0', 'J45.1', 'J45.8', 'J45.9']
```

Codes accept the shapes they actually take in the wild — `J45.9`, `J459`,
`j45.9`, `J45,9` — because spreadsheets, TISS guides and legacy databases all
use different ones.

### The standards talk to each other

```ts
import { cid10 } from '@br-health-kit/cid10'
import { fhir } from '@br-health-kit/fhir'

const asthma = cid10.find('J45')

fhir.codeableConcept('cid10', asthma.code, asthma.description)
// { coding: [{ system: 'https://rnds-fhir.saude.gov.br/CodeSystem/BRCID10',
//              code: 'J45', display: 'Asma' }], text: 'Asma' }
```

`cid10` knows the codes; `fhir` knows how to say them in FHIR, with the
canonical URI the RNDS publishes.

Runnable examples in [`examples/`](./examples).

---

## Packages

| Package | What it gives you | Source |
| --- | --- | --- |
| [`cid10`](./packages/cid10) | CID-10: 14,530 records, hierarchy, search | DATASUS, 2008 revision |
| [`tuss`](./packages/tuss) | TUSS: 18 tables, 67,884 records, validity periods | ANS, PDA 049 |
| [`sigtap`](./packages/sigtap) | The SUS procedure table, by monthly competence | DATASUS, over FTP |
| [`tiss`](./packages/tiss) | Vocabularies, guide structure and XML | ANS, 14 schema versions |
| [`ans`](./packages/ans) | 1,115 active health plan operators | ANS, open data |
| [`cnes`](./packages/cnes) | Typed client for the establishments API | Ministry of Health |
| [`fhir`](./packages/fhir) | Brazilian terminology and profiles | RNDS, official guide |
| [`core`](./packages/core) | Shared contracts | — |

## Requirements

**Node 20+.** Works in any server-side code, including Next.js Server
Components, route handlers and Remix loaders.

For a client bundle — React, Vue, SPA — every dataset package has a `/web`
entry that takes its data from you:

```ts
import { createCid10 } from '@br-health-kit/cid10/web'

const cid10 = createCid10(await fetch('/data/cid10.json').then((r) => r.json()))
```

The four scenarios are covered in [`docs/browser.md`](./docs/browser.md).

---

## Principles, and how to verify each one

These are not stated values — they are properties you can check.

**Provenance.** Every dataset exposes `metadata` with its source, URL,
publication date, artifact checksum and record count.

```ts
cid10.metadata
// { dataset: 'cid10', version: '2008', source: 'Ministerio da Saude / DATASUS...',
//   checksum: '84f2380...', dataChecksum: 'eedff16...', records: 14530, ... }
```

**Reproducibility.** Generator output is deterministic. Run the pipeline and
compare:

```bash
pnpm dataset:cid10
git diff -- 'packages/cid10/data/*/tables'   # empty
```

CI does this on every build, and distinguishes static sources from live ones.

**Nothing ships without passing the gate.** Every pipeline validates before
generating, and any error-severity issue aborts publication. This has stopped
real publications during development — and in several cases the rule was
wrong rather than the data, with the conclusion recorded.

**Silence is the enemy.** The parser refuses a file whose header does not
describe its rows. The XML writer throws rather than dropping an unknown
field. Source sentinels become `null` instead of plausible numbers. Loaded
tables are frozen, so one consumer cannot corrupt another's data.

**Limits are stated.** Where a guarantee is weaker, the package README says
so. TISS validation is structural, not semantic. CNES results are not
reproducible, because it is an API client. TISS labels are best-effort, at
88% coverage.

---

## Documentation

| Document | For |
| --- | --- |
| [`CONTRIBUTING.md`](./CONTRIBUTING.md) | How to contribute, step by step |
| [`ROADMAP.md`](./ROADMAP.md) | What is implemented, and what is out of scope |
| [`AGENTS.md`](./AGENTS.md) | Instructions for coding agents |
| [`docs/api-conventions.md`](./docs/api-conventions.md) | Conventions shared by all eight packages |
| [`docs/decisions.md`](./docs/decisions.md) | Every non-obvious choice, with the reason |
| [`docs/data-integrity.md`](./docs/data-integrity.md) | The quality gate |
| [`docs/versioning.md`](./docs/versioning.md) | Dataset version ≠ library version |
| [`docs/browser.md`](./docs/browser.md) | React, Next.js and client bundles |
| [`docs/adding-a-dataset.md`](./docs/adding-a-dataset.md) | Contributing a new dataset |
| [`CHANGELOG.md`](./CHANGELOG.md) | Release history |
| [`SECURITY.md`](./SECURITY.md) | Reporting a vulnerability |
| [`CODE_OF_CONDUCT.md`](./CODE_OF_CONDUCT.md) | Code of conduct |
| [`site/README.md`](./site/README.md) | The documentation site, and what it generates |

### Reading it as a site

Everything above, plus a playground that runs these packages in a browser
against the real data, builds as a static site:

```bash
pnpm build                                   # the packages first
pnpm --filter @br-health-kit/site run dev    # http://localhost:4321
```

The pages are generated from the very files listed above, so there is no second
copy of the documentation to drift. Nothing is deployed yet.

---

## Contributing

Contributions are welcome, from a typo fix to a whole new dataset.

Start with [`CONTRIBUTING.md`](./CONTRIBUTING.md). The short version: data
never disappears without saying so, facts asserted in tests are verified
before being asserted, and non-obvious decisions go into `docs/decisions.md`.

```bash
git clone https://github.com/arielff3/br-health-kit
cd br-health-kit
pnpm install
pnpm test
```

To report a bug or request a dataset,
[open an issue](https://github.com/arielff3/br-health-kit/issues).

---

## What this project is not

Said up front so you do not waste time: it is not an electronic health
record, a HIS, a hospital ERP or a telemedicine platform. It is data
infrastructure — those systems can build on it.

The full scope, including what was deliberately left out, is in the
[roadmap](./ROADMAP.md#out-of-scope).

---

## License

Code under [MIT](./LICENSE).

The data in `packages/*/data/` is public data from Brazilian government
bodies, redistributed without content modification, and remains under the
terms of its original sources — declared in the `metadata.json` of each
dataset version.
