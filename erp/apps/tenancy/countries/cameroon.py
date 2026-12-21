"""Versioned operational defaults, without certifying statutory rates."""
PROFILE = {
    "code": "CM", "name": "Cameroun", "version": "CM-2026-12-21.1",
    "calling_code": "+237", "national_digits": 9,
    "currency": "XAF", "currency_name": "Franc CFA (BEAC)",
    "timezone": "Africa/Douala", "default_language": "fr-FR",
    "languages": ["fr-FR", "en-GB"], "date_format": "DD/MM/YYYY",
    "accounting_framework": "SYSCOHADA", "statutory_review": "REQUIRED",
    "sector_defaults": [],
    "references": [
        "https://www.itu.int/dms_pub/itu-t/oth/02/02/T02020000240001PDFE.pdf",
        "https://www.art.cm/fr/content/plan-national-de-num%C3%A9rotation-0",
    ],
}
