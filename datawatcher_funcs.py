"""مولّد تلقائياً — مكتبة datawatcher لـ APL.

مكتبة datawatcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datawatcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATAWATCHER_FUNCS = {
    "داتاواتشير_داتاواتشير_بيانات_واتشير": "datawatcher.datawatcher.DataWatcher",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_إيقاف": "datawatcher.datawatcher.DataWatcher.stop",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_امسح": "datawatcher.datawatcher.DataWatcher.clear",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_بدء": "datawatcher.datawatcher.DataWatcher.start",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_قيمة_قائمة": "datawatcher.datawatcher.DataWatcher.value_list",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_واتش": "datawatcher.datawatcher.DataWatcher.watch",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_وقت_قائمة": "datawatcher.datawatcher.DataWatcher.time_list",
    "داتاواتشير_داتاواتشير_بيانات_واتشير_ونواتش": "datawatcher.datawatcher.DataWatcher.unwatch",
    "داتاواتشير_داتاواتشير_تاسك": "datawatcher.datawatcher.Task",
    "داتاواتشير_داتاواتشير_تاسك_التالي": "datawatcher.datawatcher.Task.next",
    "داتاواتشير_داتاواتشير_تاسك_امسح": "datawatcher.datawatcher.Task.clear",
}

DATAWATCHER_CONSTS = {
}

IMPORT_MODULES = ['datawatcher', 'datawatcher.datawatcher']
IMPORT_CHECK = r"(?<![\w.])(?:datawatcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATAWATCHER_HELP = [
    "# datawatcher - مكتبة datawatcher للغة APL",
]

_DATAWATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datawatcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATAWATCHER_CONSTS:
        return DATAWATCHER_CONSTS[word]
    if word in DATAWATCHER_FUNCS:
        return DATAWATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATAWATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATAWATCHER_TOKEN.sub(_datawatcher_replace, text)
