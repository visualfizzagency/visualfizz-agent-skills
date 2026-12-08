# youtube-thumbnail

Custom professional 1280×720 YouTube thumbnails, built with Gemini
prompted image generation — never PIL/code-built, never an auto
video-frame thumbnail.

## The DNA (Sikhun Surah, researched Dec 2, 2026)

Cinematic dark night/cosmic photo background, hook line on top in yellow
(or white on a black bar), surah/topic/tool name HUGE in the centre in
white/teal with glow, reciter name small below, channel logo top-left,
HD badge top-right. Mahfuz Art of Nature variant: dark moody photo +
Arabic calligraphy + "বাংলা অনুবাদসহ" in yellow.

## Two variants

- **Quran / Islamic (Deen Er Pothe):** surah name huge + Arabic
  calligraphy option + "বাংলা অনুবাদসহ".
- **VisualFizz / tool video (MD AYUB MONDOL):** tool name huge +
  one-line result/hook, same dark cinematic treatment, no pricing,
  no fake badges.

## What the skill does

1. Topic → 3 thumbnail concepts (different hook lines).
2. Fill-in Gemini prompt templates (Quran + tool variants) + a "never" list.
3. Title ↔ thumbnail pairing lint: title ≤ 60 chars (safe at 40 on
   mobile), no word duplicated between title and thumbnail, hook
   delivered in the first 30 seconds, thumbnail words ≤ 3.
4. 168 px readability test, safe zones (no text in the bottom-right
   duration corner), preview-first, then set on YouTube.
5. Backlog rule: old videos get the same treatment when their thumbnail
   can still be changed.

## Worked example

Quran 84, Surah Al-Inshiqaq (Deen, Dec 6) — from
`~/workspace/deen-er-pothe/dec06-pair/thumbnail-prompts.md`. The lint
catches two real fails (title/thumbnail word duplication, 9 words on
the thumbnail) and fixes them: surah name only on the image (2 words),
hook carried by the title.

## Rules that bind this skill

- Preview-first: show the thumbnail to the user before setting it.
- BYOK: no API key from us; Gemini via the user's signed-in account.
- Channels never mixed up: MD AYUB MONDOL (@AYUBMONDOL), Deen Er Pothe
  (@DeenErPothebd, Islamic only), GTA VI Clips.
- For LoomAI: same DNA, same lint, same preview-first gate.

See `SKILL.md` for the full spec.
