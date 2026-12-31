# ISC2 AI Security Exam Prep

Unofficial prep kit for the ISC2 AI Security pilot exam: an audio course plus a browser-based trainer with a study guide, flashcards, a mindmap, a practice quiz and a glossary.

**[Open the trainer in your browser](https://sebastianmaute.github.io/isc2aisecurityexam/)**: free, no account, nothing to install.

- **197 guide lessons**, each with a short test
- **1,725 flashcards** in 14 decks
- **571 scenario questions** and a full 3-hour mock exam
- **Audio course** with 17 episodes, and a study guide series with 41

> **Not affiliated with or endorsed by ISC2.** The practice questions are written for this project from the public exam outline and the sources listed below. They are not ISC2 exam items, and practice scores do not predict an exam result. Exam details: [ISC2 AI Security Certification](https://www.isc2.org/new-ai-certification).

**From the same author:** [Notes on Leadership & AI](https://sebastianmaute.substack.com), a free newsletter and podcast on AI agents, identity, security and leading teams. The question it keeps returning to: when an AI agent acts, who answers for it?

## Exam trainer

Use it [online](https://sebastianmaute.github.io/isc2aisecurityexam/), or download [`trainer/index.html`](trainer/index.html) and open it in a current browser. You don't need to clone the repository, which is large (about 1.6 GB) because of the audio. Current version: v41 (31 December 2026), shown next to the title.

- **Guide:** 197 lessons, one per topic of the exam outline, grouped by domain and sub-domain. Each shows key points to remember, common traps and the exam angle. **Test this lesson** asks 10 questions per lesson (1,970 in total) and explains every option; 8/10 or more marks the lesson as mastered, and you can also tick a lesson yourself. Progress shows overall, per domain and per sub-domain. Lesson scores are kept apart from the quiz statistics. **Read aloud** plays the recorded narration of a lesson, online and in a local copy of the `trainer` folder; you can pause it and let it continue with the next lesson. Without a recording, or if you switch it off under **Voice settings**, your browser's voice reads the text. If you downloaded only the page, click **Load recorded voice** and choose the `trainer/guide-narration` folder. Choosing the whole `trainer` folder loads the flashcard clips as well. The guide is adapted from a third-party guide and **licensed CC BY-NC-SA 4.0, not EUPL**; the source states that it was written with AI help and not fully reviewed by a person.
- **Flashcards:** 1,725 cards in 14 decks: the six exam domains, exam facts, and decks for OWASP LLM Top 10, OWASP Agentic Top 10, MITRE ATLAS, NIST (AI RMF, AI 600-1, AI 100-2, draft Cyber AI Profile), CSA (MAESTRO, AI Controls Matrix), the EU AI Act and ISO/IEC 42001. Auto-play steps through the cards on its own, and Read aloud speaks each question and answer with your browser's built-in voices; no audio is sent to a service. For a recorded voice instead, click **Load recorded voice** and choose the `trainer/narration_norm` folder: each card then plays its question and answer clip from your device at the chosen speed, and cards without a clip fall back to the browser voice.
- **Abbreviations:** in the guide and on the flashcards, abbreviations such as DP-SGD have a dotted underline. Hover over one, or tap it on a touch screen, to see its full name and a one-sentence description. In a lesson test the boxes appear once you have checked your answer.
- **Glossary:** more than 450 abbreviations and 313 terms from A to Z, with a search. Capitals, hyphens, accents, plurals and the common differences between British and American spelling make no difference, so `dpsgd` finds DP-SGD. Each term shows the answer of the flashcard that explains it, and a link opens that card.
- **Mindmap:** the six domains and 41 sub-domains of the exam outline. Click a topic to open its guide lesson. The branches for OWASP, MITRE ATLAS, NIST, CSA and the EU AI Act open the flashcard that explains the topic.
- **Practice quiz:** 571 scenario questions that ask for the BEST, MOST suitable, FIRST or WORST option, and 957 recall questions built from the flashcards. Select an option, change it if you like, then submit it. Scenario questions then explain every option: why the right one is right and why each of the others is wrong. Recall questions check facts and terms; after you answer you see the full card and which question each wrong option belongs to. Scenario is the default; choose Recall or Mixed for the others.
  - Full mock exam: 160 scenario questions drawn by the outline weights, a 3-hour clock, no feedback and no going back until the end, then a review of the questions you missed.
  - Case files: four cases at one fictional company, four linked questions each, asked in order.
  - Per-question timer measured against the exam pace.
  - All-domain runs follow the outline weights (10/17/19/18/19/17%) for scenario and recall questions.
  - New-only mode asks only questions you have never answered in the quiz.
  - Weak-spot mode repeats missed and unsettled questions and adds new questions from your weakest sub-domains.
  - Statistics report by domain, sub-domain and source deck, with a CSV download.
  - Recall questions draw their wrong options from other cards, preferring the same domain and the same question form (Why, What, How). Cards whose answers would also fit the question are kept apart, so a recall question should not offer a second defensible answer.

<details>
<summary>Keyboard shortcuts</summary>

- **Keyboard:** the study loop works without a mouse; the keys are shown under each card and question.
  - Guide: `←` `→` previous and next lesson, `T` tests the lesson, `R` read aloud; in a test `A`–`D` or `1`–`4` select, `Enter` checks and moves on, `←` looks back, `Esc` leaves the result.
  - Cards: `Space` flips, `←` `→` move, `1` again, `2` got it, `T` tests the card's sub-domain or source deck, `/` searches, `Esc` leaves the search, `A` auto-play, `R` read aloud.
  - Quiz: `A`–`D` or `1`–`4` select an answer, `Enter` submits it and moves on, `←` `→` look back at answered questions (not in the mock exam), `Esc` leaves the results.
  - Glossary: `/` searches, `Esc` clears the search.

</details>

Progress is stored in your browser (`localStorage`). Use **Export history** and **Import history** on the Quiz tab to move your quiz history and guide progress to another browser or device; flashcard progress is not included. Fonts load from Google Fonts when online; offline, the page uses system fonts. The online version always uses system fonts, so it sends nothing to Google. It includes the recorded guide lessons but not the flashcard clips; download `trainer/narration_norm` to use those there.

## Audio course

Seven core episodes walk through the six exam domains; ten bonus episodes go deeper: MITRE ATLAS, NIST AI RMF and the Cyber AI Profile, OWASP examples, CSA MAESTRO and the AI Controls Matrix, MCP and zero trust, privacy law and the EU AI Act, real case files, measuring models and people, supply chain and vendor assurance, and exam technique with a rapid-fire drill. Each episode runs about 6 to 11 minutes and ends with recall questions.

Each episode has its script in `podcast/scripts/` (`01-…` to `07-…` for the core episodes, `bonus-01-…` to `bonus-10-…` for the bonus episodes), so you can read along, correct the text, or regenerate the audio. The scripts are written for text-to-speech: no tables or symbols, acronyms expanded on first use. They contain no pause tags; stop the player when the narrator says "Pause now". The scripts predate trainer versions v22 to v26, so material added to the trainer since then (extra Domain 4 to 6 topics and the Domain 6 additions) is not yet in the audio course.

### Study guide series

`podcast/study-guide/` holds a second series, adapted from the lessons of "ISC2 AI Security — Domain Study Guide", a separate unofficial guide. It has one episode per sub-domain of the exam outline, about 20 to 40 minutes each, read by a male and a female narrator who alternate by task. All 41 sub-domains are done. The series has its own licence (CC BY-NC-SA 4.0) and its own README with the tools to extract, script and render episodes.

## Folders

| Folder | What it holds |
|---|---|
| `trainer/` | `index.html`: the exam trainer, one self-contained page. `narration_norm/`: optional recorded voice for the flashcards (3,450 Ogg clips, one per question and answer side, in one folder per deck). `guide-narration/`: spoken versions of the guide lessons with their scripts, **CC BY-NC-SA 4.0, not EUPL** |
| `mindmap/` | Printable A4 mindmaps of the exam outline (PDF): full and outline-only |
| `podcast/` | The audio course: scripts in `podcast/scripts/` (one Markdown file per episode); generated episode audio goes in `podcast/` |
| `podcast/study-guide/` | A second audio series, adapted from a separate study guide: one episode per sub-domain, two narrators. **Licensed CC BY-NC-SA 4.0, not EUPL**; see its `README.md` and `LICENSE.md` |
| `LICENSE` | EUPL-1.2 |

## Quality review

The question bank has been through two full reviews (3 and 6 December 2026) against the exam outline and the cited sources. All findings from both reviews are fixed. A review register outside this repository records each finding, its evidence and the fix.

Still open:

- The 197 guide lessons and 1,970 lesson questions (v35) come from a source that is not fully reviewed by a person. For this trainer they were screened by keyword for exam claims, outdated EU AI Act passages and conduct issues; Claude (an AI) then read all 1,970 questions one by one and corrected the errors it found. This was not a check of every statement against its official source, and a review by a human expert is still open.
- The abbreviation boxes (v37) were written by Claude (an AI) from general knowledge and were not checked one by one against a primary source.
- Items marked "Written for this trainer" (about 430 added in trainer versions v20 to v24, and 25 in v33) were checked by their author only; an independent review is pending.
- Four points need a subject-matter expert: signed version attestations from hosted-model vendors, the intended meaning of "endpoint isolation", the wording on over-privileged agents, and the legal items against the current GDPR and EU AI Act texts.
- Dates and versions that change: EU AI Act application dates after the Digital Omnibus, the draft NIST Cyber AI Profile (IR 8596), and the OWASP and MITRE ATLAS releases.

## Sources

The trainer's footer lists every source with links and the date it was retrieved. The main ones are the ISC2 exam outline, OWASP, MITRE ATLAS, NIST, CSA, the EU AI Act and ISO/IEC 42001. Cards marked "general knowledge" and quiz questions marked "Added in review" or "Written for this trainer" are not taken from a cited source; verify them before relying on them. Case-study cards link the primary or first-hand source they were written from, and cards and questions checked against a public source show it under the answer.

Corrections are welcome: open an issue with the question or card, what is wrong, and a source.

## Licence

Copyright © 2026 Sebastian Maute

Except for the third-party material described below, the guide section of the trainer and the folders `podcast/study-guide/` and `trainer/guide-narration/`, the trainer, the mindmaps, the audio course and the scripts are licensed under the [European Union Public Licence v1.2](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12) (`SPDX-License-Identifier: EUPL-1.2`). See `LICENSE`.

### Third-party material: non-commercial use only

Cards and questions based on Cloud Security Alliance publications (MAESTRO, AI Controls Matrix, AI Model Risk Management Framework, MLOps Overview, LLM Threats Taxonomy, AI Organizational Responsibilities, Shadow Access) are not covered by the EUPL. They are © Cloud Security Alliance, summarised to explain the publications under the [CSA terms of use](https://cloudsecurityalliance.org/legal/website-terms-and-conditions), and may be used for non-commercial purposes only; commercial use requires a licence from CSA. In the trainer, each of these cards and questions names CSA as its source.

### Study guide series: CC BY-NC-SA 4.0

Everything in `podcast/study-guide/` is adapted from a study guide licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) and is shared under that licence, for non-commercial use only. The EUPL does not apply to that folder. See `podcast/study-guide/LICENSE.md`.

The same licence applies to the guide section of the trainer: the lessons and lesson questions in the `guidedata` and `guidequiz` blocks of `trainer/index.html`. They are adapted from "ISC2 AI Security — Domain Study Guide", an unofficial guide that names no author. Changes: only the key points, traps, exam angle and test questions of each lesson were taken over; the exam angle texts were rewritten and other passages edited to make no claims about the exam; EU AI Act passages were updated to the 2026 amendment (Regulation (EU) 2026/1744).

### Guide narration: CC BY-NC-SA 4.0

`trainer/guide-narration/` holds spoken versions of the guide lessons: scripts, recordings, pronunciation rules and the render tool. They are adapted from the same guide and shared under the same licence, for non-commercial use only. The EUPL does not apply to that folder. See `trainer/guide-narration/LICENSE.md`.

Names and trademarks of ISC2, OWASP, MITRE, NIST, CSA and other organisations belong to their owners. Material quoted or adapted from other third-party sources remains subject to those sources' own terms.
