"""مولّد تلقائياً — مكتبة clvm_tools_rs لـ APL.

مكتبة clvm_tools_rs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية clvm_tools_rs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLVM_TOOLS_RS_FUNCS = {
    "كلفم_تولس_رس_كلفم_تولس_رس_استدعاء_تول": "clvm_tools_rs.clvm_tools_rs.call_tool",
    "كلفم_تولس_رس_كلفم_تولس_رس_بدء_كلفم_بروجرام": "clvm_tools_rs.clvm_tools_rs.start_clvm_program",
    "كلفم_تولس_رس_كلفم_تولس_رس_تشيك_ديبيندينسيس": "clvm_tools_rs.clvm_tools_rs.check_dependencies",
    "كلفم_تولس_رس_كلفم_تولس_رس_جلب_فيرسيون": "clvm_tools_rs.clvm_tools_rs.get_version",
    "كلفم_تولس_رس_كلفم_تولس_رس_كومبوس_شغّل_فونكتيون": "clvm_tools_rs.clvm_tools_rs.compose_run_function",
    "كلفم_تولس_رس_كلفم_تولس_رس_كومبيل": "clvm_tools_rs.clvm_tools_rs.compile",
    "كلفم_تولس_رس_كلفم_تولس_رس_كومبيل_كلفم": "clvm_tools_rs.clvm_tools_rs.compile_clvm",
    "كلفم_تولس_رس_كلفم_تولس_رس_لاونتش_تول": "clvm_tools_rs.clvm_tools_rs.launch_tool",
}

CLVM_TOOLS_RS_CONSTS = {
}

IMPORT_MODULES = ['clvm_tools_rs', 'clvm_tools_rs.clvm_tools_rs']
IMPORT_CHECK = r"(?<![\w.])(?:clvm_tools_rs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLVM_TOOLS_RS_HELP = [
    "# clvm_tools_rs - مكتبة clvm_tools_rs للغة APL",
]

_CLVM_TOOLS_RS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _clvm_tools_rs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLVM_TOOLS_RS_CONSTS:
        return CLVM_TOOLS_RS_CONSTS[word]
    if word in CLVM_TOOLS_RS_FUNCS:
        return CLVM_TOOLS_RS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLVM_TOOLS_RS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLVM_TOOLS_RS_TOKEN.sub(_clvm_tools_rs_replace, text)
