"""Public names for built-in modules; persisted codes remain stable."""

MODULE_LABELS = {
    "ADMIN": "Pilotis · Administration",
    "BOOKING": "Transvia · Transport",
    "HRPAYROLL": "Talencia · RH & Paie",
    "ACCOUNTING": "Equilibra · Comptabilité",
    "BUSINESS": "Mercantis · Commerce & Stock",
}


def module_label(code, fallback=None):
    """Use the current brand even for records restored from an older backup."""
    return MODULE_LABELS.get(code, fallback if fallback is not None else code)
