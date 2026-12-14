"""Match a typed module name to the label shown in the user's interface."""
from apps.ui.i18n import catalog


def matches_module_name(module, supplied, user=None):
    label = module.display_name
    names = {label}
    translator = catalog(getattr(user, "language", "fr"))
    if translator:
        names.add(translator(label))
    return (supplied or "").strip() in names
