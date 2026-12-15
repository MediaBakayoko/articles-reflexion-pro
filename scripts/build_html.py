#!/usr/bin/env python3
"""Construit le HTML stylise (format papier academique 2 colonnes) depuis un
article Markdown. Le PDF est ensuite genere via le navigateur Chromium (CDP
Page.printToPDF), pas via weasyprint (indisponible sur Windows sans GTK)."""
import re
import sys
import markdown

CSS_STYLE = """
@page {
    size: Letter;
    margin: 1.9cm 1.6cm 1.9cm 1.6cm;
}
body {
    font-family: 'Georgia', 'Times New Roman', serif;
    font-size: 9.3pt;
    line-height: 1.33;
    color: #1a1a1a;
    margin: 0;
}
.title-block {
    text-align: center;
    margin-bottom: 0.3cm;
}
.title-block h1 {
    font-size: 17pt;
    font-weight: bold;
    margin: 0 0 0.35cm 0;
    line-height: 1.25;
}
.title-block .author {
    font-size: 11pt;
    margin: 0.1cm 0;
}
.title-block .affil {
    font-size: 9.5pt;
    color: #333;
    margin: 0.05cm 0;
}
.title-block .date {
    font-size: 9.5pt;
    color: #333;
    margin: 0.15cm 0 0.4cm 0;
}
.abstract-block {
    margin: 0.3cm 0 0.6cm 0;
}
.abstract-block .abstract-title {
    font-weight: bold;
    font-style: italic;
    font-size: 9.5pt;
}
.abstract-block p {
    font-size: 9pt;
    font-style: italic;
    text-align: justify;
    margin-top: 0.1cm;
}
.columns {
    column-count: 2;
    column-gap: 0.75cm;
    text-align: justify;
}
.columns h2 {
    font-size: 10.5pt;
    font-weight: bold;
    margin: 0.45cm 0 0.15cm 0;
    break-after: avoid;
}
.columns h3 {
    font-size: 9.8pt;
    font-weight: bold;
    margin: 0.3cm 0 0.1cm 0;
    break-after: avoid;
}
.columns p {
    margin: 0 0 0.22cm 0;
    orphans: 3;
    widows: 3;
}
.columns ol, .columns ul {
    padding-left: 0.45cm;
    margin: 0.1cm 0 0.22cm 0;
}
.columns li {
    margin-bottom: 0.12cm;
}
.columns sup {
    font-size: 7pt;
}
hr {
    border: none;
    border-top: 0.5pt solid #999;
    margin: 0.3cm 0;
}
.refs h2 {
    font-size: 9.5pt;
}
.refs ol, .refs p {
    font-size: 7.3pt;
    line-height: 1.25;
}
.refs li {
    margin-bottom: 0.14cm;
    text-align: left;
}
strong { font-weight: bold; }
em { font-style: italic; }
"""

def parse_front_matter(md_text):
    lines = md_text.strip().split("\n")
    title = lines[0].lstrip("# ").strip()
    author_line = ""
    affil_line = ""
    date_line = ""
    abstract = ""
    body_start = 0
    i = 1
    months = ["janvier","fevrier","février","mars","avril","mai","juin","juillet",
              "aout","août","septembre","octobre","novembre","decembre","décembre",
              "january","february","march","april","june","july","august",
              "september","october","november","december"]
    while i < len(lines):
        l = lines[i].strip()
        if l.startswith("### "):
            author_line = l.lstrip("# ").strip()
        elif l.startswith("**Resume**") or l.startswith("**Résumé**") or l.startswith("**Abstract**"):
            j = i + 1
            abs_lines = []
            while j < len(lines) and not lines[j].strip().startswith("## "):
                if lines[j].strip():
                    abs_lines.append(lines[j].strip())
                j += 1
            abstract = " ".join(abs_lines)
            body_start = j
            break
        elif l and not affil_line and not l.startswith("#"):
            if any(m in l.lower() for m in months) and any(c.isdigit() for c in l):
                date_line = l
            else:
                affil_line = l
        i += 1
    body = "\n".join(lines[body_start:])
    return title, author_line, affil_line, date_line, abstract, body

def split_refs(body):
    # Garder les Remerciements dans le corps principal, ne separer que les References
    for marker in ["\n### References", "\n### Références"]:
        if marker in body:
            main, refs = body.split(marker, 1)
            return main, refs
    return body, ""

def build_html(md_path):
    with open(md_path, encoding="utf-8") as f:
        text = f.read()
    title, author, affil, date, abstract, body = parse_front_matter(text)
    main_body, refs_body = split_refs(body)

    is_english = "_EN.md" in md_path or md_path.endswith("_EN.md")
    abstract_label = "Abstract" if is_english else "Résumé"
    refs_label = "References" if is_english else "Références"

    main_html = markdown.markdown(main_body, extensions=["extra", "sane_lists"])
    refs_html = markdown.markdown(f"### {refs_label}\n" + refs_body, extensions=["extra"]) if refs_body else ""

    html = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS_STYLE}</style></head>
<body>
<div class="title-block">
  <h1>{title}</h1>
  <p class="author">{author}</p>
  <p class="affil">{affil}</p>
  <p class="date">{date}</p>
</div>
<div class="abstract-block">
  <span class="abstract-title">{abstract_label}</span>
  <p>{abstract}</p>
</div>
<div class="columns">
{main_html}
</div>
<div class="columns refs">
{refs_html}
</div>
</body></html>"""
    return html

if __name__ == "__main__":
    html = build_html(sys.argv[1])
    with open(sys.argv[2], "w", encoding="utf-8") as f:
        f.write(html)
    print(f"HTML genere: {sys.argv[2]}")
