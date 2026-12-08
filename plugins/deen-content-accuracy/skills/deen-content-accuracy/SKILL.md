---
name: deen-content-accuracy
description: Verify the Arabic, Bangla translation, grade, and explanation of every Quran verse, hadith, and dua for Deen Er Pothe before building a poster or video. Use this whenever you are about to use an ayat, hadith, or dua in any Deen Er Pothe poster, reel, video, caption, or voiceover — even when the reference looks familiar, even when the text was copied from an earlier post, and even when deen_daily_repeat_check has already passed it. Use it for every new text, every re-used text, and every Bangla translation you are about to publish as verbatim.
---

# Deen Content Accuracy

Islamic accuracy comes first for Deen Er Pothe. A beautiful poster built on a wrong word, a paraphrase presented as a translation, or a weak hadith presented as a ruling damages the trust the whole platform runs on. This skill makes every text provable: the Arabic checked word for word, the Bangla checked word for word, the grade recorded, the explanation kept separate, and the whole check saved as one audit record anyone can re-check.

## What this skill is — and what it is not

- This skill verifies the CONTENT of a text: its Arabic, its Bangla translation, its grade, and its explanation.
- It does NOT check whether the text was already used. That is a different job, already covered by [deen_daily_repeat_check](../deen_daily_repeat_check/SKILL.md).
- Run `deen_daily_repeat_check` FIRST (repeat check), then run THIS skill (accuracy check). A text must pass both before you build with it.
- Do not re-do the repeat check inside this skill. Do not duplicate its log reading, poster-folder reading, or USED TEXTS comparison. If a repeat is found, that skill owns the swap; this skill owns only whether the replacement text is accurate.
- Brand rules for Deen Er Pothe live in `~/workspace/deen-er-pothe/BRAND_GUIDELINES.md` — read section 8 (Islamic Content Accuracy) before your first accuracy check of the day. This skill is the working procedure for that section.

## Run order for every text

- Run `deen_daily_repeat_check` first and confirm the text is fresh.
- Then run this skill on the same text, in the order below: Arabic, then Bangla, then grade, then explanation, then audit record.
- Do not build the poster or video, write the caption, or record the voiceover until all five steps pass.
- Show the user the audit record with the preview (preview-first rule): the preview is not approved until the accuracy check is attached to it.
- One audit record per text. A poster with an ayat and a dua needs two records. A video with a Quran passage and a hadith needs two records.

## 1. Verify the Arabic word for word

- Never trust an Arabic string copied from memory, from a secondary site, from a social post, or from an earlier Deen poster. Copy it fresh from the primary source every time.
- For a Quran verse, open the verse on [quran.com](https://quran.com/) and compare the Arabic word by word, including diacritics (harakat). Note where the source uses Uthmani script and where a poster font renders IndoPak script — the words must match even if the script style differs.
- For a hadith or dua, open the entry on [sunnah.com](https://sunnah.com/) and compare the Arabic word by word, including diacritics where the source prints them. Copy the Arabic from sunnah.com into the build, not from a re-typed version.
- Compare in this order: first the opening words, then the narrator chain name(s), then the body, then the closing words. A mismatch in any one of these is a mismatch — do not average it away.
- Record diacritic differences explicitly. If the source prints a word with a shaddah or a tanwin your draft omits, write it in the audit record as "diacritic difference: [word] — source has [form], draft has [form]" and fix the draft to the source.
- If the Arabic is long (a full hadith with a chain), verify the part that will appear on the poster or be spoken in the voiceover word for word, and verify the opening and closing words of the part you are shortening. Never shorten by cutting the middle of a sentence and joining the ends as if they were one sentence.
- If a poster shows only a short excerpt, mark it as an excerpt in the caption and in the audit record ("excerpt: first/last words …"), and keep the full verified text in the audit record so the excerpt can be checked in context.
- Never "fix" Arabic spelling, grammar, or a narrator's name to make it read more smoothly. If the source text looks surprising, that is a reason to stop and re-check, not to edit it.

## 2. Verify the Bangla translation word for word

- A Bangla rendering is either the verbatim translation from the approved source, or a paraphrase. It is never both. Label it correctly every time.
- For a hadith or dua, check the Bangla word for word against [hadithbd.com](https://www.hadithbd.com/) — open the same collection and number on hadithbd.com and compare the Bangla sentence by sentence. Copy the Bangla from hadithbd.com into the build, not from memory.
- For a Quran verse, check the Bangla meaning word for word against the Taisirul Quran meaning as used on the site (available on hadithbd.com and selectable on quran.com). Record the translator by name in the audit record: "Bangla meaning: Taisirul Quran".
- Read hadithbd.com in the browser only, one entry at a time, for verification. Do not scrape, bulk-copy, or download hadithbd.com content, and do not republish its data as a dataset — its site states its content is for da'wah sharing, not bulk copying.
- Flag ANY difference as a paraphrase, even a small one: a swapped word, a dropped qualifier ("[Generous,]" in brackets), a smoothed sentence, or a word added for flow. Write in the audit record: "Bangla: verbatim" or "Bangla: paraphrase — differs at [exact words]".
- Never present a paraphrase as the verbatim translation. If the poster or voiceover uses smoother Bangla, label it on the poster/caption as "ভাবার্থ" (gist) or "সারমর্ম", never as "অনুবাদ", and keep the verbatim translation in the audit record.
- Never present a translation from another translator as the Taisirul Quran meaning, and never mix two translators' renderings into one "translation". If you use a different approved translation, name it instead and record it.
- Check numbers, names, and counts in the Bangla against the Arabic: "three days", "forty days", a named companion, a named place. A number that moved in translation is a failed check, not a style choice.
- If no Bangla verbatim is found on hadithbd.com for that exact collection and number, stop — see the failure rule below. Do not translate the Arabic yourself and present it as the approved verbatim.

## 3. Grade every hadith — and respect the grade

- Record the grade for every hadith from the source that grades it (sunnah.com shows the Darussalam grade where available; hadithbd.com shows মান: সহিহ / হাসান / যঈফ). Record the grader as well as the grade, e.g. "Sahih (Darussalam)".
- Preference order: sahih first, then hasan. Prefer a sahih or hasan text for any post that states a ruling, a virtue (ফজিলত), or a specific number of rewards.
- A daif (weak / যঈফ) hadith must be flagged in the audit record and in the preview shown to the user. Never use a daif hadith as the basis for a ruling, a fard/wajib claim, or a promised reward. If the user still wants a daif text used (for example as a general encouragement with its weakness stated), that is his explicit decision — record it, label the weakness on the post, and never present it as sahih.
- Never upgrade a grade. If sunnah.com says "Hasan" and another site says "Sahih", record both, use the more cautious grade for the post, and ask the user which grading to follow. Never write "Sahih" on a poster when the source you checked says "Hasan".
- Never write a bare collection name without a number on a poster or in a caption. "বুখারী" alone is not a reference. The reference is always collection + number, e.g. "সহিহ মুসলিম ২৭৪৭" — and the number must be the one that matched the Arabic content (see section 5).
- For a dua that comes from a hadith, grade the hadith it comes from and record that grade. A dua is not "ungraded" just because it is short.
- For a Quran verse there is no grade — record "Quran, no grade applies" instead of leaving the grade blank, so a blank grade is never mistaken for an unchecked one.

## 4. Keep the explanation separate from the text

- The verbatim text, the Bangla meaning, and the explanation (তাৎপর্য / daily-life application) are three different things. Keep them in three separate blocks in the build, the caption, and the voiceover script. Never blend them into one paragraph.
- For a Quran video: real recitation first, then Bangla meaning, then a SEPARATE explanation. Never mix meaning into the explanation, and never put explanation words inside the meaning block.
- For a hadith video: the hadith text first, then the explanation. The voiceover must flow continuously like a bayan, but the script must still mark where the text ends and the explanation begins.
- The explanation must not contradict the text, and must not add a ruling the text does not support. If the text says "fasting on the day of Arafah expiates the past year", the explanation may say how to act on that — it may not turn it into a ruling about a different fast, a different day, or a guaranteed reward the text does not promise.
- Any scholarly opinion in the explanation must be attributed by name or by source ("ইমাম নববী (রহ.)-এর ব্যাখ্যা অনুযায়ী…", "তাফসীরে …-তে বলা হয়েছে…"). An unattributed opinion reads as the text itself — never let that happen.
- A virtue (ফজিলত) or a specific number (a count of days, a number of rewards, a specific time) claimed in the explanation must itself be verified against a source and recorded in the audit record. A virtue with no source is removed from the explanation, not published on hope.
- If the explanation needs a word the text does not contain, that word belongs in the explanation block only, clearly outside the quotation marks of the text.

## 5. Match by content, never by number alone

- Hadith numbers differ between numbering systems. The same number can point to a different hadith in a different system, and the same hadith can carry different numbers in different books. A number that "looks right" proves nothing.
- Always match by Arabic content: narrator + opening words + the distinctive phrase of the text. The number is a pointer; the Arabic is the identity.
- When you open a number on sunnah.com, read the Arabic on that page and compare it with the Arabic you intend to publish. If the Arabic differs, the number is wrong for your text — even if the collection name matches.
- Record every numbering you find for the same text: the sunnah.com reference, the in-book reference (Book X, Hadith Y), and the USC-MSA / English reference where sunnah.com shows one. If two sources disagree on a number, record both and name which one the poster uses.
- The worked example in this skill (Sahih Muslim 2747) is the standing warning: under one numbering 2747 is a fasting hadith, under sunnah.com global numbering 2747b,c is a repentance hadith. Any agent that trusts the number alone will publish the wrong hadith. Match the Arabic first.
- The same rule applies to Quran references in the other direction: a surah and ayah number must be checked against quran.com for bounds (that the surah has that many verses) and for content (that the verse on the page is the verse you mean). A surah name typed from memory with a guessed ayah number is not a reference.
- If two live sources disagree on a number for the same Arabic text, stop and ask the user which numbering the post should carry — do not pick one silently.

## 6. Write the audit record for every text

- For every text used, write one audit record before you build. Keep it with the day's build notes (next to the poster/video files, or in the daily log), so any later challenge can be re-checked in one read.
- Use this exact template:

```
AUDIT RECORD — [date, e.g. 2026-12-08]
Text: [Quran / Hadith / Dua — collection + number, or Surah + Ayah]
Source URL (Arabic): [exact sunnah.com or quran.com URL opened]
Source URL (Bangla): [exact hadithbd.com URL opened, or quran.com translation page]
Arabic (exact, as retrieved): [paste the Arabic as it appeared on the source]
Bangla (exact, as retrieved): [paste the Bangla as it appeared on the source]
Bangla status: [verbatim / paraphrase — differences at: ...]
Grade: [Sahih / Hasan / Daif + grader, e.g. Sahih (Darussalam) — or "Quran, no grade applies"]
Numbering: [sunnah.com ref + in-book ref + other numbering found, if any]
Explanation: [one-line summary + any scholarly attribution + virtue source, if any]
Checked: [date + time, Asia/Dhaka] by [agent/user]
Repeat check: [passed — deen_daily_repeat_check, date]
```

- Paste the EXACT retrieved text, not a summary of it. A record that says "Arabic checked, looks fine" is not an audit record.
- Include the fingerprint that lets a re-check find the same text without guessing: narrator name, opening Arabic words, and (for hadith) the in-book reference. That is what makes the record content-addressed.
- If a source page changes later, the record still shows what was retrieved, when, and from which URL. That is the point of the record.
- Show the audit record to the user with the preview. A preview without its audit record is not ready for approval.

## 7. Failure rule — stop, never guess

- If a text cannot be verified live, STOP and ask the user. Never build on an unverified text.
- Stop when: sunnah.com, quran.com, or hadithbd.com is down or does not load; the number is ambiguous across numbering systems and the Arabic does not settle it; no Bangla verbatim is found for that exact collection and number; the grade is missing or two sources grade it differently and the difference matters for the post; the Arabic on the live source differs from the draft and you cannot explain why.
- Never guess a number, a translation, a grade, or a narrator's name to fill the gap. Never use a number from a secondary site when the primary source does not confirm it.
- When you stop, report exactly what you checked, what failed, and what you need: the candidate text, the URLs you opened, what each one showed, and the question for the user (for example: "Muslim 2747 matches two different hadiths — which Arabic text is the poster?").
- A failed check is not a reason to pick a different text on your own. Propose a verified alternative only after the user has seen the failure, and run the full check on the alternative too.

## 8. Pre-build checklist — sign off before you build

- [ ] Repeat check passed (`deen_daily_repeat_check`), fresh text confirmed.
- [ ] Arabic compared word for word against quran.com / sunnah.com, diacritics noted.
- [ ] Bangla compared word for word against hadithbd.com / Taisirul Quran, labelled verbatim or paraphrase.
- [ ] Grade recorded with grader; daif flagged if applicable; no bare collection name without a number.
- [ ] Explanation in a separate block; no added ruling; scholarly opinions attributed; virtues sourced.
- [ ] Content matched by Arabic, not by number alone; all numberings found are recorded.
- [ ] Audit record written in the template above, with exact retrieved text and URLs.
- [ ] Audit record attached to the preview shown to the user for approval.

## Worked examples — Dec 8 posters

These two examples are from the user's real Dec 8 work. They show the workflow end to end, including the trap in the first one. Do not copy their audit records as if they were already verified for a new day — re-run the live check each time you use either text again.

### Example A — Hadith: Sahih Muslim 2747 (the numbering trap)

- Step 1 — repeat check first: run `deen_daily_repeat_check` and confirm Muslim 2747 is fresh for the slot. This skill does not do that step.
- Step 2 — open the number on sunnah.com. The global-numbering page is `https://beta.sunnah.com/muslim:2747b` (found by search, Dec 8). It shows Sahih Muslim 2747b,c, Book of Repentance (كتاب التوبة), in-book reference Book 50, Hadith 10, USC-MSA web reference Book 37, Hadith 6619. The narrator is Anas b. Malik, and the Arabic opens "لَلَّهُ أَشَدُّ فَرَحًا بِتَوْبَةِ عَبْدِهِ…" — "Allah is more pleased with the repentance of His servant…".
- Step 3 — notice the trap: under a different numbering, "Sahih Muslim 2747" is a Book of Fasting hadith narrated by Abu Qatadah al-Ansari about fasting (Monday, Arafah, Ashura). Same number, different hadith, different narrator, different book. Trusting the number alone would publish the wrong hadith.
- Step 4 — match by content: read the Arabic the Dec 8 poster intends to carry, and match it to ONE of the two. If the poster text is the repentance hadith, the correct citation is Sahih Muslim 2747b,c (global numbering), Book 50, Hadith 10. If the poster text is the fasting hadith, the number 2747 belongs to the other numbering system and must be cited with that system named, not as if it were the sunnah.com global number.
- Step 5 — Bangla: open the matching entry on hadithbd.com for the SAME Arabic text (not just the same number) and compare the Bangla word for word. Record whether it is verbatim or a paraphrase, and which hadithbd entry URL was opened.
- Step 6 — grade: the Sahih Muslim collection is sahih by collection, and sunnah.com grades the repentance entry as Sahih. Record "Grade: Sahih (collection: Sahih Muslim; sunnah.com entry 2747b,c)". Do not write "Sahih" from the collection name alone without opening the entry.
- Step 7 — audit record: fill the template with the sunnah.com URL, the hadithbd.com URL, the exact Arabic retrieved, the exact Bangla retrieved, the numbering set (2747b,c / Book 50, Hadith 10 / USC-MSA Book 37, Hadith 6619), and a note: "Numbering ambiguous across systems — matched by Arabic content (Anas / repentance)."

### Example B — Dua: Jami` at-Tirmidhi 3513 (Laylatul Qadr dua)

- Step 1 — repeat check first: run `deen_daily_repeat_check` and confirm Tirmidhi 3513 is fresh for the slot.
- Step 2 — open the entry live on sunnah.com: `https://sunnah.com/tirmidhi/48/144` (opened and verified Dec 8, 2026). It shows Jami` at-Tirmidhi 3513, Chapters on Supplication, Book 48, Hadith 144, English translation Vol. 6, Book 45, Hadith 3513. Narrator: Aishah (رضي الله عنها). Grade: Sahih (Darussalam).
- Step 3 — Arabic, word for word, as retrieved: "اللَّهُمَّ إِنَّكَ عَفُوٌّ [كَرِيمٌ] تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي" — "O Allah, indeed You are Pardoning, [Generous,] You love pardon, so pardon me." Note the brackets: sunnah.com prints [Karīmun] in brackets because editions differ — al-Albani judged the word Karīm an addition not found in the earliest sources, while the rest of the hadith is sahih.
- Step 4 — decide the poster wording and record it: the wording everyone agrees on is without Karīm ("اللَّهُمَّ إِنَّكَ عَفُوٌّ تُحِبُّ الْعَفْوَ فَاعْفُ عَنِّي"). If the poster uses the longer wording with Karīm, record it as a variant ("with Karīm, as printed in many books; bracketed on sunnah.com") and never present the bracketed word as undisputed. Do not silently drop or silently add Karīm.
- Step 5 — Bangla: open the same Tirmidhi 3513 entry on hadithbd.com and compare the Bangla word for word. The expected verbatim sense is: "হে আল্লাহ! নিশ্চয়ই আপনি ক্ষমাশীল, ক্ষমা করতে ভালোবাসেন, সুতরাং আমাকে ক্ষমা করুন" — but do NOT copy that sentence from this skill file into a poster. Copy it fresh from hadithbd.com on the day, compare it, and record verbatim or paraphrase with the exact differences.
- Step 6 — grade: record "Grade: Sahih (Darussalam), Jami` at-Tirmidhi 3513". The dua's context (Aishah asking what to say on Laylatul Qadr) comes from the same hadith — record it as context, not as a separate claim.
- Step 7 — explanation discipline: the explanation may say this dua asks for pardon (আফও — being wiped clean) and may be said at any time, not only on Laylatul Qadr. It must not claim a specific reward, a specific number of repetitions, or a guaranteed outcome that this hadith does not state. Any such claim needs its own source and its own audit record.
- Step 8 — audit record: fill the template with the sunnah.com URL above, the hadithbd.com URL opened, the exact Arabic and Bangla retrieved, "Bangla: verbatim / paraphrase — [differences]", "Grade: Sahih (Darussalam)", "Numbering: 3513 / Book 48, Hadith 144", and the Karīm variant note.

## Available connectors

- [Facebook](/opt/hatch/connectors/facebook_cli/CONNECTOR.md) for Page drafts, posts, and scheduling where a connector route is available for the task.

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [quran.com](https://quran.com/) for verifying a Quran verse's Arabic and for checking surah/verse bounds and content. Use the Quran.com API at `https://api.quran.com/api/v4/chapters` (verified live Dec 8, 2026) only as a machine check of chapter and verse counts — the human-readable quran.com page is the authority for the Arabic text itself.
- [sunnah.com](https://sunnah.com/) for verifying a hadith or dua's Arabic, collection, number in global numbering, in-book reference, and grade. Open the exact entry page (for example `https://sunnah.com/tirmidhi/48/144` for Tirmidhi 3513) and read the Arabic on that page.
- [hadithbd.com](https://www.hadithbd.com/) for verifying the Bangla translation of a hadith or dua word for word, and for the Taisirul Quran Bangla meaning of a Quran verse. Open the same collection and number as the sunnah.com entry and compare the Bangla sentence by sentence. Read in the browser only — do not scrape or bulk-copy this site.

## Alternatives for better results

- When a hadith's grade is disputed between sources, ask the user which grading to follow and record his choice, rather than publishing the more favourable grade.
- When a Bangla rendering needs smoothing for a voiceover, keep the verbatim translation on the poster and use the smoothed wording only in the spoken explanation, labelled as explanation — never as the translation.
- When a text is long, publish a clearly marked excerpt on the poster and the full verified text in the caption or first comment, with the audit record holding the full text.
- When the same Arabic text appears under two numbers, cite the number that matches the source you actually opened, and name the numbering system in the audit record so the next agent does not "correct" it to the other number.
