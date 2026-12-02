# مكتبة bibtexparser للغة APL

ملفات BibTeX. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bibtexparser`.

## التثبيت

```
عمار مكتبة تحميل bibtexparser
```

أو من داخل مشروعك:

```apl
استورد bibtexparser
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bibtexparser`، فلازم تكون متسطبة:

```
pip install bibtexparser
```

## الكلمات اللي بتضيفها

**106 عنصراً عربياً** (الدوال: 98، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيب_تكس_بارسر_سبليتير_سبليتير` | `bibtexparser.splitter.Splitter` | دالة |
| `بيب_تكس_بارسر_سبليتير_سبليتير_قسّم` | `bibtexparser.splitter.Splitter.split` | دالة |
| `بيب_تكس_بارسر_ليبراري_ليبراري` | `bibtexparser.library.Library` | دالة |
| `بيب_تكس_بارسر_ليبراري_ليبراري_أضف` | `bibtexparser.library.Library.add` | دالة |
| `بيب_تكس_بارسر_ليبراري_ليبراري_احذف` | `bibtexparser.library.Library.remove` | دالة |
| `بيب_تكس_بارسر_ليبراري_ليبراري_ريبلاك` | `bibtexparser.library.Library.replace` | دالة |
| `بيب_تكس_بارسر_موديل_بارسينج_فيليد_بلوك` | `bibtexparser.model.ParsingFailedBlock` | دالة |
| `بيب_تكس_بارسر_موديل_بريمبل` | `bibtexparser.model.Preamble` | دالة |
| `بيب_تكس_بارسر_موديل_بلوك` | `bibtexparser.model.Block` | دالة |
| `بيب_تكس_بارسر_موديل_بلوك_جلب_بارسير_ميتاداتا` | `bibtexparser.model.Block.get_parser_metadata` | دالة |
| `بيب_تكس_بارسر_موديل_بلوك_ضبط_بارسير_ميتاداتا` | `bibtexparser.model.Block.set_parser_metadata` | دالة |
| `بيب_تكس_بارسر_موديل_دوبليكات_بلوك_مفتاح_بلوك` | `bibtexparser.model.DuplicateBlockKeyBlock` | دالة |
| `بيب_تكس_بارسر_موديل_دوبليكات_فيلد_مفتاح_بلوك` | `bibtexparser.model.DuplicateFieldKeyBlock` | دالة |
| `بيب_تكس_بارسر_موديل_فيلد` | `bibtexparser.model.Field` | دالة |
| `بيب_تكس_بارسر_موديل_ميدليوار_خطأ_بلوك` | `bibtexparser.model.MiddlewareErrorBlock` | دالة |
| `بيب_تكس_بارسر_موديل_نص` | `bibtexparser.model.String` | دالة |
| `بيب_تكس_بارسر_موديل_يكسبليسيت_كومينت` | `bibtexparser.model.ExplicitComment` | دالة |
| `بيب_تكس_بارسر_موديل_يمبليسيت_كومينت` | `bibtexparser.model.ImplicitComment` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري` | `bibtexparser.model.Entry` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري_اسحب` | `bibtexparser.model.Entry.pop` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري_جلب` | `bibtexparser.model.Entry.get` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري_ضبط_فيلد` | `bibtexparser.model.Entry.set_field` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري_عناصر` | `bibtexparser.model.Entry.items` | دالة |
| `بيب_تكس_بارسر_موديل_ينتري_مفاتيح` | `bibtexparser.model.Entry.keys` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_بارسيستاك_افتراضي_بارس_ستاك` | `bibtexparser.middlewares.parsestack.default_parse_stack` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_بارسيستاك_افتراضي_ونبارس_ستاك` | `bibtexparser.middlewares.parsestack.default_unparse_stack` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_حسب_نوع_اند_مفتاح_ميدليوار` | `bibtexparser.middlewares.sorting_blocks.SortBlocksByTypeAndKeyMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_ميدليوار` | `bibtexparser.middlewares.sorting_blocks.SortBlocksMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_بلوكس_رتّب_بلوكس_ميدليوار_ترانسفورم` | `bibtexparser.middlewares.sorting_blocks.SortBlocksMiddleware.transform` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار_ترانسفورم_ينتري` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_الفابيتيكالي_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsAlphabeticallyMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار_ترانسفورم_ينتري` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_سورتينج_ينتري_فيلدس_رتّب_فيلدس_كوستوم_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.sorting_entry_fields.SortFieldsCustomMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار` | `bibtexparser.middlewares.month.MonthAbbreviationMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار_ريسولف_شهر_فيلد_فال` | `bibtexparser.middlewares.month.MonthAbbreviationMiddleware.resolve_month_field_val` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_ابريفياتيون_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.month.MonthAbbreviationMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار` | `bibtexparser.middlewares.month.MonthIntMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار_ريسولف_شهر_فيلد_فال` | `bibtexparser.middlewares.month.MonthIntMiddleware.resolve_month_field_val` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_صحيح_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.month.MonthIntMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار` | `bibtexparser.middlewares.month.MonthLongStringMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار_ريسولف_شهر_فيلد_فال` | `bibtexparser.middlewares.month.MonthLongStringMiddleware.resolve_month_field_val` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_شهر_شهر_لونج_نص_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.month.MonthLongStringMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_فيلدكيس_نورماليز_فيلد_مفاتيح` | `bibtexparser.middlewares.fieldkeys.NormalizeFieldKeys` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_فيلدكيس_نورماليز_فيلد_مفاتيح_ترانسفورم_ينتري` | `bibtexparser.middlewares.fieldkeys.NormalizeFieldKeys.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ديكودينج_ميدليوار` | `bibtexparser.middlewares.latex_encoding.LatexDecodingMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ديكودينج_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.latex_encoding.LatexDecodingMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ينكودينج_ميدليوار` | `bibtexparser.middlewares.latex_encoding.LatexEncodingMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_لاتيكس_ينكودينج_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.latex_encoding.LatexEncodingMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار` | `bibtexparser.middlewares.middleware.BlockMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_بريمبل` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_preamble` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_بلوك` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_block` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_فيليد_بلوك` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_failed_block` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_نص` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_string` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_يكسبليسيت_كومينت` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_explicit_comment` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_يمبليسيت_كومينت` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_implicit_comment` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ترانسفورم_ينتري` | `bibtexparser.middlewares.middleware.BlockMiddleware.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_بلوك_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.middleware.BlockMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_ليبراري_ميدليوار` | `bibtexparser.middlewares.middleware.LibraryMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_ليبراري_ميدليوار_ترانسفورم` | `bibtexparser.middlewares.middleware.LibraryMiddleware.transform` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_ميدليوار` | `bibtexparser.middlewares.middleware.Middleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ميدليوار_ميدليوار_ترانسفورم` | `bibtexparser.middlewares.middleware.Middleware.transform` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_اسم_أجزاء` | `bibtexparser.middlewares.names.NameParts` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_بارس_سينجل_اسم_ينتو_أجزاء` | `bibtexparser.middlewares.names.parse_single_name_into_parts` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_سيبارات_كو_اوثورس` | `bibtexparser.middlewares.names.SeparateCoAuthors` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_سيبارات_كو_اوثورس_ميتاداتا_مفتاح` | `bibtexparser.middlewares.names.SeparateCoAuthors.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_اسم_أجزاء` | `bibtexparser.middlewares.names.SplitNameParts` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_اسم_أجزاء_ميتاداتا_مفتاح` | `bibtexparser.middlewares.names.SplitNameParts.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_قسّم_مولتيبل_بيرسونس_ناميس` | `bibtexparser.middlewares.names.split_multiple_persons_names` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_اسم_أجزاء` | `bibtexparser.middlewares.names.MergeNameParts` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_اسم_أجزاء_ميتاداتا_مفتاح` | `bibtexparser.middlewares.names.MergeNameParts.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_كو_اوثورس` | `bibtexparser.middlewares.names.MergeCoAuthors` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_ميرج_كو_اوثورس_ميتاداتا_مفتاح` | `bibtexparser.middlewares.names.MergeCoAuthors.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ناميس_ينفاليد_اسم_خطأ` | `bibtexparser.middlewares.names.InvalidNameError` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار` | `bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار_ترانسفورم` | `bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware.transform` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريسولف_نص_ريفيرينسيس_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.interpolate.ResolveStringReferencesMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار` | `bibtexparser.middlewares.enclosing.AddEnclosingMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ترانسفورم_نص` | `bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.transform_string` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ترانسفورم_ينتري` | `bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_أضف_ينكلوسينج_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.enclosing.AddEnclosingMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار` | `bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ترانسفورم_نص` | `bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.transform_string` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ترانسفورم_ينتري` | `bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.transform_entry` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_احذف_ينكلوسينج_ميدليوار_ميتاداتا_مفتاح` | `bibtexparser.middlewares.enclosing.RemoveEnclosingMiddleware.metadata_key` | دالة |
| `بيب_تكس_بارسر_وريتير_اكتب` | `bibtexparser.writer.write` | دالة |
| `بيب_تكس_بارسر_وريتير_بيبتيكس_فورمات` | `bibtexparser.writer.BibtexFormat` | دالة |
| `بيب_تكس_بارسر_يكسيبتيونس_بارتيال_ميدليوار_استثناء` | `bibtexparser.exceptions.PartialMiddlewareException` | دالة |
| `بيب_تكس_بارسر_يكسيبتيونس_بارسير_حالة_استثناء` | `bibtexparser.exceptions.ParserStateException` | دالة |
| `بيب_تكس_بارسر_يكسيبتيونس_بارسينج_استثناء` | `bibtexparser.exceptions.ParsingException` | دالة |
| `بيب_تكس_بارسر_يكسيبتيونس_بلوك_ابورتيد_استثناء` | `bibtexparser.exceptions.BlockAbortedException` | دالة |
| `بيب_تكس_بارسر_يكسيبتيونس_ريجيكس_ميسماتش_استثناء` | `bibtexparser.exceptions.RegexMismatchException` | دالة |
| `بيب_تكس_بارسر_ينتريبوينت_اكتب_ملف` | `bibtexparser.entrypoint.write_file` | دالة |
| `بيب_تكس_بارسر_ينتريبوينت_اكتب_نص` | `bibtexparser.entrypoint.write_string` | دالة |
| `بيب_تكس_بارسر_ينتريبوينت_بارس_ملف` | `bibtexparser.entrypoint.parse_file` | دالة |
| `بيب_تكس_بارسر_ينتريبوينت_بارس_نص` | `bibtexparser.entrypoint.parse_string` | دالة |
| `بيب_تكس_بارسر_ميدليواريس_لاتيكس_ينكودينج_RULE_REGEX` | `bibtexparser.middlewares.latex_encoding.RULE_REGEX` | ثابت |
| `بيب_تكس_بارسر_ميدليواريس_ينتيربولات_ريموفيد_ينكلوسينج_KEY` | `bibtexparser.middlewares.interpolate.REMOVED_ENCLOSING_KEY` | ثابت |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_ريموفيد_ينكلوسينج_KEY` | `bibtexparser.middlewares.enclosing.REMOVED_ENCLOSING_KEY` | ثابت |
| `بيب_تكس_بارسر_ميدليواريس_ينكلوسينج_سترينجس_CAN_BE_ونيسكابيد_INTS` | `bibtexparser.middlewares.enclosing.STRINGS_CAN_BE_UNESCAPED_INTS` | ثابت |
| `بيب_تكس_بارسر_وريتير_VAL_SEP` | `bibtexparser.writer.VAL_SEP` | ثابت |
| `بيب_تكس_بارسر_وريتير_بارسينج_فيليد_كومينت` | `bibtexparser.writer.PARSING_FAILED_COMMENT` | ثابت |
| `بيب_تكس_بارسر_ينتريبوينت_LARGE_ليبراري_وارنينج_ثريشولد` | `bibtexparser.entrypoint.LARGE_LIBRARY_WARNING_THRESHOLD` | ثابت |
| `بيب_تكس_بارسر_ينتريبوينت_ريموفيد_ينكلوسينج_KEY` | `bibtexparser.entrypoint.REMOVED_ENCLOSING_KEY` | ثابت |
