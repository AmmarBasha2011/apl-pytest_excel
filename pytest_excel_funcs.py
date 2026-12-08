"""مولّد تلقائياً — مكتبة pytest_excel لـ APL.

مكتبة pytest_excel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_excel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_EXCEL_FUNCS = {
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_ادوبتيون": "pytest_excel.pytest_excel.pytest_addoption",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_تيرمينال_سوماري": "pytest_excel.pytest_excel.pytest_terminal_summary",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_رونتيست_لوجريبورت": "pytest_excel.pytest_excel.pytest_runtest_logreport",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_رونتيست_ماكيريبورت": "pytest_excel.pytest_excel.pytest_runtest_makereport",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_سيسيونفينيش": "pytest_excel.pytest_excel.pytest_sessionfinish",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_كونفيجور": "pytest_excel.pytest_excel.pytest_configure",
    "بيتيست_يكسيل_بيتيست_يكسيل_بيتيست_ونكونفيجور": "pytest_excel.pytest_excel.pytest_unconfigure",
    "بيتيست_يكسيل_بيتيست_يكسيل_مانجل_تيست_ادريس": "pytest_excel.pytest_excel.mangle_test_address",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير": "pytest_excel.pytest_excel.ExcelReporter",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_ألحق": "pytest_excel.pytest_excel.ExcelReporter.append",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_ألحق_وارنينج": "pytest_excel.pytest_excel.ExcelReporter.append_warning",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_إنشاء_شيت": "pytest_excel.pytest_excel.ExcelReporter.create_sheet",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_بويلد_نتيجة": "pytest_excel.pytest_excel.ExcelReporter.build_result",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_حدّث_وركشيت": "pytest_excel.pytest_excel.ExcelReporter.update_worksheet",
    "بيتيست_يكسيل_بيتيست_يكسيل_يكسيل_ريبورتير_ساف_يكسيل": "pytest_excel.pytest_excel.ExcelReporter.save_excel",
}

PYTEST_EXCEL_CONSTS = {
}

IMPORT_MODULES = ['pytest_excel', 'pytest_excel.pytest_excel']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_excel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_EXCEL_HELP = [
    "# pytest_excel - مكتبة pytest_excel للغة APL",
]

_PYTEST_EXCEL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_excel_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_EXCEL_CONSTS:
        return PYTEST_EXCEL_CONSTS[word]
    if word in PYTEST_EXCEL_FUNCS:
        return PYTEST_EXCEL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_EXCEL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_EXCEL_TOKEN.sub(_pytest_excel_replace, text)
