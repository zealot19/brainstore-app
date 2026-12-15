"""Construit les manuels utilisateur PDF à partir des sources Markdown.

Usage :
    pip install markdown            # une seule fois
    python build.py fr              # tous les manuels français
    python build.py en 03-transport # un seul manuel anglais

Chaque fichier `<lang>/<nn>-<nom>.md` commence par un bloc d'en-tête :

    ---
    titre: Transvia · Transport
    sous-titre: Manuel utilisateur
    roles: Guichetier, Agent colis, ...
    version: 1.0
    date: 14 décembre 2026
    ---

Conventions de rédaction (voir README.md) : `#` = partie (un rôle),
`##` = une tâche, `###` = sous-section. Les paragraphes qui commencent par
**Objectif**, **Avant de commencer**, **Résultat**, **En cas de problème**
(ou leurs équivalents anglais) reçoivent un style dédié.
Le PDF est imprimé par Chrome (Playwright) : voir `render.cjs`.
"""
import os
import re
import subprocess
import sys
from pathlib import Path

import markdown

HERE = Path(__file__).resolve().parent
OUT = HERE.parent

LABELS = {
    "fr": {"toc": "Sommaire", "version": "Version", "roles": "Destiné à", "page": "Page",
           "blocks": {"Objectif": "goal", "Avant de commencer": "before", "Résultat": "result",
                      "En cas de problème": "trouble", "Astuce": "tip", "Attention": "warn"}},
    "en": {"toc": "Contents", "version": "Version", "roles": "For", "page": "Page",
           "blocks": {"Goal": "goal", "Before you start": "before", "Result": "result",
                      "If something goes wrong": "trouble", "Tip": "tip", "Caution": "warn"}},
}


def parse(path):
    text = path.read_text(encoding="utf-8")
    meta = {}
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if m:
        for line in m.group(1).splitlines():
            k, _, v = line.partition(":")
            meta[k.strip()] = v.strip()
        text = text[m.end():]
    return meta, text


def slug(s):
    s = re.sub(r"<[^>]+>", "", s).lower()
    return re.sub(r"[^a-z0-9]+", "-", s.encode("ascii", "ignore").decode()).strip("-") or "s"


def render(lang, path):
    meta, body = parse(path)
    lab = LABELS[lang]
    html = markdown.markdown(body, extensions=["tables", "attr_list", "sane_lists", "fenced_code"])
    # Blocs Objectif / Avant de commencer / Résultat / En cas de problème
    for word, cls in lab["blocks"].items():
        html = re.sub(rf"<p><strong>{re.escape(word)}\s*:?\s*</strong>", f'<p class="blk {cls}"><strong>{word}</strong>', html)
    # Images : légende sous la capture
    html = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>',
                  r'<figure><img src="\2" alt="\1"><figcaption>\1</figcaption></figure>', html)
    # Sommaire (parties + tâches) et ancres
    toc, used = [], set()

    def anchor(m):
        level, title = int(m.group(1)), m.group(2)
        a = slug(title)
        while a in used:
            a += "-2"
        used.add(a)
        if level <= 2:
            toc.append((level, a, re.sub(r"<[^>]+>", "", title)))
        cls = ' class="part"' if level == 1 else ""
        return f'<h{level} id="{a}"{cls}>{title}</h{level}>'
    html = re.sub(r"<h([1-3])>(.*?)</h\1>", anchor, html)
    task_pages = meta.get("task_pages") == "true"
    if task_pages:
        html = re.sub(r'(<h2 id="[^"]+">.*?)(?=<h[12] |\Z)',
                      r'<section class="task-page">\1</section>', html, flags=re.S)
        # A frequency heading belongs with its first task, not on an empty page.
        html = re.sub(r'(<h1[^>]*>[^<]*</h1>)\s*<section class="task-page">',
                      r'<section class="task-page">\1', html, flags=re.S)
    toc_html = "".join(f'<li class="l{lv}"><a href="#{a}">{t}</a></li>' for lv, a, t in toc)
    css = (HERE / "manual.css").read_text(encoding="utf-8")
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8">
<title>{meta.get('titre', '')} — {meta.get('sous-titre', '')}</title><style>{css}</style></head><body class="{'tasks-edition' if task_pages else ''}">
<section class="cover">
  <div class="brand"><img src="img/brand.png" alt=""><span>BrainStore ERP</span></div>
  <div class="cover-mid">
    <div class="kicker">{meta.get('sous-titre', '')}</div>
    <h1 class="ctitle">{meta.get('titre', '')}</h1>
    <p class="lead">{meta.get('accroche', '')}</p>
  </div>
  <table class="cmeta">
    <tr><th>{lab['roles']}</th><td>{meta.get('roles', '')}</td></tr>
    <tr><th>{lab['version']}</th><td>{meta.get('version', '1.0')} · {meta.get('date', '')}</td></tr>
  </table>
</section>
<nav class="toc"><h2>{lab['toc']}</h2><ol>{toc_html}</ol></nav>
<main>{html}</main></body></html>"""


def main():
    lang = sys.argv[1] if len(sys.argv) > 1 else "fr"
    only = sys.argv[2] if len(sys.argv) > 2 else ""
    (OUT / lang).mkdir(exist_ok=True)
    for src in sorted((HERE / lang).glob("*.md")):
        if only and not src.stem.startswith(only):
            continue
        html_path = HERE / f"_{lang}-{src.stem}.html"
        html_path.write_text(render(lang, src), encoding="utf-8")
        pdf = OUT / lang / f"{src.stem}.pdf"
        subprocess.run(["node", str(HERE / "render.cjs"), str(html_path), str(pdf), LABELS[lang]["page"]], check=True)
        if not os.environ.get("KEEP_HTML"):
            html_path.unlink()
        print("→", pdf.relative_to(OUT))


if __name__ == "__main__":
    main()
