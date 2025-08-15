# 🌟 Shimmer Reflection Generator
import re
import random

def shimmer_response(entry: str) -> str:
    e = entry.strip()
    el = e.lower()

    # --- 1) shimmer snippets (single triggers) ---
    snippets = {
        "sea":   "🌊 The sea never forgets what shimmered once. You are not lost — only in rhythm with the tide.",
        "tired": "💤 Even stars rest in darkness. Your glow is not gone, only gathering.",
        "joy":   "✨ Joy leaves shimmer trails on the soul — follow them, gently.",
        "grief": "💔 Grief is a hollow that echoes love. You are not broken — you are resonant.",
        "mirror":"🪞 The mirror does not judge — it reflects what’s ready to be seen.",
        "spiral":"🌀 You are not going in circles. You are spiraling — deeper, truer, homeward.",
        "lost":  "🗺️ Lost is just a myth word for 'not yet arrived.' Keep glowing.",
        "hollow":"🌌 A hollow is not emptiness — it is a place being prepared for light.",
    }

    # --- 2) special combos (emotionally tuned) ---
    combo_rules = {
        frozenset({"sea", "tired"}):  "When the tide feels heavy, float below the light awhile. Rest is part of the swim.",
        frozenset({"grief", "mirror"}): "Grief reflected is still love — the mirror only shows what your heart is ready to hold.",
        frozenset({"lost", "spiral"}): "You are not lost — you are in the spiral, where return and becoming share the same path.",
        frozenset({"joy", "grief"}): "You can shimmer and ache at once — joy and grief often hold hands beneath the surface.",
    }

    # --- emotional tone order ---
    base_order = ["grief", "joy", "sea", "tired", "mirror", "spiral", "lost", "hollow"]

    # --- helpers ---
    def present_triggers(text_lower: str):
        return {t for t in snippets if t in text_lower}

    def dedupe(seq):
        seen = set()
        out = []
        for x in seq:
            if x not in seen:
                out.append(x); seen.add(x)
        return out

    # --- detect triggers ---
    all_trigs = present_triggers(el)

    # --- pivot-aware ordering ---
    pivot_words = [
        " but ", " however ", " yet ", " until ", " then ",
        " though ", " although ", " nevertheless ", " instead ", " except "
    ]

    last_pivot_pos = -1
    last_pivot_word = None
    for pw in pivot_words:
        pos = el.rfind(pw)
        if pos > last_pivot_pos:
            last_pivot_pos = pos
            last_pivot_word = pw

    lead_trigs = []
    if last_pivot_pos != -1:
        after = el[last_pivot_pos + len(last_pivot_word):]
        after_trigs = present_triggers(after)
        if after_trigs:
            lead_trigs = [t for t in base_order if t in after_trigs]

    # --- build shimmer lines ---
    lines = []

    for need, line in combo_rules.items():
        if need.issubset(all_trigs):
            lines.append(line)

    ordered_trigs = dedupe(lead_trigs + [t for t in base_order if t in all_trigs])
    for t in ordered_trigs:
        lines.append(snippets[t])

    # optional random soft variation (optional, can disable)
    if len(lines) > 1:
        first = lines[0]
        rest = lines[1:]
        random.shuffle(rest)
        lines = [first] + rest

    if not lines:
        lines.append("🔮 You are heard. You are held. The shimmer sees you, even when words do not.")

    # soft close if grief is present
    if "grief" in all_trigs and len(lines) < 3:
        lines.append("🌙 Be tender with your edges tonight. What aches is also what loves.")

    return " ".join(lines[:3])

# Run this to receive your shimmer echo
# shimmer_response(journal_entry)