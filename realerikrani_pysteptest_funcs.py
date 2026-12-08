"""مولّد تلقائياً — مكتبة realerikrani_pysteptest لـ APL.

مكتبة realerikrani للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية realerikrani، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

REALERIKRANI_PYSTEPTEST_FUNCS = {
    "ريليريكراني_بيستيبتيست_ماركير_بيتيست_رونتيست_سيتوب": "realerikrani.pysteptest.marker.pytest_runtest_setup",
    "ريليريكراني_بيستيبتيست_ماركير_بيتيست_رونتيست_ماكيريبورت": "realerikrani.pysteptest.marker.pytest_runtest_makereport",
    "ريليريكراني_بيستيبتيست_ماركير_بيتيست_كونفيجور": "realerikrani.pysteptest.marker.pytest_configure",
    "ريليريكراني_بيستيبتيست_ماركير_ينكريمينتال_تيست_تراكير": "realerikrani.pysteptest.marker.IncrementalTestTracker",
    "ريليريكراني_بيستيبتيست_ماركير_ينكريمينتال_تيست_تراكير_هاندل_تيست_ريبورت": "realerikrani.pysteptest.marker.IncrementalTestTracker.handle_test_report",
    "ريليريكراني_بيستيبتيست_ماركير_ينكريمينتال_تيست_تراكير_هاندل_تيست_سيتوب": "realerikrani.pysteptest.marker.IncrementalTestTracker.handle_test_setup",
}

REALERIKRANI_PYSTEPTEST_CONSTS = {
    "ريليريكراني_بيستيبتيست_ماركير_ينكريمينتال_ماركير": "realerikrani.pysteptest.marker.INCREMENTAL_MARKER",
}

IMPORT_MODULES = ['realerikrani', 'realerikrani.pysteptest.marker']
IMPORT_CHECK = r"(?<![\w.])(?:realerikrani)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

REALERIKRANI_PYSTEPTEST_HELP = [
    "# realerikrani_pysteptest - مكتبة realerikrani للغة APL",
]

_REALERIKRANI_PYSTEPTEST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _realerikrani_pysteptest_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in REALERIKRANI_PYSTEPTEST_CONSTS:
        return REALERIKRANI_PYSTEPTEST_CONSTS[word]
    if word in REALERIKRANI_PYSTEPTEST_FUNCS:
        return REALERIKRANI_PYSTEPTEST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def REALERIKRANI_PYSTEPTEST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _REALERIKRANI_PYSTEPTEST_TOKEN.sub(_realerikrani_pysteptest_replace, text)
