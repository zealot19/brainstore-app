"""Langues de l'application.

Les écrans sont écrits en français (langue source). Le traducteur s'applique au rendu :
- l'interface suit la langue de l'utilisateur (sélecteur de la barre du haut, enregistré dans son profil) ;
- les documents imprimables (zones `.paper`, tickets `.tkt80`, éléments `[data-doc]`) suivent la langue des
  documents fixée dans Administration › Paramétrage, quelle que soit la langue de l'interface.

Catalogue : `locale/<langue>.json` = {"exact": {français: traduction}, "patterns": [[modèle, traduction]]} où un modèle
contient des marqueurs {0}, {1}… (nombres, codes, noms) repris dans la traduction. Les dates sont traduites à part.
Le même catalogue sert le navigateur (textes produits par JavaScript, messages, dialogues)."""
import html
import json
import re
from functools import lru_cache
from pathlib import Path

from django.conf import settings

LANGS = [("fr", "Français"), ("en", "English")]
SOURCE = "fr"
LOCALE_DIR = Path(settings.BASE_DIR) / "locale"


def norm(code):
    """'en-GB' → 'en' ; valeur inconnue → langue source."""
    c = (code or "").split("-")[0].lower()
    return c if c in dict(LANGS) else SOURCE


def catalog(lang):
    """Traducteur de la langue (None pour le français) ; rechargé quand le fichier du catalogue change."""
    p = LOCALE_DIR / f"{lang}.json"
    if lang == SOURCE or not p.exists():
        return None
    return _load(lang, p.stat().st_mtime)


@lru_cache(maxsize=8)
def _load(lang, mtime):
    data = json.loads((LOCALE_DIR / f"{lang}.json").read_text(encoding="utf-8"))
    return Translator(data.get("exact", {}), data.get("patterns", []), lang)


_SLOT = re.compile(r"\{(\d+)\}")


def compile_pattern(src):
    """'{0} écriture(s) validée(s)' → regex ancrée avec un groupe par marqueur."""
    parts, pos, rx = [], 0, "^"
    for m in _SLOT.finditer(src):
        rx += re.escape(src[pos:m.start()]) + r"(.+?)"
        pos = m.end()
    rx += re.escape(src[pos:]) + "$"
    return re.compile(rx, re.S)


def quoted_slots(src):
    """Marqueurs libres, repris tels quels : entre guillemets (« {0} ») ou identifiant d'utilisateur (« par {0} »)."""
    rx = r"[«“\"]\s?\{(\d+)\}\s?[»”\"]|\bpar \{(\d+)\}"
    return {int(m.group(1) or m.group(2)) for m in re.finditer(rx, src)}


# Mot français en minuscules (« de », « sociale »…) : un marqueur qui en contient et reste intraduit révèle une
# phrase ordinaire prise par un motif trop large (« Caisse {0} » sur « Caisse Nationale de Prévoyance Sociale »).
_FR_WORD = re.compile(r"(?<![\w])[a-zàâçéèêëîïôûùüÿœ]{2,}(?![\w])")
_UNITS = {"kg", "km", "min", "mm", "cm", "px", "ml", "mo", "go", "ko", "xaf", "eur", "usd", "sms"}


_STOP = {"de", "du", "des", "la", "le", "les", "et", "au", "aux", "en", "sur", "pour", "par", "un", "une", "dans", "avec"}
# Un seul jeton contenant . _ ou @ : identifiant, adresse ou code (« qa.mog.agent », « a@b.cm »), jamais une phrase.
_IDENTIFIER = re.compile(r"[\w.@+-]*[._@][\w.@+-]*")


def _prose(v, english=frozenset()):
    """Phrase française : mot-outil, plusieurs mots en minuscules ou mot accentué (« bénéfice ») ; un identifiant
    isolé (« admin ») n'en est pas une, ni un texte déjà anglais (« 3 days, 2 hours » de Django)."""
    if _IDENTIFIER.fullmatch(v.strip()):
        return False
    words = [w for w in _FR_WORD.findall(v) if w not in _UNITS and (w not in english or w in _STOP)]
    return bool(words) and (len(words) >= 2 or any(w in _STOP for w in words) or any(not w.isascii() for w in words))


FR_MONTHS_SHORT = {"janv.": "Jan", "févr.": "Feb", "mars": "Mar", "avr.": "Apr", "mai": "May", "juin": "Jun", "juil.": "Jul",
                   "août": "Aug", "sept.": "Sep", "oct.": "Oct", "nov.": "Nov", "déc.": "Dec"}
FR_MONTHS = {"janvier": "January", "février": "February", "mars": "March", "avril": "April", "mai": "May", "juin": "June",
             "juillet": "July", "août": "August", "septembre": "September", "octobre": "October", "novembre": "November",
             "décembre": "December"}
FR_DAYS = {"lundi": "Monday", "mardi": "Tuesday", "mercredi": "Wednesday", "jeudi": "Thursday", "vendredi": "Friday",
           "samedi": "Saturday", "dimanche": "Sunday"}
_DATE_SHORT = re.compile(r"\b(\d{1,2}) (" + "|".join(re.escape(m) for m in FR_MONTHS_SHORT) + r")(?=[\s,.;)]|$)( \d{4})?")
_DATE_LONG = re.compile(r"\b(?:(" + "|".join(FR_DAYS) + r") )?(\d{1,2}) (" + "|".join(FR_MONTHS) + r")( \d{4})?\b", re.I)
_MONTH_YEAR = re.compile(r"\b(" + "|".join(FR_MONTHS) + r") (\d{4})\b", re.I)


FR_WEEKDAYS_SHORT = {"lun.": "Mon", "mar.": "Tue", "mer.": "Wed", "jeu.": "Thu", "ven.": "Fri", "sam.": "Sat", "dim.": "Sun"}
_WEEKDAY_LIST = re.compile(r"^(?:lun|mar|mer|jeu|ven|sam|dim)\.(?:, (?:lun|mar|mer|jeu|ven|sam|dim)\.)*$")
# Nombres affichés à la française (1 234 567,5) → anglais (1,234,567.5) ; pas de chiffre collé avant/après
_NUM = re.compile(r"(?<![\d.,/:])(?<!\d-)(\d{1,3}(?:[ \u202f\u00a0]\d{3})+(?:,\d+)?|\d+,\d+)(?![\d/:]|,\d)")
_NUM_PCT = re.compile(r"(\d) %")


class Translator:
    """Catalogue : clés « texte » ou « texte|contexte » (le contexte vient des attributs data-ctx englobants)."""

    def __init__(self, exact, patterns, lang):
        self.lang = lang
        self.exact = {self.key(k): v for k, v in exact.items() if v}
        self.patterns = []
        for k, v in patterns:
            if v:
                src, _, ctx = k.partition("|")
                self.patterns.append((compile_pattern(src), v, ctx or None, quoted_slots(src)))
        self.patterns.sort(key=lambda p: p[2] is None)  # motifs contextuels d'abord
        # Vocabulaire anglais du catalogue : un marqueur fait de ces mots est déjà traduit, pas du français resté
        self.english = frozenset(w.lower() for v in list(self.exact.values()) + [p[1] for p in self.patterns]
                                 for w in re.findall(r"[A-Za-z]{2,}", v))
        self.cache = {}

    @staticmethod
    def key(s):
        return " ".join(s.split())

    def dates(self, s):
        if self.lang != "en":
            return s
        if _WEEKDAY_LIST.match(s):
            return ", ".join(FR_WEEKDAYS_SHORT[d] for d in s.split(", "))
        s = _DATE_LONG.sub(lambda m: (FR_DAYS[m.group(1).lower()] + " " if m.group(1) else "") +
                           f"{FR_MONTHS[m.group(3).lower()]} {int(m.group(2))}" + (f",{m.group(4)}" if m.group(4) else ""), s)
        s = _DATE_SHORT.sub(lambda m: f"{int(m.group(1))} {FR_MONTHS_SHORT[m.group(2)]}" + (m.group(3) or ""), s)
        return _MONTH_YEAR.sub(lambda m: f"{FR_MONTHS[m.group(1).lower()]} {m.group(2)}", s)

    def numbers(self, s):
        if self.lang != "en" or not any(c.isdigit() for c in s):
            return s
        s = _NUM.sub(lambda m: re.sub(r"[ \u202f\u00a0]", ",", m.group(1).replace(",", ".")), s)
        return _NUM_PCT.sub(r"\1%", s)

    def __call__(self, text, ctx=()):
        """Traduit un segment (espaces de bord conservés) ; inchangé s'il est inconnu."""
        if not text or not text.strip():
            return text
        core = text.strip()
        ck = (core, ctx)
        if ck in self.cache:
            out = self.cache[ck]
        else:
            out = self._one(core, ctx)
            self.cache[ck] = out
        if out == core:
            return text
        lead = text[:len(text) - len(text.lstrip())]
        trail = text[len(text.rstrip()):]
        return lead + out + trail

    def _one(self, core, ctx=()):
        k = self.key(core)
        for c in ctx:
            if f"{k}|{c}" in self.exact:
                return self.exact[f"{k}|{c}"]
        if k in self.exact:
            return self.exact[k]
        for rx, tpl, pctx, quoted in self.patterns:
            if pctx is not None and pctx not in ctx:
                continue
            m = rx.match(k)
            if not m or any(sep in g for g in m.groups() for sep in (" · ", " — ")):
                continue
            vals = [self(g, ctx) for g in m.groups()]
            if any(i not in quoted and v == g and (_prose(g, self.english) or
                                                   (g[:1].islower() and not _IDENTIFIER.fullmatch(g.strip())
                                                    and g.split()[0].strip(",.;:") not in self.english))
                   for i, (g, v) in enumerate(zip(m.groups(), vals))):
                continue  # traduction partielle : on préfère laisser la phrase entière en français
            return _SLOT.sub(lambda x: vals[int(x.group(1))] if int(x.group(1)) < len(vals) else x.group(0), tpl)
        for sep in (" · ", " — ", " : "):  # fragments assemblés par les gabarits : traduits un à un
            if sep in k:
                parts = k.split(sep)
                tr = [self(p, ctx) for p in parts]
                if tr == parts or any(a == b and a[:1].islower() and _prose(a, self.english) for a, b in zip(parts, tr)):
                    continue  # suite de phrase restée française : pas de traduction partielle
                return (": " if sep == " : " and self.lang == "en" else sep).join(tr)
        d = self.numbers(self.dates(k))
        return d if d != k else core

    def js(self):
        return {"lang": self.lang, "exact": self.exact,
                "patterns": [[rx.pattern, tpl, c, sorted(q)] for rx, tpl, c, q in self.patterns]}


# ─── HTML ───────────────────────────────────────────────────────────────────
_TOKENS = re.compile(r"(<script\b.*?</script>|<style\b.*?</style>|<!--.*?-->|<textarea\b.*?</textarea>|<[^>]+>)", re.S | re.I)
_TAG = re.compile(r"^<\s*(/?)\s*([a-zA-Z0-9-]+)")
_ATTR = re.compile(r'(\s(?:placeholder|title|aria-label|alt|data-confirm|data-text|data-ask|data-ok|data-toast|label)=")([^"]*)(")')
_JSON_ATTR = re.compile(r"""(\sdata-(?:bulk|messages)=')([^']*)(')""")
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "param", "source", "track", "wbr"}
DOC_MARK = re.compile(r'class="[^"]*\b(paper|tkt80)\b|\sdata-doc\b')


def _tr_text(t, seg, ctx=()):
    raw = html.unescape(seg)
    out = t(raw, ctx)
    return seg if out == raw else html.escape(out, quote=False)


def _tr_attrs(t, tag, ctx=()):
    tag = _ATTR.sub(lambda m: m.group(1) + html.escape(t(html.unescape(m.group(2)), ctx), quote=True) + m.group(3), tag)

    def js(m):
        try:
            data = json.loads(html.unescape(m.group(2)))
        except ValueError:
            return m.group(0)
        for item in data if isinstance(data, list) else []:
            if isinstance(item, dict):
                for k in ("label", "confirm", "t"):
                    if isinstance(item.get(k), str):
                        item[k] = t(item[k])
        return m.group(1) + html.escape(json.dumps(data, ensure_ascii=False), quote=False).replace("'", "&#x27;") + m.group(3)
    return _JSON_ATTR.sub(js, tag)


_CTX = re.compile(r'\sdata-ctx="([^"]+)"')


_CONTROLS = re.compile(r"<(input|select|textarea|form|button)\b", re.I)
_IDS = re.compile(r'\s(id|for|aria-labelledby)="[^"]*"')


def _mark(zone_html, cls):
    """Ajoute une classe à la balise ouvrante d'une zone de document."""
    head, sep, rest = zone_html.partition(">")
    if 'class="' in head:
        head = head.replace('class="', f'class="{cls} ', 1)
    else:
        head += f' class="{cls}"'
    return head + sep + rest


def translate_html(body, ui, doc, base_ctx=()):
    """`ui` / `doc` : traducteurs (None = français) ; `data-ctx` lève les ambiguïtés.

    Zones de document (.paper, .tkt80, [data-doc]) : à l'écran dans la langue de l'interface, à l'impression dans
    la langue des documents (copie réservée à l'impression quand les deux langues diffèrent). Une zone contenant des
    champs de saisie est un écran de travail : langue de l'interface seulement (ses vues d'impression font foi)."""
    if ui is None and doc is None:
        return body
    out, stack = [], []  # stack : (balise, contextes)
    zone_buf, zone_depth = None, 0

    def ctx_now():
        if any(cs == ("__notr__",) for _, cs in stack):
            return None
        return tuple(c for _, cs in reversed(stack) for c in cs) + tuple(base_ctx)

    def flush_zone(raw, ctx):
        screen = _translate_flat(raw, ui, ctx)
        if ui is doc or _CONTROLS.search(raw):
            return screen
        printed = _IDS.sub("", _translate_flat(raw, doc, ctx))
        return _mark(screen, "i18n-scr") + _mark(printed, "i18n-prt")

    for i, part in enumerate(_TOKENS.split(body)):
        if not part:
            continue
        if zone_buf is not None:
            zone_buf.append(part)
        if i % 2 == 0 or not part.startswith("<") or part[:10].lower().startswith(("<script", "<style", "<!--", "<textarea")):
            if zone_buf is None:
                if i % 2 == 0:
                    ctx = ctx_now()
                    out.append(_tr_text(ui, part, ctx) if ui and ctx is not None else part)
                else:
                    out.append(part)
            continue
        m = _TAG.match(part)
        if not m:
            if zone_buf is None:
                out.append(part)
            continue
        closing, name = m.group(1) == "/", m.group(2).lower()
        if closing:
            while stack:
                if stack.pop()[0] == name:
                    break
            if zone_buf is not None and len(stack) < zone_depth:
                out.append(flush_zone("".join(zone_buf), zone_ctx))
                zone_buf = None
            elif zone_buf is None:
                out.append(part)
            continue
        cm = _CTX.search(part)
        entry = (name, ("__notr__",) if ' translate="no"' in part else tuple(cm.group(1).split()) if cm else ())
        void = name in VOID or part.endswith("/>")
        if zone_buf is None and DOC_MARK.search(part) and not void:
            stack.append(entry)
            zone_buf, zone_depth, zone_ctx = [part], len(stack), ctx_now() or ()
            continue
        if not void:
            stack.append(entry)
        if zone_buf is None:
            ctx = ctx_now()
            if void:
                stack.append(entry)
                ctx = ctx_now()
                stack.pop()
            out.append(_tr_attrs(ui, part, ctx) if ui and ctx is not None else part)
    if zone_buf is not None:  # zone non refermée : rendue telle quelle à l'écran
        out.append(_translate_flat("".join(zone_buf), ui, zone_ctx))
    return "".join(out)


def _translate_flat(raw, t, base_ctx):
    """Traduit un fragment avec un seul traducteur (pas de distinction de zone)."""
    if t is None:
        return raw
    out, stack = [], []
    for i, part in enumerate(_TOKENS.split(raw)):
        if not part:
            continue
        notr = any(cs == ("__notr__",) for _, cs in stack)
        ctx = tuple(c for _, cs in reversed(stack) for c in cs) + tuple(base_ctx)
        if i % 2 == 0:
            out.append(part if notr else _tr_text(t, part, ctx))
            continue
        m = _TAG.match(part)
        if not part.startswith("<") or part[:10].lower().startswith(("<script", "<style", "<!--", "<textarea")) or not m:
            out.append(part)
            continue
        closing, name = m.group(1) == "/", m.group(2).lower()
        if closing:
            while stack:
                if stack.pop()[0] == name:
                    break
            out.append(part)
            continue
        cm = _CTX.search(part)
        entry = (name, ("__notr__",) if ' translate="no"' in part else tuple(cm.group(1).split()) if cm else ())
        if name not in VOID and not part.endswith("/>"):
            stack.append(entry)
            ctx2 = tuple(c for _, cs in reversed(stack) for c in cs) + tuple(base_ctx)
            notr = any(cs == ("__notr__",) for _, cs in stack)
        else:
            ctx2 = ctx + entry[1]
        out.append(part if notr else _tr_attrs(t, part, ctx2))
    return "".join(out)


def translate_json(data, t):
    if t is None:
        return data
    for k in ("error", "toast", "message"):
        if isinstance(data.get(k), str):
            data[k] = t(data[k])
    return data


def translate_csv(text, t):
    """Export CSV : traduit les cellules de texte (en-têtes, libellés) ; les nombres restent bruts."""
    import csv
    import io
    delim = ";" if text.split("\n", 1)[0].count(";") >= text.split("\n", 1)[0].count(",") else ","
    rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    buf = io.StringIO()
    w = csv.writer(buf, delimiter=delim, lineterminator="\r\n")
    for row in rows:
        w.writerow([c if any(ch.isdigit() for ch in c) or not c.strip() else t(c) for c in row])
    return buf.getvalue()
