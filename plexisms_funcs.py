"""مولّد تلقائياً — مكتبة plexisms لـ APL.

مكتبة plexisms للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plexisms، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLEXISMS_FUNCS = {
    "بليكسيسمس_كلينت_OTP": "plexisms.client.OTP",
    "بليكسيسمس_كلينت_OTP_سيند": "plexisms.client.OTP.send",
    "بليكسيسمس_كلينت_OTP_فيريفي": "plexisms.client.OTP.verify",
    "بليكسيسمس_كلينت_اكاونت": "plexisms.client.Account",
    "بليكسيسمس_كلينت_اكاونت_بالانك": "plexisms.client.Account.balance",
    "بليكسيسمس_كلينت_كلينت": "plexisms.client.Client",
    "بليكسيسمس_كلينت_ميساجيس": "plexisms.client.Messages",
    "بليكسيسمس_كلينت_ميساجيس_إنشاء": "plexisms.client.Messages.create",
    "بليكسيسمس_كلينت_ميساجيس_إنشاء_بولك": "plexisms.client.Messages.create_bulk",
    "بليكسيسمس_كلينت_ميساجيس_جلب": "plexisms.client.Messages.get",
    "بليكسيسمس_يكسيبتيونس_API_خطأ": "plexisms.exceptions.APIError",
    "بليكسيسمس_يكسيبتيونس_اوثينتيكاتيون_خطأ": "plexisms.exceptions.AuthenticationError",
    "بليكسيسمس_يكسيبتيونس_بالانك_خطأ": "plexisms.exceptions.BalanceError",
    "بليكسيسمس_يكسيبتيونس_بليكسيسمس_خطأ": "plexisms.exceptions.PlexismsError",
    "بليكسيسمس_يكسيبتيونس_فاليداتيون_خطأ": "plexisms.exceptions.ValidationError",
}

PLEXISMS_CONSTS = {
    "بليكسيسمس_كلينت_كلينت_افتراضي_BASE_URL": "plexisms.client.Client.DEFAULT_BASE_URL",
}

IMPORT_MODULES = ['plexisms', 'plexisms.client', 'plexisms.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:plexisms)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLEXISMS_HELP = [
    "# plexisms - مكتبة plexisms للغة APL",
]

_PLEXISMS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plexisms_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLEXISMS_CONSTS:
        return PLEXISMS_CONSTS[word]
    if word in PLEXISMS_FUNCS:
        return PLEXISMS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLEXISMS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLEXISMS_TOKEN.sub(_plexisms_replace, text)
