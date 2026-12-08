# deen-content-accuracy

Verify the Arabic, Bangla translation, grade, and explanation of every Quran verse, hadith, and dua for Deen Er Pothe — before building a poster or video.

## When to use it

Use this whenever you are about to use an ayat, hadith, or dua in any Deen Er Pothe poster, reel, video, caption, or voiceover — even when the reference looks familiar and even when `deen_daily_repeat_check` has already passed it.

Run `deen_daily_repeat_check` FIRST (is the text fresh?), then run this skill (is the text accurate?). A text must pass both before you build with it.

## What it checks

1. **Arabic fidelity** — word for word against quran.com / sunnah.com, diacritics noted. Never trust a copied Arabic string from memory or a secondary site.
2. **Bangla verbatim** — word for word against hadithbd.com (hadith/dua) and the Taisirul Quran meaning (Quran). Any difference is labelled a paraphrase, never presented as the verbatim translation.
3. **Grading** — sahih first, then hasan; daif flagged and never used as a ruling. Grade + grader recorded for every hadith.
4. **Explanation discipline** — meaning and explanation (তাৎপর্য) kept in separate blocks; no added rulings; scholarly opinions attributed; virtues sourced.
5. **Content-addressed matching** — match by Arabic content (narrator + opening words), never by number alone. Numbers differ between numbering systems: Sahih Muslim 2747 is a fasting hadith in one system and a repentance hadith (2747b,c) in sunnah.com global numbering.
6. **Audit record** — URL + exact retrieved text + date checked + collection/number + grade, in one template, so any later challenge can be re-checked in one read.

## Failure rule

If a text cannot be verified live (site down, ambiguous numbering, no Bangla verbatim found), STOP and ask the user. Never build on an unverified text, never guess a number or a translation.

## Worked examples

`SKILL.md` walks through two real Dec 8 posters end to end: Hadith Sahih Muslim 2747 (the numbering trap) and Dua Jami` at-Tirmidhi 3513 (Laylatul Qadr dua, Sahih (Darussalam), with the bracketed [Karīm] variant noted).

## Sources (all verified live Dec 8, 2026)

- https://quran.com/ — Quran Arabic + bounds
- https://api.quran.com/api/v4/chapters — chapter/verse counts (machine check only)
- https://sunnah.com/ — hadith/dua Arabic, global numbering, grade
- https://www.hadithbd.com/ — Bangla translation (read in browser only; do not scrape or bulk-copy)

## No API key needed

This skill works with free public websites only. No key, no payment, no account. That is deliberate, per the BYOK rule: nothing in this skill requires a key from us.

## Companion skill

- `deen_daily_repeat_check` — checks a text against the used history so no ayat/hadith/dua repeats. Run it first; this skill does not duplicate it.
