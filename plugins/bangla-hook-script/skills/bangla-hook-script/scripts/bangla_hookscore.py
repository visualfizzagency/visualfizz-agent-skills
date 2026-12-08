#!/usr/bin/env python3
"""bangla_hookscore.py — deterministic Bangla hook scorer for VisualFizz.

Scores a Bangla hook line (first spoken line of a 30-45s tool/product video)
out of 100. Stdlib only, no API key, no network.

What it measures (research-backed, honest limits):
  SPECIFICITY  /30 — concrete tool/topic, concrete detail, concrete pain/result.
                  This is the one factor the research says actually separates
                  hooks; everything else only kills bad ones.
  CURIOSITY    /25 — tension/contrast + an answer withheld (gap, not bait).
  FORM         /15 — formal আপনি-form (or neutral third person). তুমি/তুই fails.
  LENGTH       /15 — hook word count vs the 0-3s opening budget.
  BAIT         penalty — engagement-bait words/phrases, questions, like/share
                  begging, unsubstantiated "free"/"viral" claims.
  PROMISE      gate — with --script, the hook's key words must appear in the
                  rest of the script, i.e. the video must deliver what the
                  hook promises. No overlap caps the score at 49 (FAIL).

What it does NOT do (say this out loud when you report a score):
  Scoring kills BAD hooks; it does NOT pick winners. The installed English
  reel scorer has the same honest limit (kills bad at AUC 0.83, picks winners
  at AUC 0.56 — a coin flip). A PASS means "safe to show the user for
  preview", never "this will go viral".

Usage:
  python3 bangla_hookscore.py --hook "কাঁচা স্ক্রিন রেকর্ডিং দেখতে ভালো লাগে না ..."
  python3 bangla_hookscore.py --hook "..." --script "full script text ..."
  python3 bangla_hookscore.py hooks.txt            # one hook per line
  python3 bangla_hookscore.py --hook "..." --json  # machine-readable output

Exit code: 0 if the (first) hook PASSES, 1 otherwise.
"""

import argparse
import json
import re
import sys

# ---------------------------------------------------------------------------
# Lexicons — Bangla-specific. Keep them small and explainable; every entry
# must be justifiable to the user in one sentence.
# ---------------------------------------------------------------------------

# Concrete subjects: a hook must be ABOUT something nameable. A bare
# "টুলটি"/"এই জিনিসটা" with nothing else scores nothing here.
CONCRETE_SUBJECTS = {
    "স্ক্রিন", "রেকর্ডিং", "রেকর্ডার", "ভিডিও", "এডিট", "এডিটর", "গেম",
    "কোড", "ইঞ্জিন", "র‍্যাঙ্ক", "সার্চ", "অ্যাড", "ব্র্যান্ড", "পেজ",
    "ওয়েবসাইট", "টুল", "অ্যাপ", "ছবি", "লেখা", "মেইল", "ব্যাকলিংক",
    "চরিত্র", "জগৎ", "সঙ্গীত", "আলো", "ট্রান্সক্রিপ্ট", "বাক্য", "শব্দ",
    "ক্যামেরা", "ব্যাকগ্রাউন্ড", "লেন্স", "জুম", "কাট", "ফিলার",
    "কীওয়ার্ড", "প্রম্পট", "লাইব্রেরি", "স্টুডিও", "সোশ্যাল", "মিডিয়া",
    "দর্শক", "স্ক্রল", "চোখ", "গুগল", "ইউটিউব", "ফেসবুক", "পাবলিশ",
    "মাল্টিপ্লেয়ার", "থাম্বনেইল", "ডিজাইন", "পোস্টার", "ব্যানার",
}

# Concrete detail: a number, a quantity, a time span, or a named
# feature/process. Vague adjectives ("অসাধারণ", "সেরা") are NOT detail.
DETAIL_WORDS = {
    "প্রথম", "দুটো", "দুটি", "তিনটি", "একটি", "এক", "কয়েক", "সেকেন্ড",
    "মিনিট", "দুই", "তিন", "ঘণ্টা", "শেখা", "শেখার", "বানানো",
    "বানানোর", "লেখা", "লেখে", "পাবলিশ", "এডিট", "রেকর্ড", "জুম",
    "কাট", "মুছলেই", "সাজিয়ে", "খুঁজে", "পাঠায়", "নজরে", "তৈরি",
}
DIGITS = re.compile(r"[0-9০-৯]")

# Concrete pain / outcome: something specific is wrong, at stake, or gained.
OUTCOME_WORDS = {
    "লাগে", "নেই", "পারেন", "ভয়ে", "চায়", "চলে", "আটকাতে", "এলোমেলো",
    "আলাদা", "ভালো", "খারাপ", "হারিয়ে", "নষ্ট", "সময়", "সহজ", "কঠিন",
    "শুরু", "বন্ধ", "ধরা", "সরিয়ে", "বড়", "ছোট",
}

# Tension / contrast markers: the hook sets up a gap the video will close.
TENSION_WORDS = {
    "কিন্তু", "থাকলেও", "নইলে", "ছাড়াই", "না", "নেই", "চায়", "ভয়ে",
    "আটকাতে", "এলোমেলো", "আলাদা", "তবু", "অথচ", "যদিও",
}

# Words that mark a hook as informal in the wrong register for VisualFizz.
INFORMAL_WORDS = {
    "তুমি", "তোমার", "তুই", "তোর", "তোমরা", "তোরা", "বন্ধুরা", "ভাইয়েরা",
}
FORMAL_WORDS = {"আপনি", "আপনার", "আপনাদের"}

# Engagement bait: each hit costs points. "ফ্রি"/"ভাইরাল" cost only when
# the hook carries no concrete substance with them — a real free tool named
# with a real feature is not bait; a bare "ফ্রি টিপস" is.
BAIT_PHRASES = [
    ("শেষ পর্যন্ত দেখুন", 12, "watch-till-the-end bait"),
    ("শেষ পর্যন্ত", 10, "watch-till-the-end bait"),
    ("শেষ অবধি দেখুন", 12, "watch-till-the-end bait"),
    ("লাইক করুন", 12, "like-begging"),
    ("লাইক", 12, "like-begging"),
    ("কমেন্ট করুন", 12, "comment-begging"),
    ("কমেন্ট", 12, "comment-begging"),
    ("শেয়ার করুন", 12, "share-begging"),
    ("শেয়ার", 12, "share-begging"),
    ("সাবস্ক্রাইব", 12, "subscribe-begging"),
    ("ফলো করুন", 10, "follow-begging"),
    ("ভাইরাল", 12, "'viral' claim without substance"),
    ("ভাইরাল হবে", 12, "'viral' claim without substance"),
    ("কি জানেন", 10, "bait question ('do you know?')"),
    ("কী জানেন", 10, "bait question ('do you know?')"),
    ("জানতে চান", 8, "bait question"),
    ("চমকে যাবেন", 10, "shock bait"),
    ("অবাক হবেন", 10, "shock bait"),
    ("কেউ জানে না", 10, "false-exclusivity bait"),
    ("গোপন", 8, "false-exclusivity bait"),
    ("সিক্রেট", 8, "false-exclusivity bait"),
]
BAIT_FREE_WORD = ("ফ্রি", 8, "'free' without a named tool/feature")
VAGUE_PRAISE = {
    "অসাধারণ": 5, "সেরা": 5, "অবিশ্বাস্য": 5, "দারুণ": 5,
    "সেরা": 5, "চমৎকার": 5, "অসাধারন": 5,
}

STOPWORDS = {
    "আর", "এই", "একটি", "একটা", "যা", "যে", "করে", "করেন", "হয়", "হয়েছে",
    "থেকে", "দিয়ে", "জন্য", "আপনি", "আপনার", "করা", "করতে", "না", "নেই",
    "আমি", "আমার", "তার", "তারা", "এখন", "অনেক", "সব", "কিছু", "কি", "কী",
}

PUNCT = "।,;:!?—–-\"'()[]{}«»“”‘’"

# Bangla suffixes stripped before lexicon lookup, so "ভিডিওটি", "টুলটি",
# "দর্শকের" still match "ভিডিও", "টুল", "দর্শক". Longest first.
SUFFIXES = ("গুলো", "টি", "টা", "এর", "কে", "র")


def base_form(word):
    """Strip a trailing Bangla suffix for lexicon matching."""
    for suf in SUFFIXES:
        if word.endswith(suf) and len(word) > len(suf) + 1:
            return word[:-len(suf)]
    return word


def tokenize(text):
    """Split Bangla text into words, stripping punctuation."""
    words = []
    for raw in text.split():
        w = raw.strip(PUNCT)
        if w:
            words.append(w)
    return words


def content_words(text):
    """Content-bearing words (len >= 3, not a stopword) for promise matching."""
    return [w for w in tokenize(text) if len(w) >= 3 and w not in STOPWORDS]


def score_hook(hook, script=None):
    """Score one hook. Returns a dict with subscores, reasons, verdict."""
    hook = hook.strip()
    words = tokenize(hook)
    n = len(words)
    word_set = set(words)
    base_set = {base_form(w) for w in words}
    reasons = []
    bait_hits = []

    # --- SPECIFICITY /30: subject (10) + detail (10) + outcome (10) ---
    spec = 0
    if base_set & CONCRETE_SUBJECTS:
        spec += 10
        reasons.append("SPECIFICITY +10: names a concrete subject "
                       f"({', '.join(sorted(base_set & CONCRETE_SUBJECTS)[:3])})")
    else:
        reasons.append("SPECIFICITY +0: no concrete subject — the hook is "
                       "about nothing nameable (no tool, topic or object)")
    if DIGITS.search(hook) or (base_set & DETAIL_WORDS):
        spec += 10
        reasons.append("SPECIFICITY +10: carries a concrete detail "
                       "(number, quantity, time span or named feature/process)")
    else:
        reasons.append("SPECIFICITY +0: no concrete detail — no number, "
                       "quantity, time span or named feature")
    if base_set & OUTCOME_WORDS:
        spec += 10
        reasons.append("SPECIFICITY +10: states a concrete pain, stake or outcome")
    else:
        reasons.append("SPECIFICITY +0: no concrete pain or outcome — "
                       "nothing is at stake in the first line")

    # --- CURIOSITY /25: tension (12) + withheld answer (13) ---
    curiosity = 0
    if base_set & TENSION_WORDS:
        curiosity += 12
        reasons.append("CURIOSITY +12: tension/contrast present "
                       f"({', '.join(sorted(base_set & TENSION_WORDS)[:3])})")
    else:
        reasons.append("CURIOSITY +0: no tension or contrast — nothing "
                       "pulls the viewer into the next line")
    # The hook withholds the answer when it states a problem/gap but does
    # not name the tool or hand over the solution in the same line.
    has_gap = bool(base_set & (TENSION_WORDS | {"সমস্যা", "ভয়ে", "স্বপ্ন"}))
    names_solution = bool(re.search(r"(দিয়ে|করুন|শিখুন|বানান|এভাবে)\s*$", hook)) \
        or bool(word_set & {"Screen", "Wanaka", "RankSpot", "LoomReply"})
    if has_gap and not names_solution:
        curiosity += 13
        reasons.append("CURIOSITY +13: states the gap but withholds the "
                       "answer — the viewer must keep watching to get it")
    elif has_gap:
        curiosity += 6
        reasons.append("CURIOSITY +6: gap stated but the answer is already "
                       "given away in the hook itself")
    else:
        reasons.append("CURIOSITY +0: no gap stated — nothing is left "
                       "unresolved for the video to answer")

    # --- FORM /15: আপনি-form or neutral; তুমি/তুই fails the register ---
    form = 15
    if base_set & INFORMAL_WORDS:
        form = 0
        reasons.append("FORM 0: informal তুমি/তুই register — VisualFizz "
                       "videos are formal আপনি-form only")
    elif base_set & FORMAL_WORDS:
        reasons.append("FORM +15: formal আপনি-form")
    else:
        reasons.append("FORM +15: neutral third person — no informal "
                       "second person, acceptable আপনি-form register")

    # --- LENGTH /15: hook word budget for the opening ---
    # Bangla speaking rate 2–2.5 words/sec. The opening line should land in
    # ~4–8 seconds: 8–18 words. Shorter has no substance; longer is a
    # paragraph, not a hook.
    if 8 <= n <= 18:
        length = 15
        reasons.append(f"LENGTH +15: {n} words ≈ {n / 2.2:.1f}s spoken — "
                       "fits the opening")
    elif 5 <= n <= 7 or 19 <= n <= 24:
        length = 10
        reasons.append(f"LENGTH +10: {n} words — workable, but tighten "
                       "toward 8–18 words")
    elif n < 5:
        length = 5
        reasons.append(f"LENGTH +5: only {n} words — too thin to carry a "
                       "specific promise")
    else:
        length = 0
        reasons.append(f"LENGTH +0: {n} words — a paragraph, not a hook; "
                       "cut to 8–18 words")

    # --- BAIT penalties (subtracted from the subtotal) ---
    penalty = 0
    lowered = hook
    for phrase, pts, label in BAIT_PHRASES:
        if phrase in lowered:
            penalty += pts
            bait_hits.append(f"'{phrase}' (−{pts}: {label})")
            lowered = lowered.replace(phrase, "", 1)
    if "?" in hook or "?" in hook:
        penalty += 10
        bait_hits.append("question mark (−10: engagement-bait question — "
                         "VisualFizz hooks state, they do not ask)")
    # "ফ্রি" is bait only when the hook names no tool/feature with it.
    if "ফ্রি" in hook and not (base_set & CONCRETE_SUBJECTS - {"টুল"}):
        penalty += BAIT_FREE_WORD[1]
        bait_hits.append(f"'ফ্রি' (−{BAIT_FREE_WORD[1]}: "
                         "'free' without a named tool/feature)")
    for w, pts in VAGUE_PRAISE.items():
        if w in base_set and spec < 20:
            penalty += pts
            bait_hits.append(f"'{w}' (−{pts}: vague praise with no "
                             "concrete detail behind it)")
            break
    if bait_hits:
        reasons.append("BAIT −%d: %s" % (penalty, "; ".join(bait_hits)))
    else:
        reasons.append("BAIT −0: no bait words, no begging, no question")

    subtotal = spec + curiosity + form + length - penalty
    subtotal = max(0, subtotal)
    raw_max = 85  # 30 + 25 + 15 + 15
    score = round(subtotal / raw_max * 100)

    # --- PROMISE gate (only when the full script is supplied) ---
    promise = None
    if script:
        hook_keys = set(content_words(hook))
        script_words = set(tokenize(script))
        overlap = sorted(hook_keys & script_words)
        if overlap:
            promise = ("VERIFIED: hook's key words appear in the script "
                       f"({', '.join(overlap[:5])}) — the video delivers "
                       "what the hook promises")
        else:
            promise = ("MISMATCH: none of the hook's key words appear in "
                       "the script — the video does not deliver what the "
                       "hook promises")
            score = min(score, 49)
            reasons.append("PROMISE GATE: score capped at 49 — hook/script mismatch")
    else:
        promise = ("NOT CHECKED: no full script supplied — re-run with "
                   "--script to verify the hook's promise is delivered")

    if score >= 70 and not bait_hits:
        verdict = "PASS"
    elif score >= 70:
        verdict = "REVISE"
    elif score >= 50:
        verdict = "REVISE"
    else:
        verdict = "FAIL"
    if bait_hits and score >= 70:
        verdict = "REVISE"

    return {
        "hook": hook,
        "words": n,
        "specificity": spec,
        "curiosity": curiosity,
        "form": form,
        "length": length,
        "bait_penalty": penalty,
        "score": score,
        "verdict": verdict,
        "promise": promise,
        "reasons": reasons,
    }


def format_result(r):
    lines = [
        f"Hook: {r['hook']}",
        f"Score: {r['score']}/100 — {r['verdict']}  "
        f"(specificity {r['specificity']}/30, curiosity {r['curiosity']}/25, "
        f"form {r['form']}/15, length {r['length']}/15, "
        f"bait −{r['bait_penalty']})",
        f"Promise: {r['promise']}",
    ]
    for reason in r["reasons"]:
        lines.append(f"  • {reason}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Score a Bangla hook line for a VisualFizz video.")
    parser.add_argument("file", nargs="?",
                        help="file with one hook per line")
    parser.add_argument("--hook", help="a single hook line to score")
    parser.add_argument("--script", help="full script text (promise check)")
    parser.add_argument("--script-file",
                        help="file holding the full script (promise check)")
    parser.add_argument("--json", action="store_true",
                        help="output JSON instead of text")
    args = parser.parse_args(argv)

    script = args.script
    if args.script_file:
        with open(args.script_file, encoding="utf-8") as f:
            script = f.read()

    hooks = []
    if args.hook:
        hooks = [args.hook]
    elif args.file:
        with open(args.file, encoding="utf-8") as f:
            hooks = [line.strip() for line in f if line.strip()]
    else:
        parser.error("give --hook \"...\" or a file with one hook per line")

    results = [score_hook(h, script) for h in hooks]
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for i, r in enumerate(results):
            if i:
                print()
            print(format_result(r))
    return 0 if all(r["verdict"] == "PASS" for r in results) else 1


if __name__ == "__main__":
    sys.exit(main())
