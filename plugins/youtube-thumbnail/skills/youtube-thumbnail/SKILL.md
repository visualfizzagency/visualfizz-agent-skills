---
name: youtube-thumbnail
description: Make a custom professional 1280x720 YouTube thumbnail with Gemini prompted image generation in the user's Sikhun Surah DNA — cinematic dark photo background, yellow hook line on top, huge glowing name in the centre. Use this whenever a YouTube video needs a thumbnail, a thumbnail needs replacing on an old video, a title and thumbnail need linting as a pair, or anyone asks for a thumbnail for MD AYUB MONDOL, Deen Er Pothe, or GTA VI Clips — even if they only say "thumbnail", "cover", or "YouTube image". Never use an auto video-frame thumbnail and never build a thumbnail with PIL or code.
---

# YouTube Thumbnail

Make every YouTube video a custom, professional, topic-made thumbnail.
Never use an auto video-frame thumbnail — those get no views.

## Channels — never mix them up

- **MD AYUB MONDOL (@AYUBMONDOL)** — VisualFizz videos, tool/product videos, documentaries. English/Bangla as the video plan says.
- **Deen Er Pothe (@DeenErPothebd)** — Islamic only. Quran, hadith, dua. Bangla.
- **GTA VI Clips** — GTA 6 clips only.

Check the channel before you start. A Deen thumbnail on the wrong channel, or a VisualFizz thumbnail on Deen, is a wrong publish — stop and confirm the channel first.

## The Sikhun Surah DNA — the repeatable spec

This is the user's own thumbnail DNA, researched Dec 2, 2026 from the model
channel Sikhun Surah. Copy it same-to-same on every thumbnail. Do not invent
new DNA elements.

### Background

- Cinematic dark night / cosmic photo background. Photorealistic, moody,
  high contrast. Dark enough that white text glows against it.
- One clear subject or scene that matches the topic (sky, light, a lone
  figure looking up — never a busy collage, never a rainbow palette).
- Tight 2–3 colour palette only: dark background + white/teal title +
  yellow hook. No rainbow, no neon clutter.

### Text stack — top to bottom, in this order

1. **Hook line — top, in yellow** (or white text on a black bar).
   Short, curiosity-first, in the video's language. This is the line that
   makes someone stop scrolling.
2. **Name — HUGE in the centre, white/teal with glow.** This is the hero.
   The surah name, the topic name, or the tool name. It must dominate the
   frame — roughly 2–3× the size of the hook line, extra-bold weight,
   with a soft glow so it reads on a dark photo.
3. **Small line below the name.** Reciter name small below for Quran
   (or the sub-line: "তিলাওয়াত ও বাংলা অর্থ", a hadith reference such as
   "সহীহ বুখারী ৭৪০৫", or a one-line result for a tool video). Small,
   quiet, never competing with the huge name.

### Fixed furniture

- **Channel logo — top-left only.** Never anywhere else.
- **HD badge — top-right only.** Never a fake badge, never a fake play
  button, never a fake "NEW" / "100%" / award badge anywhere else.
- **Size: 1280×720, 16:9.** State this in every Gemini prompt.

### Safe zones — keep text out of these

- **Bottom-right corner:** YouTube puts the video duration there. No text,
  no logo, no badge in the bottom-right.
- **Under the timestamp / bottom strip:** no text low on the frame where
  YouTube overlays sit.
- Keep all text in the top two-thirds and the centre. If a word would sit
  in a corner, move it or cut it.

### Readability test — do this before you show it

- Shrink the thumbnail to **168 px wide** (a phone feed size) and read it.
  If the hook or the huge name is not readable at 168 px, the thumbnail
  fails: shorten the words, enlarge the name, or raise the contrast.
- Thin fonts fail this test. Use extra-bold / heavy weight only for the
  huge name, bold for the hook, regular only for the small line.
- Contrast check: white/teal on dark photo must read without squinting.
  Yellow hook on dark must read without squinting. If the photo is bright
  behind a word, darken that patch or move the word.

## Variant A — Quran / Islamic (Deen Er Pothe)

Use for Quran recitation, hadith, and dua videos.

- Background: cinematic dark night/cosmic photo (dusk sky, light breaking
  through clouds, a lone figure looking up — matched to the surah's theme).
- Hook line on top in yellow.
- Surah name HUGE in the centre, white/teal with glow.
- Small line below: reciter name small, and/or "তিলাওয়াত ও বাংলা অর্থ".
- Mahfuz Art of Nature variant (same DNA, different accent): dark moody
  photo + Arabic calligraphy + "বাংলা অনুবাদসহ" in yellow. Use this
  variant when the video's hook is the Arabic text itself.
- Every du'a / ayat / hadith on the thumbnail must carry its correct
  reference (surah number, hadith collection + number). Verify the
  reference before you generate — never guess a number.
- No faces of prophets, no cartoonish religious imagery, no bright
  party colours. Dark, calm, reverent.

## Variant B — VisualFizz / tool video (MD AYUB MONDOL)

Use for tool, product, and LoomReply videos on MD AYUB MONDOL.

- Same dark cinematic treatment as Variant A: dark photo background,
  yellow hook on top, huge name in the centre, small line below.
- Huge name = the **tool name** (not a generic word like "AI" or "free").
- Small line below = **one-line result / hook** — what the tool does for
  the viewer, in one short line. No second hook, no feature list.
- No pricing anywhere on the thumbnail. No fake badges, no fake
  "BEST / #1 / 100% FREE" claims, no fake awards.
- Tool name and hook in the video's language (Bangla for the Bangla
  tool series, English where the plan says English).
- Show the tool's real result, never a gradient-colour placeholder.

## Gemini prompt templates — build with Gemini, never PIL

Build thumbnails with **Gemini prompted image generation, NOT PIL /
code-built**. No API key from us — use the user's signed-in Gemini
(Gemini website / app), BYOK: the user pastes their own key only where a
tool asks for one, and this skill needs no key at all.

### Fill-in template — Quran / Islamic

Copy this, fill the [brackets], and paste it into Gemini:

```text
Cinematic dark [night / dusk / cosmic] photo background: [one-sentence
scene matched to the topic — e.g. dusk sky split open by a great rift of
golden-red light, a lone man standing on a dark hill looking up, holding
a glowing open book], deep [indigo-violet / teal] clouds, dramatic
god-rays, photorealistic, moody, high contrast. Text on image, Bengali:
hook line at top in yellow '[HOOK LINE]', huge glowing white title in
the centre '[SURAH / TOPIC NAME]', small line below '[RECITER NAME /
তিলাওয়াত ও বাংলা অর্থ / REFERENCE]'. 16:9, 1280x720.
```

### Fill-in template — VisualFizz / tool video

```text
Cinematic dark photo background: [one-sentence scene matched to the
tool's result — e.g. a glowing workspace at night, one clear subject,
dark teal-black tones], photorealistic, moody, high contrast. Text on
image, [Bangla / English]: hook line at top in yellow '[ONE-LINE HOOK]',
huge glowing white title in the centre '[TOOL NAME]', small line below
'[ONE-LINE RESULT]'. No pricing, no badges. 16:9, 1280x720.
```

### The "never" list — check every prompt against this before generating

- Never PIL / code-built. Never an auto video-frame thumbnail.
- Never more than **3 words** on the thumbnail in total across hook +
  name + small line — count them; if it is 4+, cut words before you
  generate. (The huge name counts as its words; a two-word surah name
  plus a two-word hook is already 4 — shorten the hook to one word or
  drop the small line.)
- Never unreadable thin fonts. Never rainbow palettes.
- Never put the channel logo anywhere but top-left. Never put the HD
  badge anywhere but top-right. Never add a fake badge.
- Never put text in the bottom-right duration corner or under the
  timestamp.
- Never put pricing on a thumbnail. Never promise a result the video
  does not deliver in its first 30 seconds (see the pairing lint below).

## Title ↔ thumbnail pairing lint — lint them as ONE pairing

A title and a thumbnail are one unit. Lint them together, every time,
before you show anything to the user. Borrowed idea: yt-package
(Jakeschincariol/youtube-agent-skill) lints title + thumbnail as a pair —
adapted here as a checklist, no code copied.

Run all five checks and report pass/fail on each:

1. **Title length ≤ 60 characters.** Count it. If it is over 60, shorten
   it — YouTube truncates long titles.
2. **Truncation-safe at 40 characters on mobile.** The first 40
   characters must carry the meaning on their own. If the hook word only
   appears after character 40, move it forward.
3. **No word duplicated between title and thumbnail text.** If a word
   appears in both the title and on the thumbnail, delete it from one of
   them. Duplication wastes the thumbnail's 3 words.
4. **Thumbnail words ≤ 3.** Count every word on the thumbnail (hook +
   name + small line). 3 or fewer passes; 4+ fails — cut words.
5. **Hook delivered in the first 30 seconds.** The hook line on the
   thumbnail must be said or shown in the first 30 seconds of the video.
   If the video does not deliver it that early, change the hook line —
   never keep a hook the video does not pay off.

If any check fails, fix the title or the thumbnail text and re-lint.
Do not show a failed pairing to the user as if it passed.

## Workflow — topic to live thumbnail

Follow these steps in order. Preview-first: show the thumbnail to the
user BEFORE setting it on YouTube. His approval is explicit, never assumed.

1. **Topic.** Confirm the channel, the video topic, the video title
   (draft), and the language. Confirm the reference for any ayat/hadith.
2. **3 thumbnail concepts.** Write 3 concepts with *different* hook
   lines — same DNA, different hooks. One line each: hook + huge name +
   small line. Show the 3 concepts as text first if the user wants to
   pick a hook before generation; otherwise generate all 3.
3. **Gemini generate.** Fill the template for each concept and generate
   with Gemini (prompted image generation, 1280×720, 16:9). Never PIL.
4. **Lint each one.** Run the pairing lint (above) on each generated
   thumbnail against the title. Run the 168 px readability test. Drop
   any concept that fails; fix and regenerate it, or drop it.
5. **Preview to the user.** Show the surviving thumbnail(s) to the user
   for approval, with the title and the lint result beside each one.
   Do not set anything on YouTube in the same run that builds it.
6. **Set on YouTube.** Only after his explicit OK: set the approved
   thumbnail on the video (YouTube Studio, signed in as the channel
   editor account — verify the account has the channel before you start).
   Read the video back and confirm the new thumbnail is live.
7. **Backlog rule.** Old videos get the same treatment: whenever a
   previously uploaded video's thumbnail can still be changed, make it a
   new custom thumbnail in this DNA and replace it — same workflow,
   same lint, same preview-first rule. Work the backlog one video at a
   time; never batch-replace thumbnails without showing each one first.

## Worked example — Quran 84, Surah Al-Inshiqaq (Deen, Dec 6)

Source: `~/workspace/deen-er-pothe/dec06-pair/thumbnail-prompts.md`
— the real thumbnail prompt file for the Dec 6 Deen pair. The thumbnail
for this video was not yet made when this skill was written; this example
shows the filled-in prompt and the lint exactly as the skill runs them.

### Filled-in Gemini prompt

This is the prompt exactly as written in the source file. The lint
below changes it — see check 4, which drops the on-image hook and
sub-line and regenerates with the surah name only.

```text
Cinematic dark dusk sky split open by a great rift of golden-red light,
a lone man standing on a dark hill looking up, holding a glowing open
book in his right hand, deep indigo-violet clouds, red twilight band on
the horizon, dramatic god-rays, photorealistic, moody, high contrast.
Text on image, Bengali: hook line at top in yellow 'আসমান ফেটে যাবে
যেদিন', huge glowing white title in the centre 'সূরা আল-ইনশিক্বাক',
small line below 'তিলাওয়াত ও বাংলা অর্থ'. 16:9, 1280x720.
```

- Hook: আসমান ফেটে যাবে যেদিন
- Title (huge): সূরা আল-ইনশিক্বাক
- Sub: তিলাওয়াত ও বাংলা অর্থ · ৮৪
- Target file: `~/workspace/your_files/videos/deen-quran-84-al-inshiqaq-thumbnail-1280x720.jpg`

### Pairing lint — sample title

Sample title: `সূরা আল-ইনশিক্বাক | তিলাওয়াত ও বাংলা অর্থ` (42 characters)

1. Title length ≤ 60: **PASS** — 42 characters.
2. Truncation-safe at 40 on mobile: **FAIL** — at 40 characters the
   title cuts off mid-word ("অর্থ" becomes "অর"). Fix: shorten the
   tail — the fixed title below is 34 characters and fits whole.
3. No word duplicated between title and thumbnail: **FAIL as written**
   — "সূরা আল-ইনশিক্বাক" and "তিলাওয়াত ও বাংলা অর্থ" appear in both
   the title and on the thumbnail. Fix: keep the surah name on the
   thumbnail and drop it from the title, and shorten the tail.
   Fixed title: `আসমান ফেটে যাবে যেদিন | বাংলা অর্থ` (34 characters)
   — the hook now carries the title, the surah name lives only on the
   thumbnail, and the whole title survives the 40-character mobile cut.
   Re-lint after the fix: checks 1–3 all **PASS**.
4. Thumbnail words ≤ 3: **FAIL as written** — hook (4 words) + name
   (2 words) + sub-line (4 words) is 10 words. Fix, in two cuts: drop
   the sub-line from the image entirely (it already lives in the title
   and description), then drop the on-image hook as well — a two-word
   Bangla surah name leaves only 1 word for a hook, and a one-word hook
   is weaker than the name itself. Fixed thumbnail text: huge name
   "সূরা আল-ইনশিক্বাক" only — **2 words, PASS**. The hook
   ("আসমান ফেটে যাবে যেদিন") lives in the title, where it still does
   its job. Regenerate the Gemini prompt with no hook line on the image
   and no small line on the image.
5. Hook delivered in the first 30 seconds: **CHECK against the video**
   — the recitation must reach the "sky split open" meaning in the
   first 30 seconds (recitation, then Bangla meaning, then explanation).
   If it does not, change the hook line in the title before generating.

Lesson from this example: Bangla surah names are long, so the ≤3-word
rule bites hardest on Quran thumbnails. When hook + name cannot fit in
3 words, cut the on-image hook first and let the title carry it — do
not silently break the rule, and do not silently drop the surah name.
Say the word count out loud when you show the fix.

## Available connectors

- [YouTube](https://www.youtube.com) via the user's signed-in browser
  session for setting thumbnails in YouTube Studio — verify the signed-in
  Google account is the channel editor account before any upload, and
  stop when the signed-in account has no channel.
- Use `muse.connector_search` to find other connectors and
  `muse.skill_search` to find related skills.
- If nothing here fits, look on the web for a maintained API or MCP
  server and set it up with
  [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md),
  or build a custom connector.

## Alternatives for better results

- When Gemini's text rendering garbles a Bangla word, regenerate with
  the same prompt — do not patch the text in with PIL. If it garbles
  twice, shorten the text on the image and move the dropped words into
  the title.
- When the user has already approved a hook line for the video script,
  reuse that exact hook on the thumbnail instead of inventing a new one —
  the pairing lint and the first-30-seconds check both get easier.
- When a video already has views with an old thumbnail, replace it only
  after preview approval, and check the new thumbnail at 168 px wide
  before you set it — a thumbnail that looked fine at full size often
  fails at feed size.
- For LoomAI: apply this same DNA and the same pairing lint to any
  thumbnail LoomAI generates — same templates, same never list, same
  preview-first gate. LoomAI never sets a thumbnail without the user's
  explicit OK.
