"""Collecte les textes français affichés par l'application, pour compléter un catalogue de traduction.

Parcourt, connecté en administrateur, toutes les entrées de menu, chaque écran liste (+ formulaire, fiche,
modification du premier enregistrement), les états, et ajoute les messages d'erreur et les textes de ui.js.
Les nombres et dates deviennent des marqueurs {0}, {1}… Sortie : les textes absents du catalogue."""
import json
import re
from pathlib import Path

from django.core.management.base import BaseCommand
from django.test import Client
from django.urls import reverse

from apps.ui import i18n

NUM = re.compile(r"(?<![\w{])(?:[+−-]?\d[\d   .,/:%-]*\d|[+−-]?\d)(?:\s?(?:%|XAF))?(?![\w}])")
DATE = re.compile(i18n._DATE_LONG.pattern + "|" + i18n._DATE_SHORT.pattern, re.I)
LETTERS = re.compile(r"[A-Za-zÀ-ÿ]{2,}")


def generalise(s):
    s = " ".join(s.split())
    s = re.sub(r"«[^»]*»", "« \x00 »", s)
    s = re.sub(r"\{[a-z_]+\}|\{\d+\}", "\x00", s)
    s = DATE.sub("\x00", s)
    s = NUM.sub("\x00", s)
    n = 0
    out = []
    for ch in s:
        if ch == "\x00":
            out.append("{%d}" % n)
            n += 1
        else:
            out.append(ch)
    return "".join(out), n


def harvest(body, found):
    for i, part in enumerate(i18n._TOKENS.split(body)):
        if not part:
            continue
        if i % 2 == 0:
            add(part, found)
            continue
        if part.startswith("<") and not part.lower().startswith(("<script", "<style", "<!--", "<textarea")):
            for m in i18n._ATTR.finditer(part):
                add(m.group(2), found)
            for m in i18n._JSON_ATTR.finditer(part):
                try:
                    for it in json.loads(__import__("html").unescape(m.group(2))):
                        for k in ("label", "confirm", "t"):
                            if isinstance(it, dict) and isinstance(it.get(k), str):
                                add(it[k], found)
                except ValueError:
                    pass
        elif part.lower().startswith("<script"):
            for m in re.finditer(r'(["`])((?:(?!\1).){3,160}?)\1', part):
                t = m.group(2)
                if LETTERS.search(t) and re.search(r"[éèàùçêâîôû]|\b(le|la|les|de|du|des|un|une|et|à)\b", t) and "${" not in t and "<" not in t:
                    add(t, found)


def add(text, found):
    import html as H
    t = " ".join(H.unescape(text).split())
    if not t or not LETTERS.search(t) or len(t) > 400:
        return
    g, n = generalise(t)
    found[g] = n


class Command(BaseCommand):
    help = "Liste les textes à traduire (absents de locale/<langue>.json)."

    def add_arguments(self, p):
        p.add_argument("--lang", default="en")
        p.add_argument("--user", default="admin")
        p.add_argument("--password", default="Brainstore@2026")
        p.add_argument("--out", default="")

    def handle(self, *a, lang, user, password, out, **o):
        from config.urls import SCREENS
        from apps.ui.registry import ENTRIES
        from apps.core.errors import MESSAGES
        from apps.core.models import Company
        from apps.iam.models import User
        found = {}
        c = Client()
        c.post("/connexion/", {"username": user, "password": password})
        u = User.objects.get(username=user)
        H = {"HTTP_X_REQUESTED_WITH": "fetch"}
        urls = []
        for e in ENTRIES:
            try:
                urls.append((e.url, {}))
                if any(x in e.url for x in ("/etats/", "/statisti", "/rapports/")):
                    urls.append((e.url + "?go=1", {}))  # états générés
            except Exception:  # noqa: BLE001
                pass
        for extra in ("/commerce/point-de-vente/", "/rh/dossier/", "/moi/messagerie/", "/moi/calendrier/"):
            urls.append((extra, {}))
        req = type("R", (), {"company": u.company, "user": u, "GET": {}, "branch": None})()
        for s in SCREENS:
            for name in ("list", "new"):
                try:
                    urls.append((reverse(f"{s.id}-{name}"), H if name != "list" else {}))
                except Exception:  # noqa: BLE001
                    pass
            try:
                obj = s.get_queryset(req).first()
            except Exception:  # noqa: BLE001
                obj = None
            if obj is not None:
                for name in ("detail", "edit"):
                    urls.append((reverse(f"{s.id}-{name}", args=[obj.pk]), H))
        anon = Client()
        for url in ("/connexion/", "/mot-de-passe/oublie/"):
            r = anon.get(url)
            if r.status_code == 200:
                harvest(r.content.decode(), found)
        for url, h in urls:
            try:
                r = c.get(url, **h)
            except Exception as ex:  # noqa: BLE001
                self.stderr.write(f"! {url} : {ex}")
                continue
            if r.status_code == 200 and "text/html" in r.get("Content-Type", ""):
                harvest(r.content.decode(), found)
        for v in MESSAGES.values():
            add(str(v), found)
        js = (Path(__file__).resolve().parents[2] / "static/ui/ui.js").read_text(encoding="utf-8")
        harvest("<script>" + js + "</script>", found)
        for p in Path(__file__).resolve().parents[3].glob("*/templates/**/*.html"):
            for m in re.finditer(r"<script>(.*?)</script>", p.read_text(encoding="utf-8"), re.S):
                harvest("<script>" + m.group(1) + "</script>", found)
        # On ne garde que les textes de l'application (présents dans le code), pas les données (noms, codes, plan de comptes…)
        root = Path(__file__).resolve().parents[3]
        corpus = []
        for f in list(root.glob("*/templates/**/*.html")) + list(root.glob("*/*.py")) + list(root.glob("*/static/ui/*.js")):
            if "migrations" in f.parts or "tests" in f.parts:
                continue
            corpus.append(f.read_text(encoding="utf-8"))
        corpus = __import__("html").unescape("\n".join(corpus))
        corpus_n = " ".join(corpus.split())

        def in_source(k):
            frags = [x.strip(" ·:—,()") for x in re.split(r"\{\d+\}|«[^»]*»", k)]
            frags = [x for x in frags if len(x) >= 3 and LETTERS.search(x)]
            return bool(frags) and all(x in corpus_n for x in frags)
        expanded = {}
        for k, n in found.items():
            pieces = [k] if " · " not in k else [p.strip() for p in k.split(" · ")]
            for piece in pieces:
                if LETTERS.search(piece) and in_source(piece):
                    g, m = generalise(piece)
                    expanded[g] = m
        found = expanded
        t = i18n.catalog(lang)
        missing = {}
        for k, n in sorted(found.items()):
            probe = k
            for i in range(n):
                probe = probe.replace("{%d}" % i, "7")
            if t is not None and (t(probe) != probe):
                continue
            missing[k] = n
        data = {"total": len(found), "missing": len(missing), "strings": sorted(missing)}
        txt = json.dumps(data, ensure_ascii=False, indent=1)
        if out:
            Path(out).write_text(txt, encoding="utf-8")
        self.stdout.write(f"{len(found)} textes, {len(missing)} à traduire")
