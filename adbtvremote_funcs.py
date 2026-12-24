"""مولّد تلقائياً — مكتبة adbtvremote لـ APL.

مكتبة adbtvremote للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbtvremote، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBTVREMOTE_FUNCS = {
    "ادب_تي_في_ريموت_اب_ريموت_اب": "adbtvremote.app.RemoteApp",
    "ادب_تي_في_ريموت_اب_ريموت_اب_افتح_نص_مودال": "adbtvremote.app.RemoteApp.open_text_modal",
    "ادب_تي_في_ريموت_اب_ريموت_اب_بتن": "adbtvremote.app.RemoteApp.btn",
    "ادب_تي_في_ريموت_اب_ريموت_اب_بويلد_ريموت": "adbtvremote.app.RemoteApp.build_remote",
    "ادب_تي_في_ريموت_اب_ريموت_اب_بيند_مفاتيح": "adbtvremote.app.RemoteApp.bind_keys",
    "ادب_تي_في_ريموت_اب_ريموت_اب_توجل_كونيكتيون": "adbtvremote.app.RemoteApp.toggle_connection",
    "ادب_تي_في_ريموت_اب_ريموت_اب_ديسكونيكت": "adbtvremote.app.RemoteApp.disconnect",
    "ادب_تي_في_ريموت_اب_ريموت_اب_سينتير_نافذة": "adbtvremote.app.RemoteApp.center_window",
    "ادب_تي_في_ريموت_اب_ريموت_اب_سيند_مفتاح": "adbtvremote.app.RemoteApp.send_key",
    "ادب_تي_في_ريموت_اب_ريموت_اب_شغّل_ادب_اسينك": "adbtvremote.app.RemoteApp.run_adb_async",
    "ادب_تي_في_ريموت_اب_ريموت_اب_كونيكت": "adbtvremote.app.RemoteApp.connect",
    "ادب_تي_في_ريموت_اب_مين": "adbtvremote.app.main",
    "ادب_تي_في_ريموت_اب_يملك_ادب": "adbtvremote.app.has_adb",
}

ADBTVREMOTE_CONSTS = {
    "ادب_تي_في_ريموت_اب_ADB_PATH": "adbtvremote.app.ADB_PATH",
    "ادب_تي_في_ريموت_اب_LOG_FILE": "adbtvremote.app.LOG_FILE",
    "ادب_تي_في_ريموت_اب_LOG_LEVEL": "adbtvremote.app.LOG_LEVEL",
    "ادب_تي_في_ريموت_اب_USE_ADB_SHELL": "adbtvremote.app.USE_ADB_SHELL",
}

IMPORT_MODULES = ['adbtvremote', 'adbtvremote.app']
IMPORT_CHECK = r"(?<![\w.])(?:adbtvremote)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBTVREMOTE_HELP = [
    "# adbtvremote - مكتبة adbtvremote للغة APL",
]

_ADBTVREMOTE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbtvremote_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBTVREMOTE_CONSTS:
        return ADBTVREMOTE_CONSTS[word]
    if word in ADBTVREMOTE_FUNCS:
        return ADBTVREMOTE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBTVREMOTE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBTVREMOTE_TOKEN.sub(_adbtvremote_replace, text)
