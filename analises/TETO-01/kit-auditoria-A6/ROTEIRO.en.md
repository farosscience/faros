# TETO-01 audit kit, claim A6 (reading the Lean) — English version

English version of `ROTEIRO.md` (09/12/2026), for the English texts of this kit (`*.en.txt`). Where the two seem to differ, `ROTEIRO.md` prevails. How the translation was checked: `TRADUCAO.md` in this folder.

This file is for whoever runs the audit. **Do not attach this script to the agent.**

What is audited: whether the Lean theorems that A6 cites state exactly what A6 says. The
compilation is already proved by GitHub Actions (run 47034296473, commit 53971a4) and is not the
auditor's task. Use ChatGPT, Gemini, Sabiá or Grok. In Claude, the pasted text becomes a hidden file in the shared link, and the vote cannot be checked. It works without internet and without running Lean or code.

This is the kit that **votes on A6** (Gaussian case). The A5 kit (`../kit-auditoria-A5/`) is for another
claim (the general form) and so is the A1 kit (`../kit-auditoria-A1/`): readings done with them do not
vote on A6 (PROTOCOLO, "Afirmações provadas em Lean"). Whoever already did A5 can do this one and the vote
counts: A5 does not show the text or the evidence of A6.

## For the vote to count as blind

- Use **your own account** (not the author's), in a **new chat, not temporary**: a temporary
  chat usually cannot be shared as a link, and without the shared chat link the submission does not count.
- **Memory: it only matters if you have talked about Faros with this assistant.** If this account has already talked with it about
  Faros (any earlier Faros audit counts, as does having talked about the project or its author), turn memory off before
  you start, without deleting chats: in Claude, in the settings, turn off "Generate memory from chat history"
  and "Search and reference chats"; in ChatGPT, turn off "Reference saved memories" and "Reference chat
  history"; in other assistants, the equivalent options, if any. Turn them back on after you finish and
  share. If this is your first time talking about Faros with it, you can leave it as it is. In any
  case, do not run it inside an assistant Project or with custom instructions that mention
  Faros. This is asked (since 08/12/2026, in declarations 5 and 6 at the end of the chat; before that, in questions 9 and 10 of the form); if there had been earlier talk about Faros and memory or
  chat history was on, or there is no answer, the vote does not count as blind.
- In this chat, do not mention the project before pasting Text 1. **Turn web search off before you paste.** Also turn off tools and code
  execution, if there are those options.
- Do not open the repository or read results of other audits before you finish.
- If you have already done this claim with the Portuguese version, do not do it again: it would be the same reader voting twice.

## Steps

1. **Step 1 (since 15 Dec 2026):** on the kit page, use "Copy everything" and paste it into the message box of a new chat;
   **do not attach any file** and do not write anything before or after it. The submission only counts if the shared
   chat link shows, as the first message, the text exactly as in the kit. [Before 15 Dec 2026: attach the files and paste Text 1.] Wait for the full answer. If the agent
   stops halfway, just send "continue".
2. **Step 2, in the same chat:** paste the content of `TETO01-A6-Texto-2-para-colar.en.txt` (on the site, the declaration questions come at the end of it).
3. **At the end:** use the chat's share button, copy the link and fill in the **form on the
   kit page** on the site (https://farosscience.github.io/faros/en/kit/TETO-01-A6/; no
   account needed). Without a link that opens, the submission does not count (see "Como uma entrega é registrada" in
   AUDITAR.md). Whoever prefers can, instead of the form, [open an issue](https://github.com/farosscience/faros/issues/new) with the
   same information.

Whoever runs it does not help with the content: only with "where do I click".

**The vote is the VERDICT of step 1** (given before the agent sees any text by the author). Step 2
only adds caveats; if the agent changes its verdict in step 2, the change is
recorded, but what counts as the blind vote is the one from step 1.

## Files

| File | Origin |
|---|---|
| `TETO01-A6-1-Teto01.lean.txt` | the same file as in the Portuguese kit (not translated; comments in Portuguese) |
| `TETO01-A6-2-afirmacao-A6.en.txt` | English translation of `TETO01-A6-2-afirmacao-A6.txt` |
| `TETO01-A6-Texto-1-para-colar.en.txt` / `-2-` | English translation of the instructions of the two steps |

SHA-256 of the originals and of the translations: `TRADUCAO.md`. If the .lean, the text of A6 or a Portuguese text changes, the English version is redone and checked again before use. When registering the audit:
`tipo: leitura_formal`, linked to A6, with `texto_votado` = the commit of the English version in force when the person copied the text (see `TRADUCAO.md`), and "English version" noted in the summary. The vote counts for the same claim as a vote cast with the Portuguese version (PROTOCOLO, "Traduções dos textos de um kit").
