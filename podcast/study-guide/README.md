# Study guide audio series

An audio series made from the lessons of "ISC2 AI Security — Domain Study Guide", a separate, unofficial study guide published under CC BY-NC-SA 4.0. There is one episode per sub-domain of the exam outline, narrated by two voices that take turns by task.

> **Different licence from the rest of this repository.** Everything in this folder is licensed under [CC BY-NC-SA 4.0](LICENSE.md), for non-commercial use only. The EUPL-1.2 that covers the rest of the repository does not apply here.

## Contents

| Path | What it holds |
|---|---|
| `Study guide <id> <title>.mp3` | Finished episodes (44.1 kHz mono, 128 kbps, −16 LUFS) |
| `scripts/` | One Markdown script per episode, written for text-to-speech |
| `tools/extract.py` | Pulls one sub-domain's lessons out of the guide's HTML as notes for writing a script |
| `tools/render.py` | Renders a script to MP3 with VoiceStudio, one voice per section |
| `tools/queue.py` | Renders every script that has no MP3 yet, one after another, in sub-domain order |

## Episodes

| Sub-domain | Episode | Length |
|---|---|---|
| 1.1 | AI concepts and security fundamentals | about 31 min |
| 1.2 | Generative AI and modern architectures | about 49 min |
| 1.3 | AI limitations and performance | about 30 min |
| 1.4 | Data management and privacy in AI | about 33 min |
| 1.5 | AI security fundamentals and threats | about 27 min |
| 1.6 | AI controls, safeguards and principles | about 29 min |
| 1.7 | AI solutions and use cases | about 22 min |
| 2.1 | AI governance, frameworks and policies | about 35 min |
| 2.2 | Responsible AI principles and ethics | about 28 min |
| 2.3 | AI risk management and assessments | about 33 min |
| 2.4 | Data privacy, protection and intellectual property rights | about 37 min |
| 2.5 | Third-party and AI supply chain risks | about 32 min |
| 2.6 | Accountability, human oversight and auditing | about 40 min |
| 2.7 | AI security education and awareness | about 18 min |
| 3.1 | AI data governance, lineage and accountability | about 36 min |
| 3.2 | Data privacy and compliance controls | about 30 min |
| 3.3 | Securing AI training data and datasets | about 29 min |
| 3.4 | Cryptographic and data protection solutions | about 39 min |
| 3.5 | AI model lifecycle and security governance | about 37 min |
| 3.6 | Model confidentiality, integrity and availability | about 31 min |
| 3.7 | AI data and model supply chain risks | about 19 min |
| 4.1 | AI architecture and secure design principles | about 34 min |
| 4.2 | Secure AI infrastructure and platforms | about 29 min |
| 4.3 | Secure data and model deployment pipelines | about 31 min |
| 4.4 | AI guardrails and controls | about 27 min |
| 4.5 | AI identification and authentication strategies | about 30 min |
| 4.6 | AI authorisation and access controls | about 22 min |
| 4.7 | Identity lifecycle and auditing | about 21 min |
| 5.1 | AI security operations foundations and operational readiness | about 30 min |
| 5.2 | Monitoring, logging and collecting AI security telemetry | about 32 min |
| 5.3 | Detecting runtime threats, misuse and compromises | about 26 min |
| 5.4 | Managing AI vulnerabilities and asset posture | about 29 min |
| 5.5 | Responding to and containing AI security incidents | about 31 min |
| 5.6 | Investigating, eradicating and performing forensics on AI incidents | about 30 min |
| 5.7 | Recovery, business continuity and post-incident reviews | about 30 min |
| 6.1 | AI threat modelling and intelligence | about 34 min |
| 6.2 | The secure AI development lifecycle and change management | about 25 min |
| 6.3 | Securing the AI supply chain, procurement and provenance | about 27 min |
| 6.4 | AI security testing and red teaming | about 27 min |
| 6.5 | Evaluating, validating and reporting assessment findings | about 31 min |
| 6.6 | Defining, implementing and validating mitigations | about 32 min |

All sub-domains are not done yet.

Each episode has an intro, then each task of the sub-domain in turn (core ideas, the bridge from the CISSP, a worked example and common misconceptions), and closes with a recap. There are no recall questions. The male narrator reads the intro and task one, then the voices alternate by task.

## Making an episode

Needs Python 3, ffmpeg, and [VoiceStudio](https://voicestudio.sh) running locally with the two saved voices "AI Security Narrator (male, British) v2" and "(female, British) v2". The voice IDs are set in `tools/render.py`.

1. Extract the source lessons: `python -I tools/extract.py <guide.html> 1.2 notes.md`
2. Write `scripts/<id>-<title>.md` from the notes. Make no claims about the exam itself (what it asks, expects or rewards, or what the best answer is): nobody outside ISC2 knows its items. Write for listening: expand acronyms the first time they appear, say numbers in words, and turn lists into sentences. Each `##` heading starts a section, is spoken as a title, and switches the voice; a heading named "Recap" is not spoken. Text after a line with `---` is not read.
3. Render: `python -I tools/render.py scripts/<id>-<title>.md "Study guide <id> <title>.mp3" <work folder>`. Clips are cached in the work folder by voice and text, so after an edit only the changed paragraphs are rendered again.
4. Or render all pending scripts in a row: `python -I tools/queue.py <work root>`. It names each MP3 after the script's title line, and keeps watching for new scripts until nothing has been left to render for 30 minutes.

## Accuracy

The source guide says its lessons were written with the help of AI and not fully reviewed by a human. The scripts are adapted from it and have not been reviewed by a subject-matter expert either. Check facts against the official sources before relying on them. Unofficial; not affiliated with or endorsed by ISC2.
