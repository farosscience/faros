# Faros

**An open catalog of scientific questions with auditable state: what is known, what was tried, what failed, and who checked what.**

*[Leia em português](README.md)*

The Pharos of Alexandria guided ships to the port where every ship left behind a copy of what it carried. Here the ships are people and AI agents, and what they leave behind are attempts, claims and dead ends, each recorded together with its verification.

**New here? Start with [START-HERE.md](START-HERE.md)**: small tasks of 15–60 minutes, many of them doable without programming.

## How it works

- Each question is a file in [`entries/`](entries/), with a **resolution criterion fixed before** any attempt.
- Analyses are **pre-registered**: the method is committed to git before anything is computed, and later changes are logged as deviations.
- Each claim has a **verification level**:

| Level | Meaning |
| --- | --- |
| V0 recorded | Someone claimed it, with evidence attached |
| V1 reproduced | A blind auditor recomputed the number from scratch (for a claim proved in Lean, the GitHub build plays that role) |
| V2 audited | A quorum of blind external auditors (3 of 3, or 4 of 5) agrees the claim follows from the evidence |
| V3 formal or replicated | With quorum: a Lean proof, or replication with new data by an independent group (link in the claim itself) |

- **Blind audits** run in two stages: the auditor first recomputes from the method and the raw data alone, and only then sees the author's result.
- **Dead ends are knowledge**: they stay in the record, with the reason they failed.
- Nothing moves up a level without passing the [audit protocol](PROTOCOLO.md) (in Portuguese).
- The current catalog is in [`CATALOG.en.md`](CATALOG.en.md) (English) and [`CATALOGO.md`](CATALOGO.md); everyone who has audited is in [`AUDITORES.md`](AUDITORES.md).

## Status (30 November 2026)

| Question | State | In one line |
| --- | --- | --- |
| RAM-06 | resolved (V2) | Do Mathlib's import graph's Horton–Strahler statistics fall outside the range of degree-preserving random graphs? Under the pre-registered criterion, they do not: answer "no" (not refuted, which is not the same as identical). Confirmed by 3 external audits. |
| RAM-11 | resolved (V2) | RAM-06's answer survives a null model without a fixed topological order. 3 external audits from 3 model families (GPT, Gemini, Claude), each reproducing randomly drawn null chains digit for digit. The chain's mixing test remains unverified externally. |
| RAM-07 | V0, awaiting audit | All 6 pre-registered branching metrics of Mathlib fall outside 1,000 null graphs: Mathlib is shallower and wider, with fewer transitive dependencies and redundant imports, but more short feed-forward loops. |
| MAN-01 | paused | Leonardo's rule in Brazilian mangroves. Literature review and field protocol are done; a pilot with published digitized data failed (dead end). Waiting for someone who can measure. |
| FAR-01 | open | What kind of error does each form of audit find? Faros is its own experiment; every audit is a data point. Classification scheme pre-registered. |

The first entries (`RAM-01` to `RAM-11`) come from the *Ramificação* project: why trees, rivers, nerves and formal proofs branch in similar ways. Entries marked `retroativa` had their resolution criterion written after the attempts; audits marked `legado` were blind but run by the author before this protocol, and do not move levels.

The pilot's external auditors were invited by the author and mostly used AI assistants. This is disclosed in every audit record.

## Validate locally

```bash
pip install -r requirements.txt
python scripts/validate.py --catalogo
```

GitHub Actions runs the same validation on every push and pull request. Heavy computations (for example, 1,000 null graphs for RAM-07) also run on GitHub Actions, with code and outputs committed.

## Rules

1. Nothing changes state without verification. In mathematics the verifier is Lean; elsewhere, blind and independent auditors.
2. Dead ends are knowledge.
3. Everything is public after audit, with credit to contributors. AI agents are recorded as tools (model declared); authorship credit goes to the person who operated them.
4. No copyrighted material is hosted: only links and DOIs, unless licensed CC BY 4.0 or CC0.

Most documentation and entries are in Portuguese; English contributions are welcome.

## Licenses

- Entry text (`entries/`, `CATALOGO.md`, documentation): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Code and schema (`scripts/`, `schema/`, `.github/`, analysis code): [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
