---
name: bangla-hook-script
description: Write and score Bangla hooks and 30-45s scripts for VisualFizz tool/product videos — 7 original Bangla hook formulas, the hook → problem → demo → result → CTA structure, VO-first word budgets at the Bangla speaking rate, and a deterministic Bangla hook scorer that kills bad hooks. Use this whenever you write a Bangla video script, a first line, a hook, or a voiceover for a VisualFizz tool/product/story video, even if the user only asks for "a script" or "the first line" and never names this skill. Do NOT use it for Deen Er Pothe Quran/hadith/dua content — that uses deen-content-accuracy instead.
---

> HOUSE NOTES (built Dec 8, 2026 on the user's order: research more, build the
> best skills, publish on GitHub, install them for video work, apply in LoomAI).
> Research basis: the installed English reel scorer (instagram-agent-skill)
> kills BAD hooks but does NOT pick winners, and its author concedes this —
> this skill is honest the same way. Structure informed by hessa-script's
> H.E.S.S.A shape (Hook–Explain–Solution–Summary–Action) and its Bangla hook
> types — read as reference only, NEVER copied verbatim; every Bangla example
> in this file is original writing for VisualFizz tool videos. TTS
> pronunciation is cartesia-bangla-voice's job — this skill references it,
> it does not duplicate it. No API key, no network, no cost: the scorer is
> stdlib-only Python. Preview-first: every script is shown to the user before
> any VO is generated or anything is scheduled.

# Bangla Hook Script

Write a Bangla hook and a 30–45 second tool/product video script that a viewer
finishes — in formal আপনি-form, story-led, never a mechanics lecture.

## The honest limit — say it when you report a score

Scoring kills BAD hooks. It does NOT pick winners. A PASS means "safe to show
the user for preview", never "this will go viral". If the user asks which of
three PASS hooks will perform best, say you cannot know from scoring — the
choice is his, or it is decided by posting and watching, not by a number.
Never present a score as a virality prediction.

## Workflow

1. **Write 3 hook options** from the formulas below — never one. Different
   formulas, same video.
2. **Score all 3** with `scripts/bangla_hookscore.py`. Drop every FAIL.
   If all 3 fail, rewrite — do not ship the least-bad one.
3. **Build the script** on the winning hook with the structure below.
4. **Budget the words** from the VO timing table before you write — never
   write first and trim later.
5. **Run the promise check**: score the hook again with `--script` and the
   full script text. A hook/script mismatch caps the score at 49 (FAIL).
6. **Run the humanize/VO pass** (checklist below), then hand the script to
   cartesia-bangla-voice for the TTS-pronunciation pass.
7. **Show the user the script + scores for preview.** Nothing is recorded,
   generated, or scheduled without his explicit OK.

## The 7 hook formulas

Every formula below is original Bangla written for VisualFizz tool videos.
Each states a specific, deliverable promise in the first line. None asks the
viewer a question, none begs for likes/comments/shares, none promises what
the video does not show.

### 1. Specific pain (নির্দিষ্ট সমস্যা)

Name the exact pain the tool removes — concrete nouns, no adjectives.

- Example: "কাঁচা স্ক্রিন রেকর্ডিং দেখতে ভালো লাগে না — জুম নেই, কাট নেই, সবকিছু এলোমেলো লাগে।"
- Use when: the tool fixes a pain the viewer already feels daily.
- Do NOT use when: the pain is vague ("ভিডিও বানানো কঠিন") — if you cannot
  name the pain in concrete nouns, this formula is empty.

### 2. Curiosity gap (কৌতূহলের ফাঁক)

State a surprising fact or contrast, withhold the how.

- Example: "দুটো একই ছবি — একটা দেখে মানুষ থামে, আরেকটা দেখে স্ক্রল করে চলে যায়।"
- Use when: the video's demo itself is the reveal.
- Do NOT use when: the gap is fake ("কেউ জানে না", "গোপন ট্রিক") or the video
  never closes the gap it opened.

### 3. Specific number / result (নির্দিষ্ট সংখ্যা বা ফল)

One real, verified number — a count, a time, a size.

- Example: "২০০টি ভিডিও অ্যাডের প্রম্পট — ১৫ সেকেন্ডের হুক থেকে প্রোডাক্ট স্পট পর্যন্ত।"
- Use when: you have a verified number from research. The number IS the hook.
- Do NOT use when: the number is unverified, disputed, or a vendor claim with
  no published method. Never invent a number to fill this formula.

### 4. Mistake / warning (ভুল বা সতর্কতা)

Name the specific mistake, not the fear of mistakes in general.

- Example: "থাম্বনেইলে শুধু ভিডিওর একটা ফ্রেম বসালে ভিউ আসে না — দর্শক থামে না।"
- Use when: the tool prevents one concrete, common mistake.
- Do NOT use when: the "mistake" is invented, or the warning scares without
  teaching ("না করলে চ্যানেল শেষ").

### 5. "Without X" framing (ছাড়াই)

The result, minus the thing the viewer assumes is required.

- Example: "গ্রিন স্ক্রিন ছাড়াই স্ক্রিনের সামনে দাঁড়িয়ে থাকেন — পেছনের ব্যাকগ্রাউন্ড নিজে থেকেই সরে যায়।"
- Use when: the tool genuinely removes a setup step, a skill, or a cost.
- Do NOT use when: the "without" is false — if the tool still needs the
  thing, or a paid plan, say so in the script.

### 6. Story cold-open (গল্পের শুরু)

One concrete scene, mid-action, no setup, no introduction.

- Example: "ম্যাচের শেষ মিনিটে কারেন্ট গেলো — আর স্ক্রিনে তখনও লেখা, গোল!"
- Use when: the video is a story video (17:30 slot) or the tool video opens
  on a real moment, not a feature list.
- Do NOT use when: the scene is invented as a "true story", or the story
  never connects to the tool.

### 7. Before / after contrast (আগে–পরে)

The same work, before the tool and after it — in one line.

- Example: "আগে একটা গেম বানাতে মাস লাগতো — এখন বর্ণনা লিখলেই খেলার মতো গেম তৈরি হয়।"
- Use when: the tool's value is speed or simplification, and both sides are true.
- Do NOT use when: either side is exaggerated ("মাস" must be real, "এখন"
  must be what the demo actually shows).

## Script structure — 30–45s Bangla tool video

Voiceover FIRST; visuals change UNDER the narration. Never write visuals
first and fit words to them.

| Beat | Time | What it does | Words (at 2–2.5 w/s) |
|---|---|---|---|
| Hook | 0–3s (first line, ~6s spoken) | The promise, from a formula above | 8–18 |
| Problem, one line | ~3–8s | The pain in one sentence — no backstory | 8–15 |
| Demo / show | ~8–28s | Show the tool doing the thing, step by step | 30–45 |
| Result | ~28–38s | What the viewer now has — concrete, no hype | 10–15 |
| CTA, one line | last ~3s | One action, no begging ("— দিয়ে তৈরি করুন", "প্রম্পট কপি করুন — LoomReply-তে") | 6–12 |

Word budget for the whole script:

| Video length | Spoken words (2–2.5 w/s) |
|---|---|
| 30s | 60–75 |
| 35s | 70–88 |
| 40s | 80–100 |
| 45s | 90–112 |

Re-hook at ~0:20: one short line that re-states the stakes mid-video
("আর এখানেই আসল জিনিসটা — ..."), because the viewer who stayed past the
hook still needs a reason to stay for the result. Keep it to one line; a
second hook is not a second video.

Rules that always apply:

- Formal আপনি-form throughout. No তুমি/তুই, no "বন্ধুরা".
- Zero engagement-bait questions in script and caption. Hooks state; they
  do not ask.
- No "লাইক / কমেন্ট / শেয়ার / সাবস্ক্রাইব করুন" anywhere in the script.
- No pricing in LoomReply videos, ever. No invented numbers, clients, or
  results anywhere.
- The tool name is spoken once, clearly, in the demo beat — the hook does
  not need to carry it, but the script must.

## The scorer — scripts/bangla_hookscore.py

Deterministic, stdlib only, no API key. Run it; do not eyeball a hook.

```bash
python3 scripts/bangla_hookscore.py --hook "আপনার হুকের প্রথম লাইন"
python3 scripts/bangla_hookscore.py --hook "..." --script "পুরো স্ক্রিপ্ট ..."
python3 scripts/bangla_hookscore.py hooks.txt        # one hook per line
python3 scripts/bangla_hookscore.py --hook "..." --json
```

Exit code 0 = PASS, 1 = anything else.

What it scores (total 100):

- **SPECIFICITY /30** — concrete subject (10) + concrete detail: number,
  quantity, time span, or named feature (10) + concrete pain/outcome (10).
  This is the one factor the research says actually separates hooks.
- **CURIOSITY /25** — tension/contrast (12) + the answer withheld (13).
  A gap, not bait.
- **FORM /15** — formal আপনি-form, or neutral third person with no informal
  second person. তুমি/তুই scores 0.
- **LENGTH /15** — 8–18 words is full marks (about 4–8 seconds spoken at
  2–2.5 words/sec). Under 5 or over 24 words scores near zero.
- **BAIT penalties** — "শেষ পর্যন্ত দেখুন", "ভাইরাল", "ফ্রি" without a named
  tool/feature, like/comment/share/subscribe begging, bait questions
  ("আপনি কি জানেন?"), shock/false-exclusivity words ("গোপন", "চমকে যাবেন"),
  vague praise with no detail ("অসাধারণ", "সেরা").
- **PROMISE gate** — with `--script`, the hook's key words must appear in
  the rest of the script. No overlap caps the score at 49 (FAIL), whatever
  the other subscores say.

Verdicts: **PASS ≥ 70** (and no bait hits), **REVISE 50–69**, **FAIL < 50**.
A REVISE hook is not shown to the user as finished — fix the failing
subscore first (usually specificity or curiosity), then re-score.

What the scorer does NOT do: it cannot tell you which of two PASS hooks will
perform better, it cannot judge whether the demo visuals are good, and it
cannot verify that a number in the hook is true — that is the researcher's
job before the script is written.

## Humanize / VO pass — before the script goes to TTS

Run this checklist on the finished script, then hand it to
cartesia-bangla-voice for the pronunciation pass. Do not duplicate that
skill's rules here — apply them.

- [ ] Read the script aloud once. Every line sounds like spoken Bangla, not
  written Bangla — natural contractions, no stiff formal phrasing.
- [ ] No English word the TTS will mispronounce left bare: English names are
  written in Bangla script with suffixes attached (গুগলের, চ্যাট জিপিটির),
  per cartesia-bangla-voice.
- [ ] Numbers are written as spoken words or Bangla digits the voice reads
  correctly — never a bare "200" the TTS may read as English.
- [ ] Verb endings are consistent আপনি-form throughout (করুন, পারেন, দেখুন —
  never করো, পারো).
- [ ] No line is longer than one breath group — blank line between paragraphs,
  each paragraph one breath.
- [ ] The hook line, read aloud, lands in one breath and under ~8 seconds.

## Worked example — Dec 9 Screen Studio 09:00

Source: the Dec 9 batch script (`~/workspace/visualfizz/dec9-batch/SUMMARY.md`).
The "before" hook is a rejected first draft written for this example — it is
NOT from the batch file. The "after" hook is the batch's real first line.

Before (draft — formula: none, just a feature statement):

> "Screen Studio দিয়ে ভিডিও এডিট করা যায় — দেখুন কীভাবে!"

Scorer output:

```
Score: 59/100 — REVISE (specificity 20/30, curiosity 0/25, form 15/15,
length 15/15, bait −0)
• SPECIFICITY +0: no concrete pain or outcome — nothing is at stake
• CURIOSITY +0: no tension or contrast — nothing pulls the viewer in
• CURIOSITY +0: no gap stated — nothing is left unresolved
```

Diagnosis: it names the tool and the feature, but there is no pain, no
tension, and no gap — the viewer learns everything in the first line and has
no reason to stay.

After (formula 1, specific pain — the real Dec 9 first line):

> "কাঁচা স্ক্রিন রেকর্ডিং দেখতে ভালো লাগে না — জুম নেই, কাট নেই, সবকিছু এলোমেলো লাগে।"

Scorer output (verified by running the script):

```
Score: 100/100 — PASS (specificity 30/30, curiosity 25/25, form 15/15,
length 15/15, bait −0)
Promise: VERIFIED with the full script — hook's key words (স্ক্রিন, দেখতে)
appear in the script; the video delivers what the hook promises.
```

What changed: the tool name left the hook (it belongs in the demo beat),
and the hook now names the exact pain in concrete nouns — জুম নেই, কাট নেই,
এলোমেলো — with the answer (Screen Studio) withheld until the next line.
Same video, same facts; the hook now earns the watch instead of spending it.

## Guardrail — what this skill never scores

NEVER score verbatim Quran text, hadith text, dua, or any sacred text as a
"hook". This skill is for tool/product/story videos only. Deen Er Pothe
content uses deen-content-accuracy instead, and its hooks are reverence and
accuracy, not curiosity formulas. If a script mixes sacred text with a tool
demo, score only the tool-demo lines and leave the sacred text untouched.

## Available connectors

- [Instagram](/opt/hatch/connectors/instagram/CONNECTOR.md) for Reel
  publishing and insights where a connector route is available for the task.
- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page
  drafts, posts, and scheduling where a connector route is available.

Use `muse.connector_search` to find other connectors and `muse.skill_search`
to find related skills.

If nothing here fits, look on the web for a maintained API or MCP server and
set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md),
or build a custom connector.

## Alternatives for better results

- When the video is an English Reel rather than a Bangla VisualFizz video,
  use the installed instagram-agent-skill (`ig-reel`) instead — its 26
  formulas and scorer are English-calibrated, and this skill's Bangla
  lexicons do not apply to English hooks.
- When the script will be spoken by AI voice, always follow this skill with
  cartesia-bangla-voice for the TTS-pronunciation pass — hook quality and
  pronunciation are separate passes, and neither replaces the other.
- When the hook needs a real number to work (formula 3), do the research
  first and verify the number — a scored hook with a false number is worse
  than an unscored hook with a true one.
- When all three hook options FAIL, do not ship the least-bad one. Rewrite
  from a different formula — usually the problem is a missing concrete pain,
  not a missing clever word.
