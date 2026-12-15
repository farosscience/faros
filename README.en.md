# Faros

**An open catalog of scientific questions with auditable state: what is known, what was tried, what failed, and who checked what.**

*[Leia em português](README.md)* · **New here? Start with [START-HERE.md](START-HERE.md)**: small tasks of 15–60 minutes, many of them doable without programming.

The Pharos of Alexandria guided ships to the port where every ship left behind a copy of what it carried. Here the ships are people and AI agents, and what they leave behind are attempts, claims and dead ends, each recorded together with its verification.

Maintained by L. Z. C. ([zuimleo](https://github.com/zuimleo)). Contact, questions and errors found: [open an issue](https://github.com/farosscience/faros/issues/new). The Portuguese texts are the reference.

## How it works

- Each question is a file in [`entries/`](entries/), with a **resolution criterion**. It should be fixed before any attempt; when it was written afterwards, the entry is marked `retroativa` (today, 12 of 13 entries). MAN-01 was withdrawn on 2 December 2026 ([RETIRADAS.md](RETIRADAS.md), in Portuguese).
- New analyses are **pre-registered**: the method is committed to git before anything is computed, and later changes are logged as deviations.
- Each claim has a **verification level**:

| Level | Meaning |
| --- | --- |
| V0 recorded | Someone claimed it, with evidence attached |
| V1 reproduced | A blind auditor recomputed the number from scratch (for a claim proved in Lean: a green build on GitHub plus one valid confirming vote) |
| V2 audited | A quorum of blind auditors (3 of 3, or 4 of 5) agrees the claim follows from the evidence |
| V3 formal or replicated | With quorum: a Lean proof, or replication with new data by an independent group (link in the claim itself) |

- **"Blind"** means: the auditor's AI agent runs without context, in an account that is not the author's, and recomputes the decisive number before seeing the author's result. It does not mean the person operating the agent is unknown to the author: in the pilot, every auditor knows the author. Details in the [protocol](PROTOCOLO.md) (in Portuguese).
- **Dead ends are knowledge**: they stay in the record, with the reason they failed.
- The current catalog is in [`CATALOG.en.md`](CATALOG.en.md) and [`CATALOGO.md`](CATALOGO.md) (full table); auditors are listed in [`AUDITORES.md`](AUDITORES.md). To audit, see [`AUDITAR.md`](AUDITAR.md) (in Portuguese).

## Pilot status (2 December 2026)

No question is resolved. What exists:

- **RAM-06** and **RAM-11** (*Ramificação* project, Mathlib's import graph): answer "no". In RAM-06, A4 is confirmed, at V2 since 10 December 2026, with 3 of 3 blind external votes (the question is still marked open); in RAM-11, V1 with 2 of 3. Audits were by sample (in RAM-11, each auditor redid 3 of the 100 chains). Both were marked resolved until the general review of 1 December 2026, which removed one vote from each (one vote redid the decisive number after seeing the result; the other ran in the author's account). In RAM-11, the mixing criterion was also not met.
- **RAM-07**: the pre-registered test gave "yes" for all 6 metrics (claimed, V0; the null graphs have not yet been recomputed externally).
- **TETO-01** (hit-rate ceiling of an estimate judged in bins, from a temperature-forecasting project): general form compiled in Lean as a lower Lebesgue integral; A5 (formal part, general form) at V1, with 2 of 3 blind readings: it was at V2 from 10/12 to 15/12/2026, when the third vote stopped counting under a new uniform rule on redone attempts, after an external audit (`analises/AUDITORIA-PROJETO-2026-12-15.md`); the question remains open; other claims at V0; A6 (Gaussian case) at V1 since 10/12/2026, with 2 of 3 blind readings (one with the English version of the kit; both with GPT).
- **FAR-01** (what kind of error each form of audit finds) is open.
- **RAM-10** (real rivers versus random networks): paused on 2026-12-03. As written, the literature already answers it (A2); the reformulated version did not get an approved pre-registration after three blind audits.
- **RAM-08** (lemmas versus files in Mathlib): paused on 2026-12-07, before downloading any data. The feasibility calculation showed that the written criterion tends to give "yes" because of the test design, not the structure; what is needed to resume is in the entry.
- **LTS-01** (do Left to Solve's "solved" open problems state what the original problem asked?): pre-registered on 7 Dec 2026, before the draw; no claims yet.
- **PAP-01** (do PaperLib's classical theorems that PaperLib itself marks as an exact match state what the classical theorem says?): pre-registered on 9 Dec 2026, blind-audited, before the draw (drand round 6721886, 12 Dec 2026); no claims yet.
- The others (RAM-01 to RAM-05 and RAM-09) are open.

Audits from 23 November 2026 are `legado`: run by the author with context-free agents, before this protocol; they do not move levels or decide states. The full protocol (random draw of auditors, commit-reveal) has not been applied yet: external auditors were invited by the author, are friends or people close to him, and all used AI assistants (GPT, Gemini or Claude). This is disclosed in every audit record.

## Validate locally

```bash
pip install -r requirements.txt
python scripts/validate.py --catalogo   # then commit CATALOGO.md, CATALOG.en.md and AUDITORES.md
python scripts/test_validate.py
```

GitHub Actions runs the same validation on every push and pull request. Heavy computations (for example, 1,000 null graphs for RAM-07) also run on GitHub Actions, with code and outputs committed.

## Rules

1. Nothing changes state without verification. In mathematics the verifier is Lean; elsewhere, blind and independent auditors.
2. Contributors pay for their own computation.
3. Dead ends are knowledge.
4. Everything is public after audit, with credit to contributors. AI agents are recorded as tools (model declared); authorship credit goes to the person who operated them.
5. Third-party material is hosted only under an open license that allows it (CC BY 4.0, CC0, Apache-2.0 or MIT, with attribution; and, as a declared exception, CC BY-SA 4.0 for the OEIS excerpts in `analises/LTS-01/oeis-trechos/`, each file with an attribution and license header; see [NOTICE](NOTICE)). Everything else enters as a link, DOI and SHA-256: for example, the long transcriptions of classical works in PAP-01 stay out of the repository, with only the reference and the SHA-256.
6. **AI use and conflicts:** the project uses Claude (Anthropic) for almost all technical work, a declared conflict: see [PROTOCOLO, "Uso de IA e conflitos"](PROTOCOLO.md#uso-de-ia-e-conflitos) (in Portuguese). Applying the source rule, replacing items and deviating from a preregistration only count after review by at least one model family other than Claude.

## Licenses

- Text (`entries/`, catalogs, documentation and texts in `analises/`): [CC BY 4.0](LICENSE-docs).
- Code and schema (`scripts/`, `schema/`, `.github/` and code in `analises/`): [Apache-2.0](LICENSE).
- Brand (symbol, logo and images in `marca/`): CC BY 4.0, with no trademark license; see [marca/README.md](marca/README.md).
- Exceptions: the OEIS excerpts in `analises/LTS-01/oeis-trechos/` (and the LTS-01 kits that paste them) are under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), not CC BY 4.0, with attribution in each file's header ([NOTICE](NOTICE)); `analises/RAM-06/grafo.tsv` is derived from Mathlib (Apache-2.0, see `analises/RAM-06/LEIA-grafo.md`); code written by auditors is under whatever license each declares in the file, or, absent a declaration, published only as the audit record.
