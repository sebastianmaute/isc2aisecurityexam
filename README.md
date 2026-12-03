# ISC2 AI Security Exam Prep

Unofficial prep kit for the ISC2 AI Security pilot exam: an audio course plus a browser-based trainer with flashcards, a mindmap and a practice quiz.

> **Not affiliated with or endorsed by ISC2.** The practice questions are written for this project from the public exam outline and the sources listed below. They are not ISC2 exam items, and practice scores do not predict an exam result. Exam details: [ISC2 AI Security Certification](https://www.isc2.org/new-ai-certification).

## Contents

| Folder | What it holds |
|---|---|
| `trainer/` | `index.html`: the exam trainer, one self-contained page |
| `mindmap/` | Printable A4 mindmaps of the exam outline (PDF): full and outline-only |
| `podcast/` | The audio course: episode audio files; scripts in `podcast/scripts/` (one Markdown file per episode) |
| `LICENSE` | EUPL-1.2 |

## Exam trainer

Open `trainer/index.html` in a current browser. No install, no build step, no account.

- **Flashcards:** 1,423 cards in 14 decks: the six exam domains, exam facts, and decks for OWASP LLM Top 10, OWASP Agentic Top 10, MITRE ATLAS, NIST (AI RMF, AI 600-1, AI 100-2, draft Cyber AI Profile), CSA (MAESTRO, AI Controls Matrix), the EU AI Act and ISO/IEC 42001.
- **Mindmap:** the six domains and 41 sub-domains of the exam outline.
- **Practice quiz:** 377 scenario questions and 594 recall questions built from the flashcards.
  - Per-question timer measured against the exam pace.
  - All-domain runs follow the outline weights (10/17/19/18/19/17%) for scenario and recall questions.
  - Weak-spot mode repeats missed and unsettled questions and adds new questions from your weakest sub-domains.
  - Statistics report by domain, sub-domain and source deck, with a CSV download.

Progress is stored in your browser (`localStorage`). Use **Export history** and **Import history** to move it to another browser or device. Fonts load from Google Fonts when online; offline, the page uses system fonts.

## Audio course

Seven core episodes walk through the six exam domains; ten bonus episodes go deeper: MITRE ATLAS, NIST AI RMF and the Cyber AI Profile, OWASP examples, CSA MAESTRO and the AI Controls Matrix, MCP and zero trust, privacy law and the EU AI Act, real case files, measuring models and people, supply chain and vendor assurance, and exam technique with a rapid-fire drill. Each episode runs about 7 to 11 minutes and ends with recall questions.

Each episode has its script in `podcast/scripts/` (`01-…` to `07-…` for the core episodes, `bonus-01-…` to `bonus-10-…` for the bonus episodes), so you can read along, correct the text, or regenerate the audio. The scripts are written for text-to-speech: no tables or symbols, acronyms expanded on first use. They contain no pause tags; stop the player when the narrator says "Pause now".

## Sources

The trainer's footer lists every source with links and the date it was retrieved. The main ones are the ISC2 exam outline, OWASP, MITRE ATLAS, NIST, CSA, the EU AI Act and ISO/IEC 42001. Cards marked "general knowledge" and quiz questions marked "Added in review" or "Written for this trainer" are not taken from a cited source; verify them before relying on them. Case-study cards link the primary or first-hand source they were written from, and cards and questions checked against a public source show it under the answer.

Corrections are welcome: open an issue with the question or card, what is wrong, and a source.

## Licence

Copyright © 2026 Sebastian Maute

Except for the third-party material described below, the trainer, the mindmaps, the audio course and the scripts are licensed under the [European Union Public Licence v1.2](https://interoperable-europe.ec.europa.eu/collection/eupl/eupl-text-eupl-12) (`SPDX-License-Identifier: EUPL-1.2`). See `LICENSE`.

### Third-party material: non-commercial use only

Cards and questions based on Cloud Security Alliance publications (MAESTRO, AI Controls Matrix, AI Model Risk Management Framework, MLOps Overview, LLM Threats Taxonomy, AI Organizational Responsibilities, Shadow Access) are not covered by the EUPL. They are © Cloud Security Alliance, summarised to explain the publications under the [CSA terms of use](https://cloudsecurityalliance.org/legal/website-terms-and-conditions), and may be used for non-commercial purposes only; commercial use requires a licence from CSA. In the trainer, each of these cards and questions names CSA as its source.

Names and trademarks of ISC2, OWASP, MITRE, NIST, CSA and other organisations belong to their owners. Material quoted or adapted from other third-party sources remains subject to those sources' own terms.
