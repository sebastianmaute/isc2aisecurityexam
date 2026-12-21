# Guide narration

Spoken scripts for the Guide section of the trainer: one narration for each of the 197 lessons, in one file per exam domain (`domain-1.md` to `domain-6.md`). Each `##` heading starts with the lesson id used in the trainer, such as `1.1.1`.

Each narration covers what the lesson shows on screen (key points, common traps and the practical angle) as continuous text. The scripts are written for text-to-speech: no tables, lists or symbols, and numbers mostly in words. They make no claims about the exam and contain no recall questions. OWASP Top 10 for LLM applications: the scripts use the 2025 edition unless they say otherwise, and mention the 2026 edition where it differs.

## Files

| File | Content |
|---|---|
| `domain-1.md` to `domain-6.md` | the scripts |
| `pronunciation.json` | respelling rules for terms the voices misread |
| `render.py` | records the scripts and checks each paragraph |
| `audio/` | one Ogg Opus file per lesson, and `manifest.json` with what each was made from and which paragraphs still need a listen |

## Recording

You need VoiceStudio running on this computer, Python 3 and ffmpeg. The two voice ids at the top of `render.py` exist only in the original installation; replace them with your own.

1. Import `pronunciation.json` in VoiceStudio (Settings, Pronunciation), again after every change. The tool stops if VoiceStudio's rules differ from the file.
2. Run `python render.py audio WORKDIR all`. It records every lesson that is missing or whose text, voice or rules have changed, so it can be stopped and restarted.
3. Listen to the paragraphs listed at the end. The transcript check finds missing and wrong words, not poor intonation or pronunciation.

## Licence and review

> **Different licence from the rest of this repository.** The scripts are adapted from the lessons of "ISC2 AI Security — Domain Study Guide", a separate, unofficial guide licensed [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/), and are shared under that licence, for non-commercial use only. The EUPL-1.2 does not apply to this folder. See [LICENSE.md](LICENSE.md) for the source, attribution and changes.

The scripts were written by Claude, an AI, and no human expert has reviewed them. Check facts against the official sources before relying on them. Unofficial; not affiliated with or endorsed by ISC2.
