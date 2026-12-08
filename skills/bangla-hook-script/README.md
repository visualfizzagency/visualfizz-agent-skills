# bangla-hook-script

Bangla hooks and 30–45s scripts for VisualFizz tool/product videos — with a
deterministic Bangla hook scorer.

## What it is

- **7 original Bangla hook formulas** (specific pain, curiosity gap, specific
  number/result, mistake/warning, "without X", story cold-open, before/after)
  written for VisualFizz tool videos, each with when to use it and when not to.
- **Script structure** for 30–45s Bangla tool videos: hook → problem in one
  line → demo/show → result → one-line CTA, with a re-hook at ~0:20 and
  VO-first word budgets at the Bangla speaking rate (2–2.5 words/sec).
- **`scripts/bangla_hookscore.py`** — a deterministic scorer (stdlib only, no
  API key, no network). Scores a Bangla hook out of 100 on specificity,
  curiosity without bait, আপনি-form, length vs speaking-rate budget, bait-word
  penalties, and — with `--script` — a promise check that the video delivers
  what the hook promises.
- **Humanize/VO pass** checklist, referring to cartesia-bangla-voice for the
  TTS-pronunciation pass (not duplicating it).

## The honest limit

Scoring kills BAD hooks; it does NOT pick winners. The installed English reel
scorer has the same honest limit (kills bad at AUC 0.83, picks winners at AUC
0.56 — a coin flip). A PASS means "safe to show the user for preview", never
"this will go viral".

## Usage

```bash
python3 scripts/bangla_hookscore.py --hook "আপনার হুকের প্রথম লাইন"
python3 scripts/bangla_hookscore.py --hook "..." --script "পুরো স্ক্রিপ্ট ..."
python3 scripts/bangla_hookscore.py hooks.txt        # one hook per line
python3 scripts/bangla_hookscore.py --hook "..." --json
```

Verdicts: PASS ≥ 70 (and no bait hits), REVISE 50–69, FAIL < 50. Exit code 0
only when every hook PASSES.

## Test results (verified Dec 8, 2026)

Good hooks — first lines of the Dec 9 batch scripts
(`~/workspace/visualfizz/dec9-batch/SUMMARY.md`):

| Hook (tool) | Score |
|---|---|
| Screen Studio — "কাঁচা স্ক্রিন রেকর্ডিং দেখতে ভালো লাগে না…" | 100/100 PASS |
| Wanaka — "গেম বানানোর স্বপ্ন থাকলেও কোড আর ইঞ্জিন শেখার ভয়ে…" | 100/100 PASS |
| RankSpot — "গুগলে র‍্যাঙ্ক করা আর AI সার্চে নাম আসা…" | 100/100 PASS |
| LoomReply (bonus) — "সোশ্যাল মিডিয়ার অ্যাডে প্রথম কয়েক সেকেন্ডেই…" | 100/100 PASS |

Deliberately bad hooks (written for testing):

| Hook | Score |
|---|---|
| "ভাইরাল হতে চান? শেষ পর্যন্ত দেখুন, ফ্রি টিপস পাবেন!" | 0/100 FAIL |
| "এই ভিডিওটি দেখুন, লাইক কমেন্ট শেয়ার করুন!" | 0/100 FAIL |
| "আপনি কি জানেন? এই টুলটি অসাধারণ!" | 12/100 FAIL |

The scorer separates good from bad. The promise gate was also verified both
ways: the Screen Studio hook against its real script → VERIFIED (100 PASS);
against an unrelated game script → capped at 49 FAIL.

## Guardrail

NEVER score verbatim Quran/hadith/sacred text as a "hook". This skill is for
tool/product/story videos only; Deen content uses deen-content-accuracy.

## Research basis

Structure informed by hessa-script's H.E.S.S.A shape (read as reference
only, never copied verbatim — all Bangla examples here are original).
Related skills: instagram-agent-skill `ig-reel` (English-calibrated scorer —
use that for English Reels, not this one) and cartesia-bangla-voice
(Bangla TTS pronunciation — run after this skill's humanize pass).

## Install

This folder is a skill: copy or symlink it into your skills directory and it
is picked up by name `bangla-hook-script`. No dependencies beyond Python 3
stdlib. No API keys (BYOK rule: the skill works with no key from us).
