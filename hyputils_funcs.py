"""مولّد تلقائياً — مكتبة hyputils لـ APL.

مكتبة hyputils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية hyputils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HYPUTILS_FUNCS = {
    "هيبوتيلس_سوبسكريب_افتح_كونيكتيون": "hyputils.subscribe.open_connection",
    "هيبوتيلس_سوبسكريب_انوتاتيون_تدفق": "hyputils.subscribe.AnnotationStream",
    "هيبوتيلس_سوبسكريب_انوتاتيون_تدفق_لوب_تارجيت": "hyputils.subscribe.AnnotationStream.loop_target",
    "هيبوتيلس_سوبسكريب_بر_صفّي": "hyputils.subscribe.preFilter",
    "هيبوتيلس_سوبسكريب_بر_صفّي_يكسبورت": "hyputils.subscribe.preFilter.export",
    "هيبوتيلس_سوبسكريب_بروسيس_ميساجيس": "hyputils.subscribe.process_messages",
    "هيبوتيلس_سوبسكريب_بروسيس_ور_يكسيت": "hyputils.subscribe.process_or_exit",
    "هيبوتيلس_سوبسكريب_سيتوب_فيلتيرس": "hyputils.subscribe.setup_filters",
    "هيبوتيلس_سوبسكريب_سيتوب_كونيكتيون": "hyputils.subscribe.setup_connection",
    "هيبوتيلس_سوبسكريب_سيتوب_ويبسوكيت": "hyputils.subscribe.setup_websocket",
    "هيبوتيلس_سوبسكريب_ليستين_فور_يكسيت": "hyputils.subscribe.listen_for_exit",
    "هيبوتيلس_سوبسكريب_مين": "hyputils.subscribe.main",
    "هيبوتيلس_سوبسكريب_هاندلير": "hyputils.subscribe.Handler",
    "هيبوتيلس_سوبسكريب_هاندلير_بروسيس": "hyputils.subscribe.Handler.process",
    "هيبوتيلس_سوبسكريب_يكسيت_لوب": "hyputils.subscribe.ExitLoop",
    "هيبوتيلس_ميميكس_بوبيد_جينيرات": "hyputils.memex.pubid.generate",
    "هيبوتيلس_ميميكس_ستشيماس_أساس_JSON_ستشيما": "hyputils.memex.schemas.base.JSONSchema",
    "هيبوتيلس_ميميكس_ستشيماس_أساس_JSON_ستشيما_فاليدات": "hyputils.memex.schemas.base.JSONSchema.validate",
    "هيبوتيلس_ميميكس_ستشيماس_أساس_فاليداتيون_خطأ": "hyputils.memex.schemas.base.ValidationError",
    "هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_إنشاء_انوتاتيون_ستشيما": "hyputils.memex.schemas.annotation.CreateAnnotationSchema",
    "هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_إنشاء_انوتاتيون_ستشيما_فاليدات": "hyputils.memex.schemas.annotation.CreateAnnotationSchema.validate",
    "هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_انوتاتيون_ستشيما": "hyputils.memex.schemas.annotation.AnnotationSchema",
    "هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_حدّث_انوتاتيون_ستشيما": "hyputils.memex.schemas.annotation.UpdateAnnotationSchema",
    "هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_حدّث_انوتاتيون_ستشيما_فاليدات": "hyputils.memex.schemas.annotation.UpdateAnnotationSchema.validate",
    "هيبوتيلس_ميميكس_سيتينجس_داتاباس_ورل": "hyputils.memex.settings.database_url",
    "هيبوتيلس_ميميكس_سيكوريتي_سيكوريتي": "hyputils.memex.security.security",
    "هيبوتيلس_ميميكس_سيكوريتي_كل_بيرميسيونس_قائمة": "hyputils.memex.security.AllPermissionsList",
    "هيبوتيلس_ميميكس_سيكوريتي_لينيج": "hyputils.memex.security.lineage",
    "هيبوتيلس_ميميكس_سيكوريتي_هل_نونستر_تكرار": "hyputils.memex.security.is_nonstr_iter",
    "هيبوتيلس_ميميكس_وتيل_جمّع_قسّم_جراوبيد": "hyputils.memex.util.group.split_groupid",
    "هيبوتيلس_ميميكس_وتيل_جمّع_هل_جراوبيد": "hyputils.memex.util.group.is_groupid",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_ميتاس_فروم_بيانات": "hyputils.memex.util.document_claims.document_metas_from_data",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وري_سيلف_كليم": "hyputils.memex.util.document_claims.document_uri_self_claim",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_بيانات": "hyputils.memex.util.document_claims.document_uris_from_data",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_دك": "hyputils.memex.util.document_claims.document_uris_from_dc",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_لينكس": "hyputils.memex.util.document_claims.document_uris_from_links",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_هيغوير_بدف": "hyputils.memex.util.document_claims.document_uris_from_highwire_pdf",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_هيغوير_دوي": "hyputils.memex.util.document_claims.document_uris_from_highwire_doi",
    "هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوي_وري_فروم_نص": "hyputils.memex.util.document_claims.doi_uri_from_string",
    "هيبوتيلس_ميميكس_وتيل_وري_نورماليز": "hyputils.memex.util.uri.normalize",
    "هيبوتيلس_ميميكس_وتيل_وسير_قسّم_وسير": "hyputils.memex.util.user.split_user",
    "هيبوتيلس_هاندليرس_انوتاتيون_تزامن_هاندلير": "hyputils.handlers.annotationSyncHandler",
    "هيبوتيلس_هاندليرس_انوتاتيون_تزامن_هاندلير_هاندلير": "hyputils.handlers.annotationSyncHandler.handler",
    "هيبوتيلس_هاندليرس_برينت_هاندلير": "hyputils.handlers.printHandler",
    "هيبوتيلس_هاندليرس_برينت_هاندلير_صفّي": "hyputils.handlers.printHandler.filter",
    "هيبوتيلس_هاندليرس_برينت_هاندلير_هاندلير": "hyputils.handlers.printHandler.handler",
    "هيبوتيلس_هاندليرس_جلب_صفّي_هاندليرس": "hyputils.handlers.getFilterHandlers",
    "هيبوتيلس_هاندليرس_دب_تزامن_هاندلير": "hyputils.handlers.dbSyncHandler",
    "هيبوتيلس_هاندليرس_دب_تزامن_هاندلير_هاندلير": "hyputils.handlers.dbSyncHandler.handler",
    "هيبوتيلس_هاندليرس_زينديسك_هاندلير": "hyputils.handlers.zendeskHandler",
    "هيبوتيلس_هاندليرس_زينديسك_هاندلير_صفّي": "hyputils.handlers.zendeskHandler.filter",
    "هيبوتيلس_هاندليرس_زينديسك_هاندلير_هاندلير": "hyputils.handlers.zendeskHandler.handler",
    "هيبوتيلس_هاندليرس_سلاك_هاندلير": "hyputils.handlers.slackHandler",
    "هيبوتيلس_هاندليرس_سلاك_هاندلير_صفّي": "hyputils.handlers.slackHandler.filter",
    "هيبوتيلس_هاندليرس_سلاك_هاندلير_هاندلير": "hyputils.handlers.slackHandler.handler",
    "هيبوتيلس_هاندليرس_صفّي_هاندلير": "hyputils.handlers.filterHandler",
    "هيبوتيلس_هاندليرس_صفّي_هاندلير_صفّي": "hyputils.handlers.filterHandler.filter",
    "هيبوتيلس_هاندليرس_صفّي_هاندلير_هاندلير": "hyputils.handlers.filterHandler.handler",
    "هيبوتيلس_هاندليرس_هيلبير_تزامن_هاندلير": "hyputils.handlers.helperSyncHandler",
    "هيبوتيلس_هاندليرس_هيلبير_تزامن_هاندلير_هاندلير": "hyputils.handlers.helperSyncHandler.handler",
    "هيبوتيلس_هاندليرس_ويبسوكيت_سيرفير_هاندلير": "hyputils.handlers.websocketServerHandler",
    "هيبوتيلس_هاندليرس_ويبسوكيت_سيرفير_هاندلير_هاندلير": "hyputils.handlers.websocketServerHandler.handler",
    "هيبوتيلس_هيبوثيسيس_J_ينكود": "hyputils.hypothesis.JEncode",
    "هيبوتيلس_هيبوثيسيس_J_ينكود_افتراضي": "hyputils.hypothesis.JEncode.default",
    "هيبوتيلس_هيبوثيسيس_انو_ريدير": "hyputils.hypothesis.AnnoReader",
    "هيبوتيلس_هيبوثيسيس_انو_ريدير_تشيك_جمّع": "hyputils.hypothesis.AnnoReader.check_group",
    "هيبوتيلس_هيبوثيسيس_انو_ريدير_جلب_انوس": "hyputils.hypothesis.AnnoReader.get_annos",
    "هيبوتيلس_هيبوثيسيس_انو_ريدير_جلب_انوس_فروم_ملف": "hyputils.hypothesis.AnnoReader.get_annos_from_file",
    "هيبوتيلس_هيبوثيسيس_انو_فيتشير": "hyputils.hypothesis.AnnoFetcher",
    "هيبوتيلس_هيبوثيسيس_انو_فيتشير_جلب_انوس_فروم_ابي": "hyputils.hypothesis.AnnoFetcher.get_annos_from_api",
    "هيبوتيلس_هيبوثيسيس_انو_فيتشير_ه": "hyputils.hypothesis.AnnoFetcher.h",
    "هيبوتيلس_هيبوثيسيس_انو_فيتشير_يلد_فروم_ابي": "hyputils.hypothesis.AnnoFetcher.yield_from_api",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون": "hyputils.hypothesis.Annotation",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بول": "hyputils.hypothesis.AnnotationPool",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_أضف": "hyputils.hypothesis.AnnotationPool.add",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_جلب_بارينتس": "hyputils.hypothesis.AnnotationPool.getParents",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_حسب_يد": "hyputils.hypothesis.AnnotationPool.byId",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_ريبليس": "hyputils.hypothesis.AnnotationPool.replies",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_بيانات": "hyputils.hypothesis.Annotation.data",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_ديف": "hyputils.hypothesis.Annotation.diff",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_سيتوب": "hyputils.hypothesis.Annotation.setup",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_سيند": "hyputils.hypothesis.Annotation.send",
    "هيبوتيلس_هيبوثيسيس_انوتاتيون_فروم_جسون": "hyputils.hypothesis.Annotation.fromJson",
    "هيبوتيلس_هيبوثيسيس_جمّع_إلى_ميمفيل": "hyputils.hypothesis.group_to_memfile",
    "هيبوتيلس_هيبوثيسيس_شار_لينك_فروم_يد": "hyputils.hypothesis.shareLinkFromId",
    "هيبوتيلس_هيبوثيسيس_ميمويزير": "hyputils.hypothesis.Memoizer",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_أضف_انو": "hyputils.hypothesis.Memoizer.add_anno",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_أضف_ميسينج_انوس": "hyputils.hypothesis.Memoizer.add_missing_annos",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_جلب_انوس": "hyputils.hypothesis.Memoizer.get_annos",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انو": "hyputils.hypothesis.Memoizer.update_anno",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انوس_فروم_ابي": "hyputils.hypothesis.Memoizer.update_annos_from_api",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انوس_فروم_ابي_ريسبونس": "hyputils.hypothesis.Memoizer.update_annos_from_api_response",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_ديل_انو": "hyputils.hypothesis.Memoizer.del_anno",
    "هيبوتيلس_هيبوثيسيس_ميمويزير_ميمويز_انوس": "hyputils.hypothesis.Memoizer.memoize_annos",
    "هيبوتيلس_هيبوثيسيس_نوت_وك_خطأ": "hyputils.hypothesis.NotOkError",
    "هيبوتيلس_هيبوثيسيس_نورم": "hyputils.hypothesis.norm",
    "هيبوتيلس_هيبوثيسيس_هيب_انو_يد": "hyputils.hypothesis.HypAnnoId",
    "هيبوتيلس_هيبوثيسيس_هيب_انو_يد_اس_ينسترومينتيد": "hyputils.hypothesis.HypAnnoId.asInstrumented",
    "هيبوتيلس_هيبوثيسيس_هيب_انو_يد_كومباكت": "hyputils.hypothesis.HypAnnoId.compact",
    "هيبوتيلس_هيبوثيسيس_هيب_انو_يد_هتمل_كوري": "hyputils.hypothesis.HypAnnoId.htmlCurie",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون": "hyputils.hypothesis.HypothesisAnnotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_بارينت": "hyputils.hypothesis.HypothesisAnnotation.parent",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_انوتاتيون": "hyputils.hypothesis.HypothesisAnnotation.is_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_باج_نوت": "hyputils.hypothesis.HypothesisAnnotation.is_page_note",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_ريبلي": "hyputils.hypothesis.HypothesisAnnotation.is_reply",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير": "hyputils.hypothesis.HypothesisHelper",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_أضف_انو": "hyputils.hypothesis.HypothesisHelper.addAnno",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_بوبولات_تاجس": "hyputils.hypothesis.HypothesisHelper.populateTags",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_جلب_انو_حسب_يد": "hyputils.hypothesis.HypothesisHelper.getAnnoById",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_جلب_وبجيكت_حسب_يد": "hyputils.hypothesis.HypothesisHelper.getObjectById",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_تاجس": "hyputils.hypothesis.HypothesisHelper.byTags",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_يد": "hyputils.hypothesis.HypothesisHelper.byId",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_يري": "hyputils.hypothesis.HypothesisHelper.byIri",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_ديبوبولات_تاجس": "hyputils.hypothesis.HypothesisHelper.depopulateTags",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_ريسيت": "hyputils.hypothesis.HypothesisHelper.reset",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس": "hyputils.hypothesis.HypothesisUtils",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_إنشاء_انوتاتيون_ويث_تارجيت_وسينج_فقط_نص_كوت": "hyputils.hypothesis.HypothesisUtils.create_annotation_with_target_using_only_text_quote",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_احذف_انوتاتيون": "hyputils.hypothesis.HypothesisUtils.delete_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_اوثينتيكاتيد_ابي_كويري": "hyputils.hypothesis.HypothesisUtils.authenticated_api_query",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_باتش_انوتاتيون": "hyputils.hypothesis.HypothesisUtils.patch_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_باتش_حدّث": "hyputils.hypothesis.HypothesisUtils.batch_update",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_بوست_انوتاتيون": "hyputils.hypothesis.HypothesisUtils.post_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_جلب_انوتاتيون": "hyputils.hypothesis.HypothesisUtils.get_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_رأس_انوتاتيون": "hyputils.hypothesis.HypothesisUtils.head_annotation",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش": "hyputils.hypothesis.HypothesisUtils.search",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش_كل": "hyputils.hypothesis.HypothesisUtils.search_all",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش_ورل": "hyputils.hypothesis.HypothesisUtils.search_url",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_كويري_ورل": "hyputils.hypothesis.HypothesisUtils.query_url",
    "هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_ماك_انوتاتيون_بيلود_ويث_تارجيت_وسينج_فقط_نص_كوت": "hyputils.hypothesis.HypothesisUtils.make_annotation_payload_with_target_using_only_text_quote",
    "هيبوتيلس_هيبوثيسيس_يتيركلاس": "hyputils.hypothesis.iterclass",
    "هيبوتيلس_هيبوثيسيس_يد_فروم_شار_لينك": "hyputils.hypothesis.idFromShareLink",
    "هيبوتيلس_وتيلس_ماك_سيمبل_لوجير": "hyputils.utils.makeSimpleLogger",
}

HYPUTILS_CONSTS = {
    "هيبوتيلس_ميميكس_بوبيد_افتراضي_طول": "hyputils.memex.pubid.DEFAULT_LENGTH",
    "هيبوتيلس_ميميكس_بوبيد_الفابيت": "hyputils.memex.pubid.ALPHABET",
    "هيبوتيلس_ميميكس_وتيل_جمّع_جراوبيد_باتيرن": "hyputils.memex.util.group.GROUPID_PATTERN",
    "هيبوتيلس_ميميكس_وتيل_وري_PY2": "hyputils.memex.util.uri.PY2",
    "هيبوتيلس_ميميكس_وتيل_وري_VIA_بريفيكس": "hyputils.memex.util.uri.VIA_PREFIX",
    "هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_QUERY_NAME": "hyputils.memex.util.uri.UNRESERVED_QUERY_NAME",
    "هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_QUERY_VALUE": "hyputils.memex.util.uri.UNRESERVED_QUERY_VALUE",
    "هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_باثسيجمينت": "hyputils.memex.util.uri.UNRESERVED_PATHSEGMENT",
}

IMPORT_MODULES = ['hyputils', 'hyputils.handlers', 'hyputils.hypothesis', 'hyputils.memex.pubid', 'hyputils.memex.schemas.annotation', 'hyputils.memex.schemas.base', 'hyputils.memex.security', 'hyputils.memex.settings', 'hyputils.memex.util.document_claims', 'hyputils.memex.util.group', 'hyputils.memex.util.uri', 'hyputils.memex.util.user', 'hyputils.subscribe', 'hyputils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:hyputils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HYPUTILS_HELP = [
    "# hyputils - مكتبة hyputils للغة APL",
]

_HYPUTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _hyputils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HYPUTILS_CONSTS:
        return HYPUTILS_CONSTS[word]
    if word in HYPUTILS_FUNCS:
        return HYPUTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HYPUTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HYPUTILS_TOKEN.sub(_hyputils_replace, text)
