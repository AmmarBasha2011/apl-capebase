# مكتبة capebase للغة APL

مكتبة capebase للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `capebase`.

## التثبيت

```
عمار مكتبة تحميل capebase
```

أو من داخل مشروعك:

```apl
استورد capebase
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `capebase`، فلازم تكون متسطبة:

```
pip install capebase
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 58، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كابيباس_ابي_API_جينيراتور` | `capebase.api.APIGenerator` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول` | `capebase.auth.access_control.AccessControl` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_أضف_بوليسي` | `capebase.auth.access_control.AccessControl.add_policy` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_أضف_رول_ينهيريتانك` | `capebase.auth.access_control.AccessControl.add_role_inheritance` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_احذف_بوليسي` | `capebase.auth.access_control.AccessControl.remove_policy` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_جلب_اكسيسيبل_ريساورسيس` | `capebase.auth.access_control.AccessControl.get_accessible_resources` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_ينفورك` | `capebase.auth.access_control.AccessControl.enforce` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_بويلد_بوليسي_كونتيكست_يكسبريسيون` | `capebase.auth.access_control.build_policy_context_expression` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_RLS_إعداد` | `capebase.auth.row_level_security.RLSConfig` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_RLS_إعداد_جلب_سيستيم_ماناجيد_فيلدس` | `capebase.auth.row_level_security.RLSConfig.get_system_managed_fields` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_جلب_تابل_اسم` | `capebase.auth.row_level_security.get_table_name` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_جلب_فروم_اوث_يد_مفتاح` | `capebase.auth.row_level_security.get_from_auth_id_key` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي` | `capebase.auth.row_level_security.RowLevelSecurity` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ريجيستير_موديل` | `capebase.auth.row_level_security.RowLevelSecurity.register_model` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_صفّي_كويري` | `capebase.auth.row_level_security.RowLevelSecurity.filter_query` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ضبط_سيستيم_ماناجيد_فيلدس_ستاتيمينت` | `capebase.auth.row_level_security.RowLevelSecurity.set_system_managed_fields_statement` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ضبط_سيستيم_ماناجيد_فيلدس_ورم` | `capebase.auth.row_level_security.RowLevelSecurity.set_system_managed_fields_orm` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_إنشاء` | `capebase.auth.row_level_security.RowLevelSecurity.can_create` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_احذف` | `capebase.auth.row_level_security.RowLevelSecurity.can_delete` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_اقرأ` | `capebase.auth.row_level_security.RowLevelSecurity.can_read` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_حدّث` | `capebase.auth.row_level_security.RowLevelSecurity.can_update` | دالة |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_يكستراكت_تابليس` | `capebase.auth.row_level_security.extract_tables` | دالة |
| `كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس` | `capebase.auth.security.CapeSecurityBase` | دالة |
| `كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس_جلب_كورينت_وسير` | `capebase.auth.security.CapeSecurityBase.get_current_user` | دالة |
| `كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس_ريكويريس_اوث` | `capebase.auth.security.CapeSecurityBase.requires_auth` | دالة |
| `كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي` | `capebase.auth.security.MagicLinkSecurity` | دالة |
| `كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي_إنشاء_ماجيك_لينك` | `capebase.auth.security.MagicLinkSecurity.create_magic_link` | دالة |
| `كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي_فيريفي_ماجيك_لينك` | `capebase.auth.security.MagicLinkSecurity.verify_magic_link` | دالة |
| `كابيباس_اوث_سيكوريتي_ماجيك_لينك_وسير_ستشيما` | `capebase.auth.security.MagicLinkUserSchema` | دالة |
| `كابيباس_اوديت_اوديت_سجل` | `capebase.audit.AuditLog` | دالة |
| `كابيباس_اوديت_ينابل_اوديت_تريل` | `capebase.audit.enable_audit_trail` | دالة |
| `كابيباس_توربو_ستريمس_توربو_ستريمس` | `capebase.turbo_streams.TurboStreams` | دالة |
| `كابيباس_توربو_ستريمس_توربو_ستريمس_إنشاء_راوت` | `capebase.turbo_streams.TurboStreams.create_route` | دالة |
| `كابيباس_توربو_ستريمس_توربو_ستريمس_احذف_راوت` | `capebase.turbo_streams.TurboStreams.delete_route` | دالة |
| `كابيباس_توربو_ستريمس_توربو_ستريمس_جلب_راوت` | `capebase.turbo_streams.TurboStreams.get_route` | دالة |
| `كابيباس_توربو_ستريمس_توربو_ستريمس_حدّث_راوت` | `capebase.turbo_streams.TurboStreams.update_route` | دالة |
| `كابيباس_داتاباس_اسينك_داتاباس_ماناجير` | `capebase.database.AsyncDatabaseManager` | دالة |
| `كابيباس_داتاباس_اسينك_داتاباس_ماناجير_أغلق` | `capebase.database.AsyncDatabaseManager.close` | دالة |
| `كابيباس_داتاباس_اسينك_داتاباس_ماناجير_سيسيون` | `capebase.database.AsyncDatabaseManager.session` | دالة |
| `كابيباس_داتاباس_اسينك_داتاباس_ماناجير_كونيكت` | `capebase.database.AsyncDatabaseManager.connect` | دالة |
| `كابيباس_موديلس_اوث_فيلد` | `capebase.models.AuthField` | دالة |
| `كابيباس_موديلس_اوث_فيلد_جلب_قيمة_فروم_كونتيكست` | `capebase.models.AuthField.get_value_from_context` | دالة |
| `كابيباس_موديلس_اوث_كونتيكست` | `capebase.models.AuthContext` | دالة |
| `كابيباس_موديلس_فروم_كونتيكست` | `capebase.models.from_context` | دالة |
| `كابيباس_موديلس_موديل_تشانج` | `capebase.models.ModelChange` | دالة |
| `كابيباس_موديلس_موديل_تشانج_إلى_جسون` | `capebase.models.ModelChange.to_json` | دالة |
| `كابيباس_موديلس_نوتيفيكاتيون_سجل` | `capebase.models.NotificationLog` | دالة |
| `كابيباس_موديلس_نوتيفيكاتيون_مفتاح` | `capebase.models.NotificationKey` | دالة |
| `كابيباس_نوتيفيكاتيون_برودكاست_تشانيل` | `capebase.notification.BroadcastChannel` | دالة |
| `كابيباس_نوتيفيكاتيون_برودكاست_تشانيل_بوبليش` | `capebase.notification.BroadcastChannel.publish` | دالة |
| `كابيباس_نوتيفيكاتيون_برودكاست_تشانيل_سوبسكريب` | `capebase.notification.BroadcastChannel.subscribe` | دالة |
| `كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين` | `capebase.notification.NotificationEngine` | دالة |
| `كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين_جلب_تشانيل` | `capebase.notification.NotificationEngine.get_channel` | دالة |
| `كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين_نوتيفي` | `capebase.notification.NotificationEngine.notify` | دالة |
| `كابيباس_وتيلس_جلب_وريجينال_حالة` | `capebase.utils.get_original_state` | دالة |
| `كابيباس_يكسيبتيونس_بيرميسيون_دينيد_خطأ` | `capebase.exceptions.PermissionDeniedError` | دالة |
| `كابيباس_يكسيبتيونس_سيستيم_ماناجيد_فيلد_ريكويريد` | `capebase.exceptions.SystemManagedFieldRequired` | دالة |
| `كابيباس_يكسيبتيونس_سيستيم_ماناجيد_فيلد_فيولاتيون` | `capebase.exceptions.SystemManagedFieldViolation` | دالة |
| `كابيباس_اوث_اكسيس_كونترول_افتراضي_MODEL` | `capebase.auth.access_control.DEFAULT_MODEL` | ثابت |
| `كابيباس_اوث_رو_ليفيل_سيكوريتي_ويلدكارد` | `capebase.auth.row_level_security.WILDCARD` | ثابت |
