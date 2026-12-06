"""مولّد تلقائياً — مكتبة microversion_parse لـ APL.

مكتبة microversion_parse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية microversion_parse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MICROVERSION_PARSE_FUNCS = {
    "ميكروفيرسيون_بارس_بارس_فيرسيون_نص": "microversion_parse.parse_version_string",
    "ميكروفيرسيون_بارس_تشيك_ستاندارد_هيدير": "microversion_parse.check_standard_header",
    "ميكروفيرسيون_بارس_تشيك_ليجاسي_هيديرس": "microversion_parse.check_legacy_headers",
    "ميكروفيرسيون_بارس_جلب_فيرسيون": "microversion_parse.get_version",
    "ميكروفيرسيون_بارس_فولد_هيديرس": "microversion_parse.fold_headers",
    "ميكروفيرسيون_بارس_فيرسيون": "microversion_parse.Version",
    "ميكروفيرسيون_بارس_فيرسيون_مدى": "microversion_parse.VersionRange",
    "ميكروفيرسيون_بارس_فيرسيون_مدى_وفيرلابس": "microversion_parse.VersionRange.overlaps",
    "ميكروفيرسيون_بارس_فيرسيون_مطابقات": "microversion_parse.Version.matches",
    "ميكروفيرسيون_بارس_ميدليوار_ميكروفيرسيون_ميدليوار": "microversion_parse.middleware.MicroversionMiddleware",
    "ميكروفيرسيون_بارس_هيديرس_فروم_وسجي_ينفيرون": "microversion_parse.headers_from_wsgi_environ",
    "ميكروفيرسيون_بارس_يكستراكت_فيرسيون": "microversion_parse.extract_version",
}

MICROVERSION_PARSE_CONSTS = {
    "ميكروفيرسيون_بارس_ستاندارد_هيدير": "microversion_parse.STANDARD_HEADER",
    "ميكروفيرسيون_بارس_ميدليوار_TYPE_تشيكينج": "microversion_parse.middleware.TYPE_CHECKING",
    "ميكروفيرسيون_بارس_ينفيرون_HTTP_هيدير_FMT": "microversion_parse.ENVIRON_HTTP_HEADER_FMT",
}

IMPORT_MODULES = ['microversion_parse', 'microversion_parse.middleware']
IMPORT_CHECK = r"(?<![\w.])(?:microversion_parse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MICROVERSION_PARSE_HELP = [
    "# microversion_parse - مكتبة microversion_parse للغة APL",
]

_MICROVERSION_PARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _microversion_parse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MICROVERSION_PARSE_CONSTS:
        return MICROVERSION_PARSE_CONSTS[word]
    if word in MICROVERSION_PARSE_FUNCS:
        return MICROVERSION_PARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MICROVERSION_PARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MICROVERSION_PARSE_TOKEN.sub(_microversion_parse_replace, text)
