"""مولّد تلقائياً — مكتبة kibana_ql لـ APL.

مكتبة kibana_ql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kibana_ql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KIBANA_QL_FUNCS = {
    "كيبانا_قل_كقل_فيسيتور": "kibana_ql.kql.Visitor",
    "كيبانا_قل_كقل_فيسيتور_جينيريك_فيسيت": "kibana_ql.kql.Visitor.generic_visit",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_اند": "kibana_ql.kql.Visitor.visit_And",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_اند_قائمة_من_قيم": "kibana_ql.kql.Visitor.visit_AndListOfValues",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_اند_كويري": "kibana_ql.kql.Visitor.visit_AndQuery",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_بدء": "kibana_ql.kql.Visitor.visit_start",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_سباك": "kibana_ql.kql.Visitor.visit_Space",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_سبيسيال_تشاراكتير": "kibana_ql.kql.Visitor.visit_SpecialCharacter",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_سوب_كويري": "kibana_ql.kql.Visitor.visit_SubQuery",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد": "kibana_ql.kql.Visitor.visit_Field",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد_قيمة_يكسبريسيون": "kibana_ql.kql.Visitor.visit_FieldValueExpression",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد_مدى_يكسبريسيون": "kibana_ql.kql.Visitor.visit_FieldRangeExpression",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_قائمة_من_قيم": "kibana_ql.kql.Visitor.visit_ListOfValues",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_قيمة": "kibana_ql.kql.Visitor.visit_Value",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_قيمة_يكسبريسيون": "kibana_ql.kql.Visitor.visit_ValueExpression",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_كوتيد_تشاراكتير": "kibana_ql.kql.Visitor.visit_QuotedCharacter",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_كوتيد_نص": "kibana_ql.kql.Visitor.visit_QuotedString",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_كيورد": "kibana_ql.kql.Visitor.visit_Keyword",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ليتيرال": "kibana_ql.kql.Visitor.visit_Literal",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_مدى_وبيراتور": "kibana_ql.kql.Visitor.visit_RangeOperator",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_نوت": "kibana_ql.kql.Visitor.visit_Not",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_نوت_قائمة_من_قيم": "kibana_ql.kql.Visitor.visit_NotListOfValues",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_نوت_كويري": "kibana_ql.kql.Visitor.visit_NotQuery",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_نيستيد_كويري": "kibana_ql.kql.Visitor.visit_NestedQuery",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_هيكس_ديجيت": "kibana_ql.kql.Visitor.visit_HexDigit",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_وبتيونال_سباك": "kibana_ql.kql.Visitor.visit_OptionalSpace",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ور": "kibana_ql.kql.Visitor.visit_Or",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ور_قائمة_من_قيم": "kibana_ql.kql.Visitor.visit_OrListOfValues",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ور_كويري": "kibana_ql.kql.Visitor.visit_OrQuery",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ونكوتيد_تشاراكتير": "kibana_ql.kql.Visitor.visit_UnquotedCharacter",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ونكوتيد_ليتيرال": "kibana_ql.kql.Visitor.visit_UnquotedLiteral",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ونيكود_تسلسل": "kibana_ql.kql.Visitor.visit_UnicodeSequence",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_ويلدكارد": "kibana_ql.kql.Visitor.visit_Wildcard",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_سبيسيال_تشاراكتير": "kibana_ql.kql.Visitor.visit_EscapedSpecialCharacter",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_كيورد": "kibana_ql.kql.Visitor.visit_EscapedKeyword",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_ونيكود_تسلسل": "kibana_ql.kql.Visitor.visit_EscapedUnicodeSequence",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_وهيتيسباك": "kibana_ql.kql.Visitor.visit_EscapedWhitespace",
    "كيبانا_قل_كقل_فيسيتور_فيسيت_يكسبريسيون": "kibana_ql.kql.Visitor.visit_Expression",
    "كيبانا_قل_كقل_كقل_بارسير": "kibana_ql.kql.KqlParser",
    "كيبانا_قل_كقل_كقل_بارسير_است": "kibana_ql.kql.KqlParser.ast",
    "كيبانا_قل_كقل_كقل_بارسير_بارس": "kibana_ql.kql.KqlParser.parse",
    "كيبانا_قل_كقل_ونيسكاب": "kibana_ql.kql.unescape",
}

KIBANA_QL_CONSTS = {
}

IMPORT_MODULES = ['kibana_ql', 'kibana_ql.kql']
IMPORT_CHECK = r"(?<![\w.])(?:kibana_ql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KIBANA_QL_HELP = [
    "# kibana_ql - مكتبة kibana_ql للغة APL",
]

_KIBANA_QL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kibana_ql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KIBANA_QL_CONSTS:
        return KIBANA_QL_CONSTS[word]
    if word in KIBANA_QL_FUNCS:
        return KIBANA_QL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KIBANA_QL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KIBANA_QL_TOKEN.sub(_kibana_ql_replace, text)
