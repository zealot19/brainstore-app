"""Barèmes par tranches (§11.3) : progressif (Σ tranches × taux) ou forfaitaire (indice)."""
from decimal import ROUND_HALF_UP, Decimal

from apps.core.errors import BusinessError

INF = 999999999


def clean_brackets(rows):
    """Trie et contrôle : bornes croissantes, continuité (de = à précédent + 1), pas de chevauchement."""
    out = []
    for r in rows:
        if r.get("low") in ("", None) and r.get("high") in ("", None):
            continue
        low, high = int(r.get("low") or 0), int(r.get("high") or INF)
        if high < low:
            raise BusinessError("SCALE_BRACKETS", detail=f"tranche {low} → {high} inversée")
        out.append({"low": low, "high": high, "rate": float(r.get("rate") or 0), "fixed": int(r.get("fixed") or 0)})
    out.sort(key=lambda b: b["low"])
    for a, b in zip(out, out[1:]):
        if b["low"] <= a["high"]:
            raise BusinessError("SCALE_BRACKETS", detail=f"chevauchement entre {a['high']} et {b['low']}")
        if b["low"] != a["high"] + 1:
            raise BusinessError("SCALE_BRACKETS", detail=f"trou entre {a['high']} et {b['low']}")
    return out


def apply(brackets, x):
    x = Decimal(x)
    if all(float(b.get("rate") or 0) == 0 for b in brackets):  # forfaitaire
        for b in brackets:
            if b["low"] <= x <= b["high"]:
                return Decimal(b.get("fixed") or 0)
        return Decimal(0)
    total = Decimal(0)
    for b in brackets:
        start = Decimal(b["low"] - 1 if b["low"] > 0 else 0)
        if x > start:
            total += (min(x, Decimal(b["high"])) - start) * Decimal(str(b["rate"])) / 100
    return total


def r0(x):
    """Arrondi au franc, demi vers le haut (XAF sans décimales)."""
    return int(Decimal(x).quantize(Decimal(1), ROUND_HALF_UP))
