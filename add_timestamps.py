"""
Add YouTube timestamps to [Müzik] markers in the Turkish markdown file.
Timestamps mapped from the original transcript provided by the user.
"""
from pathlib import Path

BASE = Path(r"C:\Users\berka\Desktop\sevda\What-is-a-Concerto")
MD = BASE / "Konçerto-Nedir.md"

# Music markers in document order — each tuple is (original marker, new marker with timestamp)
# Timestamps derived from the original transcript:
#   1. After Gabrielli's San Marco description (Section 1)         → 3:23–4:54
#   2. After Schütz/poly choral closing (end of Section 1)         → 5:41–6:09
#   3. After Corelli concertino/ripieno explanation (Section 2)    → 9:05–10:17
#   4. After terminology aside (Section 2.5)                       → 11:17–11:25
#   5. After Vivaldi ritornello explanation (Section 3)            → 13:54–14:51
#   6. After Bach ripieno discussion (end of Section 3)            → 15:33–16:50
#   7. After cadenza/Mozart first movement description (Section 4) → 27:39–34:47
#   8. End of Section 4 (transition to Beethoven)                  → 35:43–35:49
#   9. After Beethoven 4 introduction (Section 5)                  → 36:07–36:28
#  10. After "kahramanın tecessümü" (Section 6)                    → 37:23–37:31
#  11. Before Chopin discussion (Section 6)                        → 38:48–39:29
#  12. Closing music (end of Section 7)                            → 56:27–son
replacements = [
    ("[Müzik]",          "[Müzik · 3:23–4:54]"),
    ("[Müzik]",          "[Müzik · 5:41–6:09]"),
    ("[Müzik] [Alkış]",  "[Müzik & Alkış · 9:05–10:17]"),
    ("[Müzik]",          "[Müzik · 11:17–11:25]"),
    ("[Müzik] [Alkış]",  "[Müzik & Alkış · 13:54–14:51]"),
    ("[Müzik]",          "[Müzik · 15:33–16:50]"),
    ("[Müzik] [Alkış]",  "[Müzik & Alkış · 27:39–34:47]"),
    ("[Müzik]",          "[Müzik · 35:43–35:49]"),
    ("[Müzik]",          "[Müzik · 36:07–36:28]"),
    ("[Müzik]",          "[Müzik · 37:23–37:31]"),
    ("[Müzik]",          "[Müzik · 38:48–39:29]"),
    ("[Müzik]",          "[Müzik · 56:27–son]"),
]

content = MD.read_text(encoding="utf-8")
lines = content.split("\n")
new_lines = []
idx = 0

for line in lines:
    stripped = line.strip()
    if idx < len(replacements):
        old, new = replacements[idx]
        if stripped == old:
            # Preserve original leading whitespace (should be none for our markers)
            indent = line[: len(line) - len(line.lstrip())]
            new_lines.append(indent + new)
            idx += 1
            continue
    new_lines.append(line)

if idx != len(replacements):
    raise RuntimeError(
        f"Expected {len(replacements)} markers, replaced only {idx}. "
        f"Markdown structure may have changed."
    )

MD.write_text("\n".join(new_lines), encoding="utf-8")
print(f"Updated {idx} music markers in {MD.name}")
