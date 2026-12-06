"""مولّد تلقائياً — مكتبة bibtexparser لـ APL.

مكتبة bibtexparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bibtexparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIBTEXPARSER_FUNCS = {
    "بيب_بارسير_بارس": "bibtexparser.bparser.parse",
    "بيب_بارسير_بيب_تيكس_بارسير": "bibtexparser.bparser.BibTexParser",
    "بيب_بارسير_بيب_تيكس_بارسير_بارس": "bibtexparser.bparser.BibTexParser.parse",
    "بيب_بارسير_بيب_تيكس_بارسير_بارس_ملف": "bibtexparser.bparser.BibTexParser.parse_file",
    "بيب_بوريتير_إلى_بيبتيكس": "bibtexparser.bwriter.to_bibtex",
    "بيب_بوريتير_بيب_تيكس_وريتير": "bibtexparser.bwriter.BibTexWriter",
    "بيب_بوريتير_بيب_تيكس_وريتير_اكتب": "bibtexparser.bwriter.BibTexWriter.write",
    "بيب_بوريتير_سورتينج_ستراتيجي": "bibtexparser.bwriter.SortingStrategy",
    "بيب_بيبتيكسيكسبريسيون_أضف_لوجير_بارس_اكتيون": "bibtexparser.bibtexexpression.add_logger_parse_action",
    "بيب_بيبتيكسيكسبريسيون_أول_توكين": "bibtexparser.bibtexexpression.first_token",
    "بيب_بيبتيكسيكسبريسيون_احذف_براسيس": "bibtexparser.bibtexexpression.remove_braces",
    "بيب_بيبتيكسيكسبريسيون_احذف_تريلينج_نيولينيس": "bibtexparser.bibtexexpression.remove_trailing_newlines",
    "بيب_بيبتيكسيكسبريسيون_بيبتيكس_يكسبريسيون": "bibtexparser.bibtexexpression.BibtexExpression",
    "بيب_بيبتيكسيكسبريسيون_بيبتيكس_يكسبريسيون_أضف_سجل_فونكتيون": "bibtexparser.bibtexexpression.BibtexExpression.add_log_function",
    "بيب_بيبتيكسيكسبريسيون_بيبتيكس_يكسبريسيون_بارس_ملف": "bibtexparser.bibtexexpression.BibtexExpression.parseFile",
    "بيب_بيبتيكسيكسبريسيون_بيبتيكس_يكسبريسيون_بارس_ملف_2": "bibtexparser.bibtexexpression.BibtexExpression.parse_file",
    "بيب_بيبتيكسيكسبريسيون_بيبتيكس_يكسبريسيون_ضبط_نص_اسم_بارس_اكتيون": "bibtexparser.bibtexexpression.BibtexExpression.set_string_name_parse_action",
    "بيب_بيبتيكسيكسبريسيون_ستريب_بعد_جديد_أسطر": "bibtexparser.bibtexexpression.strip_after_new_lines",
    "بيب_بيبتيكسيكسبريسيون_فيلد_إلى_زوج": "bibtexparser.bibtexexpression.field_to_pair",
    "بيب_بيبتيكسيكسبريسيون_ين_براسيس_ور_بارس": "bibtexparser.bibtexexpression.in_braces_or_pars",
    "بيب_بيبداتاباس_اس_نص": "bibtexparser.bibdatabase.as_text",
    "بيب_بيبداتاباس_بيب_بيانات_نص": "bibtexparser.bibdatabase.BibDataString",
    "بيب_بيبداتاباس_بيب_بيانات_نص_جلب_ديبيندينسيس": "bibtexparser.bibdatabase.BibDataString.get_dependencies",
    "بيب_بيبداتاباس_بيب_بيانات_نص_جلب_قيمة": "bibtexparser.bibdatabase.BibDataString.get_value",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسباند_نص": "bibtexparser.bibdatabase.BibDataString.expand_string",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسبريسيون": "bibtexparser.bibdatabase.BibDataStringExpression",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسبريسيون_ابلي_عند_سترينجس": "bibtexparser.bibdatabase.BibDataStringExpression.apply_on_strings",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسبريسيون_جلب_قيمة": "bibtexparser.bibdatabase.BibDataStringExpression.get_value",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسبريسيون_يكسباند_يف_يكسبريسيون": "bibtexparser.bibdatabase.BibDataStringExpression.expand_if_expression",
    "بيب_بيبداتاباس_بيب_بيانات_نص_يكسبريسيون_يكسبريسيون_يف_نيديد": "bibtexparser.bibdatabase.BibDataStringExpression.expression_if_needed",
    "بيب_بيبداتاباس_بيب_داتاباس": "bibtexparser.bibdatabase.BibDatabase",
    "بيب_بيبداتاباس_بيب_داتاباس_أضف_ميسينج_فروم_كروسريف": "bibtexparser.bibdatabase.BibDatabase.add_missing_from_crossref",
    "بيب_بيبداتاباس_بيب_داتاباس_جلب_ينتري_قائمة": "bibtexparser.bibdatabase.BibDatabase.get_entry_list",
    "بيب_بيبداتاباس_بيب_داتاباس_جلب_ينتري_قاموس": "bibtexparser.bibdatabase.BibDatabase.get_entry_dict",
    "بيب_بيبداتاباس_بيب_داتاباس_حمّل_كومون_سترينجس": "bibtexparser.bibdatabase.BibDatabase.load_common_strings",
    "بيب_بيبداتاباس_بيب_داتاباس_يكسباند_نص": "bibtexparser.bibdatabase.BibDatabase.expand_string",
    "بيب_بيبداتاباس_بيب_داتاباس_ينتري_رتّب_مفتاح": "bibtexparser.bibdatabase.BibDatabase.entry_sort_key",
    "بيب_بيبداتاباس_ونديفينيد_نص": "bibtexparser.bibdatabase.UndefinedString",
    "بيب_حمّل": "bibtexparser.load",
    "بيب_دومبس": "bibtexparser.dumps",
    "بيب_فرّغ": "bibtexparser.dump",
    "بيب_كوستوميزاتيون_أضف_بلينتيكست_فيلدس": "bibtexparser.customization.add_plaintext_fields",
    "بيب_كوستوميزاتيون_اوثور": "bibtexparser.customization.author",
    "بيب_كوستوميزاتيون_باج_داوبل_هيفين": "bibtexparser.customization.page_double_hyphen",
    "بيب_كوستوميزاتيون_جاورنال": "bibtexparser.customization.journal",
    "بيب_كوستوميزاتيون_جد_ماتشينج": "bibtexparser.customization.find_matching",
    "بيب_كوستوميزاتيون_جيتناميس": "bibtexparser.customization.getnames",
    "بيب_كوستوميزاتيون_دوي": "bibtexparser.customization.doi",
    "بيب_كوستوميزاتيون_سبليتنام": "bibtexparser.customization.splitname",
    "بيب_كوستوميزاتيون_كونفيرت_إلى_ونيكود": "bibtexparser.customization.convert_to_unicode",
    "بيب_كوستوميزاتيون_كيورد": "bibtexparser.customization.keyword",
    "بيب_كوستوميزاتيون_لينك": "bibtexparser.customization.link",
    "بيب_كوستوميزاتيون_نوع": "bibtexparser.customization.type",
    "بيب_كوستوميزاتيون_هوموجينيز_لاتيكس_ينكودينج": "bibtexparser.customization.homogenize_latex_encoding",
    "بيب_كوستوميزاتيون_يديتور": "bibtexparser.customization.editor",
    "بيب_كوستوميزاتيون_ينفاليد_اسم": "bibtexparser.customization.InvalidName",
    "بيب_لاتيكسينك_بروتيكت_وبيركاس": "bibtexparser.latexenc.protect_uppercase",
    "بيب_لاتيكسينك_بريبار_ونيكود_إلى_لاتيكس": "bibtexparser.latexenc.prepare_unicode_to_latex",
    "بيب_لاتيكسينك_لاتيكس_إلى_ونيكود": "bibtexparser.latexenc.latex_to_unicode",
    "بيب_لاتيكسينك_نص_إلى_لاتيكس": "bibtexparser.latexenc.string_to_latex",
    "بيب_لودس": "bibtexparser.loads",
}

BIBTEXPARSER_CONSTS = {
}

IMPORT_MODULES = ['bibtexparser', 'bibtexparser.bibdatabase', 'bibtexparser.bibtexexpression', 'bibtexparser.bparser', 'bibtexparser.bwriter', 'bibtexparser.customization', 'bibtexparser.latexenc']
IMPORT_CHECK = r"(?<![\w.])(?:bibtexparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIBTEXPARSER_HELP = [
    "# bibtexparser - مكتبة bibtexparser للغة APL",
]

_BIBTEXPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bibtexparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BIBTEXPARSER_CONSTS:
        return BIBTEXPARSER_CONSTS[word]
    if word in BIBTEXPARSER_FUNCS:
        return BIBTEXPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BIBTEXPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BIBTEXPARSER_TOKEN.sub(_bibtexparser_replace, text)
