"""مولّد تلقائياً — مكتبة bibtexparser لـ APL.

ملفات BibTeX.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bibtexparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BIBTEXPARSER_FUNCS = {
    "بيب_تكس_بارسر_سبليتير_سبليتير": "bibtexparser.splitter.Splitter",
    "بيب_تكس_بارسر_سبليتير_سبليتير_قسّم": "bibtexparser.splitter.Splitter.split",
    "بيب_تكس_بارسر_ليبراري_ليبراري": "bibtexparser.library.Library",
    "بيب_تكس_بارسر_ليبراري_ليبراري_أضف": "bibtexparser.library.Library.add",
    "بيب_تكس_بارسر_ليبراري_ليبراري_احذف": "bibtexparser.library.Library.remove",
    "بيب_تكس_بارسر_ليبراري_ليبراري_ريبلاك": "bibtexparser.library.Library.replace",
    "بيب_تكس_بارسر_موديل_بارسينج_فيليد_بلوك": "bibtexparser.model.ParsingFailedBlock",
    "بيب_تكس_بارسر_موديل_بريمبل": "bibtexparser.model.Preamble",
    "بيب_تكس_بارسر_موديل_بلوك": "bibtexparser.model.Block",
    "بيب_تكس_بارسر_موديل_بلوك_جلب_بارسير_ميتاداتا": "bibtexparser.model.Block.get_parser_metadata",
    "بيب_تكس_بارسر_موديل_بلوك_ضبط_بارسير_ميتاداتا": "bibtexparser.model.Block.set_parser_metadata",
    "بيب_تكس_بارسر_موديل_دوبليكات_بلوك_مفتاح_بلوك": "bibtexparser.model.DuplicateBlockKeyBlock",
    "بيب_تكس_بارسر_موديل_دوبليكات_فيلد_مفتاح_بلوك": "bibtexparser.model.DuplicateFieldKeyBlock",
    "بيب_تكس_بارسر_موديل_فيلد": "bibtexparser.model.Field",
    "بيب_تكس_بارسر_موديل_ميدليوار_خطأ_بلوك": "bibtexparser.model.MiddlewareErrorBlock",
    "بيب_تكس_بارسر_موديل_نص": "bibtexparser.model.String",
    "بيب_تكس_بارسر_موديل_يكسبليسيت_كومينت": "bibtexparser.model.ExplicitComment",
    "بيب_تكس_بارسر_موديل_يمبليسيت_كومينت": "bibtexparser.model.ImplicitComment",
    "بيب_تكس_بارسر_موديل_ينتري": "bibtexparser.model.Entry",
    "بيب_تكس_بارسر_موديل_ينتري_اسحب": "bibtexparser.model.Entry.pop",
    "بيب_تكس_بارسر_موديل_ينتري_جلب": "bibtexparser.model.Entry.get",
    "بيب_تكس_بارسر_موديل_ينتري_ضبط_فيلد": "bibtexparser.model.Entry.set_field",
    "بيب_تكس_بارسر_موديل_ينتري_عناصر": "bibtexparser.model.Entry.items",
    "بيب_تكس_بارسر_موديل_ينتري_مفاتيح": "bibtexparser.model.Entry.keys",
    "بيب_تكس_بارسر_ميدليواريس_بارسيستاك_افتراضي_بارس_ستاك": "bibtexparser.middlewares.parsestack.default_parse_stack",
    "بيب_تكس_بارسر_ميدليواريس_بارسيستاك_افتراضي_ونبارس_ستاك": "bibtexparser.middlewares.parsestack.default_unparse_stack",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_حسب_نوع_اند_مفتاح_ميدليوار": "bibtexparser.middlewares.sorting_blocks.SortBlocksByTypeAndKeyMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_ميدليوار": "bibtexparser.middlewares.sorting_blocks.SortBlocksMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_ميدليوار_ترانسفورم": "bibtexparser.middlewares.sorting_blocks.SortBlocksMiddleware.transform",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار_ترانسفورم_ينتري": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار_ترانسفورم_ينتري": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار": "bibtexparser.middlewares.month.MonthAbbreviationMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار_ريسولف_شهر_فيلد_فال": "bibtexparser.middlewares.month.MonthAbbreviationMiddleware.resolve_month_field_val",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.month.MonthAbbreviationMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار": "bibtexparser.middlewares.month.MonthIntMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار_ريسولف_شهر_فيلد_فال": "bibtexparser.middlewares.month.MonthIntMiddleware.resolve_month_field_val",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.month.MonthIntMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار": "bibtexparser.middlewares.month.MonthLongStringMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار_ريسولف_شهر_فيلد_فال": "bibtexparser.middlewares.month.MonthLongStringMiddleware.resolve_month_field_val",
    "بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.month.MonthLongStringMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_فيلدكيس_نورماليز_فيلد_مفاتيح": "bibtexparser.middlewares.fieldkeys.NormalizeFieldKeys",
    "بيب_تكس_بارسر_ميدليواريس_فيلدكيس_نورماليز_فيلد_مفاتيح_ترانسفورم_ينتري": "bibtexparser.middlewares.fieldkeys.NormalizeFieldKeys.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ديكودينج_ميدليوار": "bibtexparser.middlewares.latex_encoding.LatexDecodingMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ديكودينج_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.latex_encoding.LatexDecodingMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ينكودينج_ميدليوار": "bibtexparser.middlewares.latex_encoding.LatexEncodingMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ينكودينج_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.latex_encoding.LatexEncodingMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار": "bibtexparser.middlewares.middleware.BlockMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم": "bibtexparser.middlewares.middleware.BlockMiddleware.transform",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_بريمبل": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_preamble",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_بلوك": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_block",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_فيليد_بلوك": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_failed_block",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_نص": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_string",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_يكسبليسيت_كومينت": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_explicit_comment",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_يمبليسيت_كومينت": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_implicit_comment",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_ينتري": "bibtexparser.middlewares.middleware.BlockMiddleware.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.middleware.BlockMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_ليبراري_ميدليوار": "bibtexparser.middlewares.middleware.LibraryMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_ليبراري_ميدليوار_ترانسفورم": "bibtexparser.middlewares.middleware.LibraryMiddleware.transform",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_ميدليوار": "bibtexparser.middlewares.middleware.Middleware",
    "بيب_تكس_بارسر_ميدليواريس_ميدليوار_ميدليوار_ترانسفورم": "bibtexparser.middlewares.middleware.Middleware.transform",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_اسم_أجزاء": "bibtexparser.middlewares.names.NameParts",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_بارس_سينجل_اسم_ينتو_أجزاء": "bibtexparser.middlewares.names.parse_single_name_into_parts",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_سيبارات_كو_اوثورس": "bibtexparser.middlewares.names.SeparateCoAuthors",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_سيبارات_كو_اوثورس_ميتاداتا_مفتاح": "bibtexparser.middlewares.names.SeparateCoAuthors.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_اسم_أجزاء": "bibtexparser.middlewares.names.SplitNameParts",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_اسم_أجزاء_ميتاداتا_مفتاح": "bibtexparser.middlewares.names.SplitNameParts.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_مولتيبل_بيرسونس_ناميس": "bibtexparser.middlewares.names.split_multiple_persons_names",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_اسم_أجزاء": "bibtexparser.middlewares.names.MergeNameParts",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_اسم_أجزاء_ميتاداتا_مفتاح": "bibtexparser.middlewares.names.MergeNameParts.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_كو_اوثورس": "bibtexparser.middlewares.names.MergeCoAuthors",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_كو_اوثورس_ميتاداتا_مفتاح": "bibtexparser.middlewares.names.MergeCoAuthors.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ناميس_ينفاليد_اسم_خطأ": "bibtexparser.middlewares.names.InvalidNameError",
    "بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار": "bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار_ترانسفورم": "bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware.transform",
    "بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار": "bibtexparser.middlewares.enclosing.AddEnclosingMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ترانسفورم_نص": "bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.transform_string",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ترانسفورم_ينتري": "bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.metadata_key",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار": "bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ترانسفورم_نص": "bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.transform_string",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ترانسفورم_ينتري": "bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.transform_entry",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ميتاداتا_مفتاح": "bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.metadata_key",
    "بيب_تكس_بارسر_وريتير_اكتب": "bibtexparser.writer.write",
    "بيب_تكس_بارسر_وريتير_بيبتيكس_فورمات": "bibtexparser.writer.BibtexFormat",
    "بيب_تكس_بارسر_يكسيبتيونس_بارتيال_ميدليوار_استثناء": "bibtexparser.exceptions.PartialMiddlewareException",
    "بيب_تكس_بارسر_يكسيبتيونس_بارسير_حالة_استثناء": "bibtexparser.exceptions.ParserStateException",
    "بيب_تكس_بارسر_يكسيبتيونس_بارسينج_استثناء": "bibtexparser.exceptions.ParsingException",
    "بيب_تكس_بارسر_يكسيبتيونس_بلوك_ابورتيد_استثناء": "bibtexparser.exceptions.BlockAbortedException",
    "بيب_تكس_بارسر_يكسيبتيونس_ريجيكس_ميسماتش_استثناء": "bibtexparser.exceptions.RegexMismatchException",
    "بيب_تكس_بارسر_ينتريبوينت_اكتب_ملف": "bibtexparser.entrypoint.write_file",
    "بيب_تكس_بارسر_ينتريبوينت_اكتب_نص": "bibtexparser.entrypoint.write_string",
    "بيب_تكس_بارسر_ينتريبوينت_بارس_ملف": "bibtexparser.entrypoint.parse_file",
    "بيب_تكس_بارسر_ينتريبوينت_بارس_نص": "bibtexparser.entrypoint.parse_string",
}

BIBTEXPARSER_CONSTS = {
    "بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_RULE_REGEX": "bibtexparser.middlewares.latex_encoding.RULE_REGEX",
    "بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريموفيد_ينكلوسينج_KEY": "bibtexparser.middlewares.interpolate.REMOVED_ENCLOSING_KEY",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_ريموفيد_ينكلوسينج_KEY": "bibtexparser.middlewares.enclosing.REMOVED_ENCLOSING_KEY",
    "بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_سترينجس_CAN_BE_ونيسكابيد_INTS": "bibtexparser.middlewares.enclosing.STRINGS_CAN_BE_UNESCAPED_INTS",
    "بيب_تكس_بارسر_وريتير_VAL_SEP": "bibtexparser.writer.VAL_SEP",
    "بيب_تكس_بارسر_وريتير_بارسينج_فيليد_كومينت": "bibtexparser.writer.PARSING_FAILED_COMMENT",
    "بيب_تكس_بارسر_ينتريبوينت_LARGE_ليبراري_وارنينج_ثريشولد": "bibtexparser.entrypoint.LARGE_LIBRARY_WARNING_THRESHOLD",
    "بيب_تكس_بارسر_ينتريبوينت_ريموفيد_ينكلوسينج_KEY": "bibtexparser.entrypoint.REMOVED_ENCLOSING_KEY",
}

IMPORT_MODULES = ['bibtexparser', 'bibtexparser.entrypoint', 'bibtexparser.exceptions', 'bibtexparser.library', 'bibtexparser.middlewares.enclosing', 'bibtexparser.middlewares.fieldkeys', 'bibtexparser.middlewares.interpolate', 'bibtexparser.middlewares.latex_encoding', 'bibtexparser.middlewares.middleware', 'bibtexparser.middlewares.month', 'bibtexparser.middlewares.names', 'bibtexparser.middlewares.parsestack', 'bibtexparser.middlewares.sorting_blocks', 'bibtexparser.middlewares.sorting_entry_fields', 'bibtexparser.model', 'bibtexparser.splitter', 'bibtexparser.writer']
IMPORT_CHECK = r"(?<![\w.])(?:bibtexparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BIBTEXPARSER_HELP = [
    "# bibtexparser - ملفات BibTeX",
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
