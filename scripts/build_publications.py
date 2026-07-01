#!/usr/bin/env python3
"""
Build publications.md from assets/data/HIPE-eval-editions.bib.

Usage:
    python scripts/build_publications.py

Regenerates publications.md from the BibTeX source file.
Re-run this script whenever HIPE-eval-editions.bib is updated.

Requires:
    pip install bibtexparser
"""

import re
import sys
from pathlib import Path

try:
    import bibtexparser
    from bibtexparser.bparser import BibTexParser
except ImportError:
    print("ERROR: bibtexparser not installed. Run: pip install bibtexparser", file=sys.stderr)
    sys.exit(1)

REPO_ROOT = Path(__file__).parent.parent
BIB_PATH = REPO_ROOT / "assets" / "data" / "HIPE-eval-editions.bib"
OUT_PATH = REPO_ROOT / "publications.md"

# ── LaTeX → Unicode ───────────────────────────────────────────────────────────

_LATEX_MAP = [
    # acute
    ("\\'a", "á"), ("\\'e", "é"), ("\\'i", "í"), ("\\'o", "ó"), ("\\'u", "ú"),
    ("\\'A", "Á"), ("\\'E", "É"), ("\\'I", "Í"), ("\\'O", "Ó"), ("\\'U", "Ú"),
    ("\\'s", "ś"), ("\\'S", "Ś"),
    # umlaut
    ('\\"a', "ä"), ('\\"e', "ë"), ('\\"i', "ï"), ('\\"o', "ö"), ('\\"u', "ü"),
    ('\\"A', "Ä"), ('\\"E', "Ë"), ('\\"I', "Ï"), ('\\"O', "Ö"), ('\\"U', "Ü"),
    # grave
    ("\\`a", "à"), ("\\`e", "è"), ("\\`i", "ì"), ("\\`o", "ò"), ("\\`u", "ù"),
    # circumflex
    ("\\^a", "â"), ("\\^e", "ê"), ("\\^i", "î"), ("\\^o", "ô"), ("\\^u", "û"),
    # tilde
    ("\\~a", "ã"), ("\\~n", "ñ"), ("\\~o", "õ"), ("\\~A", "Ã"), ("\\~N", "Ñ"),
    ("\\~e", "ẽ"),
    # cedilla
    ("\\c{c}", "ç"), ("\\c{C}", "Ç"), ("\\c c", "ç"),
    # other
    ("\\ss", "ß"), ("\\aa", "å"), ("\\AA", "Å"),
]


def clean_latex(text: str) -> str:
    """Convert LaTeX escapes to Unicode and strip braces."""
    if not text:
        return text
    for latex, uni in _LATEX_MAP:
        text = text.replace("{" + latex + "}", uni)
        text = text.replace(latex, uni)
    # Strip double braces {{Word}} → Word
    text = re.sub(r"\{\{([^{}]*)\}\}", r"\1", text)
    # Strip single braces
    text = text.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", text).strip()


# ── Author formatting ─────────────────────────────────────────────────────────

def _parse_one_author(raw: str) -> str:
    """'Last, First' → 'First Last'; also handles plain 'First Last'."""
    raw = raw.strip()
    if "," in raw:
        last, first = raw.split(",", 1)
        return f"{first.strip()} {last.strip()}"
    return raw


def parse_authors(author_field: str) -> list[str]:
    if not author_field:
        return []
    parts = re.split(r"\s+and\s+", author_field.strip(), flags=re.IGNORECASE)
    return [clean_latex(_parse_one_author(p)) for p in parts]


def format_authors(names: list[str]) -> str:
    if not names:
        return "Unknown"
    if len(names) == 1:
        return names[0]
    if len(names) == 2:
        return f"{names[0]} and {names[1]}"
    return ", ".join(names[:-1]) + ", and " + names[-1]


# ── Links ─────────────────────────────────────────────────────────────────────

def get_link(entry: dict) -> str | None:
    doi = entry.get("doi", "").strip()
    if doi:
        # Normalise: strip any doi.org prefix already present
        doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
        return f"https://doi.org/{doi}"
    url = entry.get("url", "").strip()
    return url or None


# ── Citation string ───────────────────────────────────────────────────────────

def make_citation(entry: dict) -> str:
    authors = format_authors(parse_authors(entry.get("author", "")))
    year = entry.get("year", "").strip()
    title = clean_latex(entry.get("title", ""))
    booktitle = clean_latex(entry.get("booktitle", ""))
    publisher = clean_latex(entry.get("publisher", ""))

    parts = [f"{authors}. {year}. {title}."]
    if booktitle:
        parts.append(f"In <em>{booktitle}</em>.")
    if publisher:
        parts.append(f"{publisher}.")
    link = get_link(entry)
    if link:
        parts.append(f'<a href="{link}">{link}</a>.')
    return " ".join(parts)


# ── Classification ────────────────────────────────────────────────────────────

def classify_edition(entry: dict) -> str | None:
    year_field = str(entry.get("year", "")).strip()
    year_match = re.match(r"(\d{4})", year_field)
    year = year_match.group(1) if year_match else year_field
    title = entry.get("title", "")
    booktitle = entry.get("booktitle", "")
    title_lower = title.lower()
    booktitle_lower = booktitle.lower()

    if year == "2020":
        return "HIPE-2020"
    if year == "2022":
        return "HIPE-2022"
    if year == "2026":
        if "ocrepair" in title_lower or "ocr post-correction" in title_lower:
            return "HIPE-OCRepair-2026"
        person_place = "person-place" in title_lower or "person--place" in title_lower
        relation_kw = "relation extraction" in title_lower or "relation classification" in title_lower
        clef = "clef" in booktitle_lower
        if (person_place or relation_kw) and clef:
            return "HIPE-2026"
        return None
    return None


def classify_category(entry: dict) -> str:
    title_lower = entry.get("title", "").lower()
    if re.search(r"overview|extended overview|introducing the|competition on", title_lower):
        return "overview"
    return "participant"


# ── Raw BibTeX extraction ─────────────────────────────────────────────────────

def extract_raw_entries(bib_text: str) -> dict[str, str]:
    """Extract raw BibTeX block per cite key using brace matching."""
    entries = {}
    i = 0
    while i < len(bib_text):
        m = re.search(r"@\w+\{", bib_text[i:])
        if not m:
            break
        start = i + m.start()
        key_start = i + m.end()
        key_m = re.match(r"([^,\s]+)", bib_text[key_start:])
        if not key_m:
            i = start + 1
            continue
        key = key_m.group(1)
        depth = 0
        j = start
        while j < len(bib_text):
            if bib_text[j] == "{":
                depth += 1
            elif bib_text[j] == "}":
                depth -= 1
                if depth == 0:
                    entries[key] = bib_text[start : j + 1]
                    i = j + 1
                    break
            j += 1
        else:
            break
    return entries


# ── HTML generation ───────────────────────────────────────────────────────────

def render_paper(entry: dict, raw_bibtex: str, is_overview: bool = False) -> str:
    citation = make_citation(entry)
    link = get_link(entry)
    link_html = f'<a href="{link}">Official page</a>' if link else ""

    links_parts = []
    if link_html:
        links_parts.append(link_html)
    links_parts.append('<button class="bibtex-toggle" type="button">BibTeX ▾</button>')
    links_str = '<span class="sep">·</span>'.join(links_parts)

    entry_class = "paper-entry is-overview" if is_overview else "paper-entry"
    badge_html = '<span class="paper-badge">Overview</span>' if is_overview else ""

    return f"""\
<div class="{entry_class}">
  <p class="paper-citation">{badge_html}{citation}</p>
  <p class="paper-links">{links_str}</p>
  <pre class="bibtex-block">{{% raw %}}<code>{raw_bibtex}</code>{{% endraw %}}</pre>
</div>"""


def render_edition_section(edition: str, overview: list, participants: list,
                            raw_entries: dict) -> str:
    lines = [f'<h2>{edition}</h2>', ""]

    lines.append("<h3>Shared Task Overview Papers</h3>")
    lines.append("")
    if overview:
        for e in overview:
            raw = raw_entries.get(e["ID"], "")
            lines.append(render_paper(e, raw, is_overview=True))
            lines.append("")
    else:
        lines.append("<p>Publications to be added.</p>")
        lines.append("")

    lines.append("<h3>Participants&#x2019; Team Papers</h3>")
    lines.append("")
    if participants:
        for e in participants:
            raw = raw_entries.get(e["ID"], "")
            lines.append(render_paper(e, raw))
            lines.append("")
    else:
        lines.append("<p>Publications to be added.</p>")
        lines.append("")

    return "\n".join(lines)


# ── Main ──────────────────────────────────────────────────────────────────────

def main() -> None:
    bib_text = BIB_PATH.read_text(encoding="utf-8")

    parser = BibTexParser(common_strings=True)
    parser.ignore_nonstandard_types = False
    bib_db = bibtexparser.loads(bib_text, parser=parser)

    raw_entries = extract_raw_entries(bib_text)

    # Buckets: edition → {overview: [], participant: []}
    editions_order = ["HIPE-OCRepair-2026", "HIPE-2026", "HIPE-2022", "HIPE-2020"]
    buckets: dict[str, dict[str, list]] = {
        ed: {"overview": [], "participant": []} for ed in editions_order
    }

    unclassified = []
    no_link = []

    for entry in bib_db.entries:
        key = entry.get("ID", "?")
        edition = classify_edition(entry)
        if edition is None:
            unclassified.append(key)
            continue
        category = classify_category(entry)
        buckets[edition][category].append(entry)
        if get_link(entry) is None:
            no_link.append(key)

    # Sort each bucket by first author last name, then year
    def sort_key(e: dict):
        authors = parse_authors(e.get("author", ""))
        first = authors[0] if authors else ""
        # Last name is the last word
        last_name = first.split()[-1] if first else ""
        return (last_name.lower(), e.get("year", ""))

    for ed in editions_order:
        buckets[ed]["overview"].sort(key=sort_key)
        buckets[ed]["participant"].sort(key=sort_key)

    # Build output
    sections = []
    for ed in editions_order:
        ov = buckets[ed]["overview"]
        pa = buckets[ed]["participant"]
        sections.append(render_edition_section(ed, ov, pa, raw_entries))

    body = "\n".join(sections)

    output = f"""\
---
layout: hipe
title: Publications
subtitle: Publications from all HIPE-eval editions.
nav_id: publications
---

<div class="content-wrap">

{body}
</div>

<script>
  (function () {{
    document.querySelectorAll('.bibtex-toggle').forEach(function (btn) {{
      btn.addEventListener('click', function () {{
        var block = btn.closest('.paper-entry').querySelector('.bibtex-block');
        if (!block) return;
        var open = block.classList.toggle('is-open');
        btn.textContent = open ? 'BibTeX \\u25b4' : 'BibTeX \\u25be';
      }});
    }});
  }})();
</script>
"""

    OUT_PATH.write_text(output, encoding="utf-8")
    print(f"Written: {OUT_PATH}")

    if unclassified:
        print("\nWARNING — could not classify into edition:")
        for k in unclassified:
            print(f"  {k}")

    if no_link:
        print("\nWARNING — no doi or url field found:")
        for k in no_link:
            print(f"  no link found for {k}")


if __name__ == "__main__":
    main()
