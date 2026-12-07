# مكتبة hyputils للغة APL

مكتبة hyputils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `hyputils`.

## التثبيت

```
عمار مكتبة تحميل hyputils
```

أو من داخل مشروعك:

```apl
استورد hyputils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `hyputils`، فلازم تكون متسطبة:

```
pip install hyputils
```

## الكلمات اللي بتضيفها

**140 عنصراً عربياً** (الدوال: 132، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هيبوتيلس_سوبسكريب_افتح_كونيكتيون` | `hyputils.subscribe.open_connection` | دالة |
| `هيبوتيلس_سوبسكريب_انوتاتيون_تدفق` | `hyputils.subscribe.AnnotationStream` | دالة |
| `هيبوتيلس_سوبسكريب_انوتاتيون_تدفق_لوب_تارجيت` | `hyputils.subscribe.AnnotationStream.loop_target` | دالة |
| `هيبوتيلس_سوبسكريب_بر_صفّي` | `hyputils.subscribe.preFilter` | دالة |
| `هيبوتيلس_سوبسكريب_بر_صفّي_يكسبورت` | `hyputils.subscribe.preFilter.export` | دالة |
| `هيبوتيلس_سوبسكريب_بروسيس_ميساجيس` | `hyputils.subscribe.process_messages` | دالة |
| `هيبوتيلس_سوبسكريب_بروسيس_ور_يكسيت` | `hyputils.subscribe.process_or_exit` | دالة |
| `هيبوتيلس_سوبسكريب_سيتوب_فيلتيرس` | `hyputils.subscribe.setup_filters` | دالة |
| `هيبوتيلس_سوبسكريب_سيتوب_كونيكتيون` | `hyputils.subscribe.setup_connection` | دالة |
| `هيبوتيلس_سوبسكريب_سيتوب_ويبسوكيت` | `hyputils.subscribe.setup_websocket` | دالة |
| `هيبوتيلس_سوبسكريب_ليستين_فور_يكسيت` | `hyputils.subscribe.listen_for_exit` | دالة |
| `هيبوتيلس_سوبسكريب_مين` | `hyputils.subscribe.main` | دالة |
| `هيبوتيلس_سوبسكريب_هاندلير` | `hyputils.subscribe.Handler` | دالة |
| `هيبوتيلس_سوبسكريب_هاندلير_بروسيس` | `hyputils.subscribe.Handler.process` | دالة |
| `هيبوتيلس_سوبسكريب_يكسيت_لوب` | `hyputils.subscribe.ExitLoop` | دالة |
| `هيبوتيلس_ميميكس_بوبيد_جينيرات` | `hyputils.memex.pubid.generate` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_أساس_JSON_ستشيما` | `hyputils.memex.schemas.base.JSONSchema` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_أساس_JSON_ستشيما_فاليدات` | `hyputils.memex.schemas.base.JSONSchema.validate` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_أساس_فاليداتيون_خطأ` | `hyputils.memex.schemas.base.ValidationError` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_إنشاء_انوتاتيون_ستشيما` | `hyputils.memex.schemas.annotation.CreateAnnotationSchema` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_إنشاء_انوتاتيون_ستشيما_فاليدات` | `hyputils.memex.schemas.annotation.CreateAnnotationSchema.validate` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_انوتاتيون_ستشيما` | `hyputils.memex.schemas.annotation.AnnotationSchema` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_حدّث_انوتاتيون_ستشيما` | `hyputils.memex.schemas.annotation.UpdateAnnotationSchema` | دالة |
| `هيبوتيلس_ميميكس_ستشيماس_انوتاتيون_حدّث_انوتاتيون_ستشيما_فاليدات` | `hyputils.memex.schemas.annotation.UpdateAnnotationSchema.validate` | دالة |
| `هيبوتيلس_ميميكس_سيتينجس_داتاباس_ورل` | `hyputils.memex.settings.database_url` | دالة |
| `هيبوتيلس_ميميكس_سيكوريتي_سيكوريتي` | `hyputils.memex.security.security` | دالة |
| `هيبوتيلس_ميميكس_سيكوريتي_كل_بيرميسيونس_قائمة` | `hyputils.memex.security.AllPermissionsList` | دالة |
| `هيبوتيلس_ميميكس_سيكوريتي_لينيج` | `hyputils.memex.security.lineage` | دالة |
| `هيبوتيلس_ميميكس_سيكوريتي_هل_نونستر_تكرار` | `hyputils.memex.security.is_nonstr_iter` | دالة |
| `هيبوتيلس_ميميكس_وتيل_جمّع_قسّم_جراوبيد` | `hyputils.memex.util.group.split_groupid` | دالة |
| `هيبوتيلس_ميميكس_وتيل_جمّع_هل_جراوبيد` | `hyputils.memex.util.group.is_groupid` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_ميتاس_فروم_بيانات` | `hyputils.memex.util.document_claims.document_metas_from_data` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وري_سيلف_كليم` | `hyputils.memex.util.document_claims.document_uri_self_claim` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_بيانات` | `hyputils.memex.util.document_claims.document_uris_from_data` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_دك` | `hyputils.memex.util.document_claims.document_uris_from_dc` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_لينكس` | `hyputils.memex.util.document_claims.document_uris_from_links` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_هيغوير_بدف` | `hyputils.memex.util.document_claims.document_uris_from_highwire_pdf` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوكومينت_وريس_فروم_هيغوير_دوي` | `hyputils.memex.util.document_claims.document_uris_from_highwire_doi` | دالة |
| `هيبوتيلس_ميميكس_وتيل_دوكومينت_كليمس_دوي_وري_فروم_نص` | `hyputils.memex.util.document_claims.doi_uri_from_string` | دالة |
| `هيبوتيلس_ميميكس_وتيل_وري_نورماليز` | `hyputils.memex.util.uri.normalize` | دالة |
| `هيبوتيلس_ميميكس_وتيل_وسير_قسّم_وسير` | `hyputils.memex.util.user.split_user` | دالة |
| `هيبوتيلس_هاندليرس_انوتاتيون_تزامن_هاندلير` | `hyputils.handlers.annotationSyncHandler` | دالة |
| `هيبوتيلس_هاندليرس_انوتاتيون_تزامن_هاندلير_هاندلير` | `hyputils.handlers.annotationSyncHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_برينت_هاندلير` | `hyputils.handlers.printHandler` | دالة |
| `هيبوتيلس_هاندليرس_برينت_هاندلير_صفّي` | `hyputils.handlers.printHandler.filter` | دالة |
| `هيبوتيلس_هاندليرس_برينت_هاندلير_هاندلير` | `hyputils.handlers.printHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_جلب_صفّي_هاندليرس` | `hyputils.handlers.getFilterHandlers` | دالة |
| `هيبوتيلس_هاندليرس_دب_تزامن_هاندلير` | `hyputils.handlers.dbSyncHandler` | دالة |
| `هيبوتيلس_هاندليرس_دب_تزامن_هاندلير_هاندلير` | `hyputils.handlers.dbSyncHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_زينديسك_هاندلير` | `hyputils.handlers.zendeskHandler` | دالة |
| `هيبوتيلس_هاندليرس_زينديسك_هاندلير_صفّي` | `hyputils.handlers.zendeskHandler.filter` | دالة |
| `هيبوتيلس_هاندليرس_زينديسك_هاندلير_هاندلير` | `hyputils.handlers.zendeskHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_سلاك_هاندلير` | `hyputils.handlers.slackHandler` | دالة |
| `هيبوتيلس_هاندليرس_سلاك_هاندلير_صفّي` | `hyputils.handlers.slackHandler.filter` | دالة |
| `هيبوتيلس_هاندليرس_سلاك_هاندلير_هاندلير` | `hyputils.handlers.slackHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_صفّي_هاندلير` | `hyputils.handlers.filterHandler` | دالة |
| `هيبوتيلس_هاندليرس_صفّي_هاندلير_صفّي` | `hyputils.handlers.filterHandler.filter` | دالة |
| `هيبوتيلس_هاندليرس_صفّي_هاندلير_هاندلير` | `hyputils.handlers.filterHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_هيلبير_تزامن_هاندلير` | `hyputils.handlers.helperSyncHandler` | دالة |
| `هيبوتيلس_هاندليرس_هيلبير_تزامن_هاندلير_هاندلير` | `hyputils.handlers.helperSyncHandler.handler` | دالة |
| `هيبوتيلس_هاندليرس_ويبسوكيت_سيرفير_هاندلير` | `hyputils.handlers.websocketServerHandler` | دالة |
| `هيبوتيلس_هاندليرس_ويبسوكيت_سيرفير_هاندلير_هاندلير` | `hyputils.handlers.websocketServerHandler.handler` | دالة |
| `هيبوتيلس_هيبوثيسيس_J_ينكود` | `hyputils.hypothesis.JEncode` | دالة |
| `هيبوتيلس_هيبوثيسيس_J_ينكود_افتراضي` | `hyputils.hypothesis.JEncode.default` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_ريدير` | `hyputils.hypothesis.AnnoReader` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_ريدير_تشيك_جمّع` | `hyputils.hypothesis.AnnoReader.check_group` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_ريدير_جلب_انوس` | `hyputils.hypothesis.AnnoReader.get_annos` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_ريدير_جلب_انوس_فروم_ملف` | `hyputils.hypothesis.AnnoReader.get_annos_from_file` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_فيتشير` | `hyputils.hypothesis.AnnoFetcher` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_فيتشير_جلب_انوس_فروم_ابي` | `hyputils.hypothesis.AnnoFetcher.get_annos_from_api` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_فيتشير_ه` | `hyputils.hypothesis.AnnoFetcher.h` | دالة |
| `هيبوتيلس_هيبوثيسيس_انو_فيتشير_يلد_فروم_ابي` | `hyputils.hypothesis.AnnoFetcher.yield_from_api` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون` | `hyputils.hypothesis.Annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بول` | `hyputils.hypothesis.AnnotationPool` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_أضف` | `hyputils.hypothesis.AnnotationPool.add` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_جلب_بارينتس` | `hyputils.hypothesis.AnnotationPool.getParents` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_حسب_يد` | `hyputils.hypothesis.AnnotationPool.byId` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بول_ريبليس` | `hyputils.hypothesis.AnnotationPool.replies` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_بيانات` | `hyputils.hypothesis.Annotation.data` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_ديف` | `hyputils.hypothesis.Annotation.diff` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_سيتوب` | `hyputils.hypothesis.Annotation.setup` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_سيند` | `hyputils.hypothesis.Annotation.send` | دالة |
| `هيبوتيلس_هيبوثيسيس_انوتاتيون_فروم_جسون` | `hyputils.hypothesis.Annotation.fromJson` | دالة |
| `هيبوتيلس_هيبوثيسيس_جمّع_إلى_ميمفيل` | `hyputils.hypothesis.group_to_memfile` | دالة |
| `هيبوتيلس_هيبوثيسيس_شار_لينك_فروم_يد` | `hyputils.hypothesis.shareLinkFromId` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير` | `hyputils.hypothesis.Memoizer` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_أضف_انو` | `hyputils.hypothesis.Memoizer.add_anno` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_أضف_ميسينج_انوس` | `hyputils.hypothesis.Memoizer.add_missing_annos` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_جلب_انوس` | `hyputils.hypothesis.Memoizer.get_annos` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انو` | `hyputils.hypothesis.Memoizer.update_anno` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انوس_فروم_ابي` | `hyputils.hypothesis.Memoizer.update_annos_from_api` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_حدّث_انوس_فروم_ابي_ريسبونس` | `hyputils.hypothesis.Memoizer.update_annos_from_api_response` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_ديل_انو` | `hyputils.hypothesis.Memoizer.del_anno` | دالة |
| `هيبوتيلس_هيبوثيسيس_ميمويزير_ميمويز_انوس` | `hyputils.hypothesis.Memoizer.memoize_annos` | دالة |
| `هيبوتيلس_هيبوثيسيس_نوت_وك_خطأ` | `hyputils.hypothesis.NotOkError` | دالة |
| `هيبوتيلس_هيبوثيسيس_نورم` | `hyputils.hypothesis.norm` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيب_انو_يد` | `hyputils.hypothesis.HypAnnoId` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيب_انو_يد_اس_ينسترومينتيد` | `hyputils.hypothesis.HypAnnoId.asInstrumented` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيب_انو_يد_كومباكت` | `hyputils.hypothesis.HypAnnoId.compact` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيب_انو_يد_هتمل_كوري` | `hyputils.hypothesis.HypAnnoId.htmlCurie` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون` | `hyputils.hypothesis.HypothesisAnnotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_بارينت` | `hyputils.hypothesis.HypothesisAnnotation.parent` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_انوتاتيون` | `hyputils.hypothesis.HypothesisAnnotation.is_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_باج_نوت` | `hyputils.hypothesis.HypothesisAnnotation.is_page_note` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_انوتاتيون_هل_ريبلي` | `hyputils.hypothesis.HypothesisAnnotation.is_reply` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير` | `hyputils.hypothesis.HypothesisHelper` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_أضف_انو` | `hyputils.hypothesis.HypothesisHelper.addAnno` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_بوبولات_تاجس` | `hyputils.hypothesis.HypothesisHelper.populateTags` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_جلب_انو_حسب_يد` | `hyputils.hypothesis.HypothesisHelper.getAnnoById` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_جلب_وبجيكت_حسب_يد` | `hyputils.hypothesis.HypothesisHelper.getObjectById` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_تاجس` | `hyputils.hypothesis.HypothesisHelper.byTags` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_يد` | `hyputils.hypothesis.HypothesisHelper.byId` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_حسب_يري` | `hyputils.hypothesis.HypothesisHelper.byIri` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_ديبوبولات_تاجس` | `hyputils.hypothesis.HypothesisHelper.depopulateTags` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_هيلبير_ريسيت` | `hyputils.hypothesis.HypothesisHelper.reset` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس` | `hyputils.hypothesis.HypothesisUtils` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_إنشاء_انوتاتيون_ويث_تارجيت_وسينج_فقط_نص_كوت` | `hyputils.hypothesis.HypothesisUtils.create_annotation_with_target_using_only_text_quote` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_احذف_انوتاتيون` | `hyputils.hypothesis.HypothesisUtils.delete_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_اوثينتيكاتيد_ابي_كويري` | `hyputils.hypothesis.HypothesisUtils.authenticated_api_query` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_باتش_انوتاتيون` | `hyputils.hypothesis.HypothesisUtils.patch_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_باتش_حدّث` | `hyputils.hypothesis.HypothesisUtils.batch_update` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_بوست_انوتاتيون` | `hyputils.hypothesis.HypothesisUtils.post_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_جلب_انوتاتيون` | `hyputils.hypothesis.HypothesisUtils.get_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_رأس_انوتاتيون` | `hyputils.hypothesis.HypothesisUtils.head_annotation` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش` | `hyputils.hypothesis.HypothesisUtils.search` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش_كل` | `hyputils.hypothesis.HypothesisUtils.search_all` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_سيرتش_ورل` | `hyputils.hypothesis.HypothesisUtils.search_url` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_كويري_ورل` | `hyputils.hypothesis.HypothesisUtils.query_url` | دالة |
| `هيبوتيلس_هيبوثيسيس_هيبوثيسيس_وتيلس_ماك_انوتاتيون_بيلود_ويث_تارجيت_وسينج_فقط_نص_كوت` | `hyputils.hypothesis.HypothesisUtils.make_annotation_payload_with_target_using_only_text_quote` | دالة |
| `هيبوتيلس_هيبوثيسيس_يتيركلاس` | `hyputils.hypothesis.iterclass` | دالة |
| `هيبوتيلس_هيبوثيسيس_يد_فروم_شار_لينك` | `hyputils.hypothesis.idFromShareLink` | دالة |
| `هيبوتيلس_وتيلس_ماك_سيمبل_لوجير` | `hyputils.utils.makeSimpleLogger` | دالة |
| `هيبوتيلس_ميميكس_بوبيد_افتراضي_طول` | `hyputils.memex.pubid.DEFAULT_LENGTH` | ثابت |
| `هيبوتيلس_ميميكس_بوبيد_الفابيت` | `hyputils.memex.pubid.ALPHABET` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_جمّع_جراوبيد_باتيرن` | `hyputils.memex.util.group.GROUPID_PATTERN` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_وري_PY2` | `hyputils.memex.util.uri.PY2` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_وري_VIA_بريفيكس` | `hyputils.memex.util.uri.VIA_PREFIX` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_QUERY_NAME` | `hyputils.memex.util.uri.UNRESERVED_QUERY_NAME` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_QUERY_VALUE` | `hyputils.memex.util.uri.UNRESERVED_QUERY_VALUE` | ثابت |
| `هيبوتيلس_ميميكس_وتيل_وري_ونريسيرفيد_باثسيجمينت` | `hyputils.memex.util.uri.UNRESERVED_PATHSEGMENT` | ثابت |
