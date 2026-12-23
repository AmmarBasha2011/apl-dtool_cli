"""مولّد تلقائياً — مكتبة dtool_cli لـ APL.

مكتبة dtool_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dtool_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DTOOL_CLI_FUNCS = {
    "مكتبة_كلي_أساس_داتاسيت_وري_فاليداتيون": "dtool_cli.cli.base_dataset_uri_validation",
    "مكتبة_كلي_بروتو_داتاسيت_وري_فاليداتيون": "dtool_cli.cli.proto_dataset_uri_validation",
    "مكتبة_كلي_بريتي_فيرسيون_نص": "dtool_cli.cli.pretty_version_text",
    "مكتبة_كلي_تكرار_ينتري_بوينتس": "dtool_cli.cli.iter_entry_points",
    "مكتبة_كلي_داتاسيت_وري_فاليداتيون": "dtool_cli.cli.dataset_uri_validation",
    "مكتبة_كلي_ستوراجيبروكير_فاليداتيون": "dtool_cli.cli.storagebroker_validation",
}

DTOOL_CLI_CONSTS = {
    "مكتبة_كلي_إعداد_PATH": "dtool_cli.cli.CONFIG_PATH",
}

IMPORT_MODULES = ['dtool_cli', 'dtool_cli.cli']
IMPORT_CHECK = r"(?<![\w.])(?:dtool_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DTOOL_CLI_HELP = [
    "# dtool_cli - مكتبة dtool_cli للغة APL",
]

_DTOOL_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dtool_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DTOOL_CLI_CONSTS:
        return DTOOL_CLI_CONSTS[word]
    if word in DTOOL_CLI_FUNCS:
        return DTOOL_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DTOOL_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DTOOL_CLI_TOKEN.sub(_dtool_cli_replace, text)
