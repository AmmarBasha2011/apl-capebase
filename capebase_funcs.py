"""مولّد تلقائياً — مكتبة capebase لـ APL.

مكتبة capebase للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية capebase، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CAPEBASE_FUNCS = {
    "كابيباس_ابي_API_جينيراتور": "capebase.api.APIGenerator",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول": "capebase.auth.access_control.AccessControl",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_أضف_بوليسي": "capebase.auth.access_control.AccessControl.add_policy",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_أضف_رول_ينهيريتانك": "capebase.auth.access_control.AccessControl.add_role_inheritance",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_احذف_بوليسي": "capebase.auth.access_control.AccessControl.remove_policy",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_جلب_اكسيسيبل_ريساورسيس": "capebase.auth.access_control.AccessControl.get_accessible_resources",
    "كابيباس_اوث_اكسيس_كونترول_اكسيس_كونترول_ينفورك": "capebase.auth.access_control.AccessControl.enforce",
    "كابيباس_اوث_اكسيس_كونترول_بويلد_بوليسي_كونتيكست_يكسبريسيون": "capebase.auth.access_control.build_policy_context_expression",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_RLS_إعداد": "capebase.auth.row_level_security.RLSConfig",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_RLS_إعداد_جلب_سيستيم_ماناجيد_فيلدس": "capebase.auth.row_level_security.RLSConfig.get_system_managed_fields",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_جلب_تابل_اسم": "capebase.auth.row_level_security.get_table_name",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_جلب_فروم_اوث_يد_مفتاح": "capebase.auth.row_level_security.get_from_auth_id_key",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي": "capebase.auth.row_level_security.RowLevelSecurity",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ريجيستير_موديل": "capebase.auth.row_level_security.RowLevelSecurity.register_model",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_صفّي_كويري": "capebase.auth.row_level_security.RowLevelSecurity.filter_query",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ضبط_سيستيم_ماناجيد_فيلدس_ستاتيمينت": "capebase.auth.row_level_security.RowLevelSecurity.set_system_managed_fields_statement",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_ضبط_سيستيم_ماناجيد_فيلدس_ورم": "capebase.auth.row_level_security.RowLevelSecurity.set_system_managed_fields_orm",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_إنشاء": "capebase.auth.row_level_security.RowLevelSecurity.can_create",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_احذف": "capebase.auth.row_level_security.RowLevelSecurity.can_delete",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_اقرأ": "capebase.auth.row_level_security.RowLevelSecurity.can_read",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_رو_ليفيل_سيكوريتي_كان_حدّث": "capebase.auth.row_level_security.RowLevelSecurity.can_update",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_يكستراكت_تابليس": "capebase.auth.row_level_security.extract_tables",
    "كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس": "capebase.auth.security.CapeSecurityBase",
    "كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس_جلب_كورينت_وسير": "capebase.auth.security.CapeSecurityBase.get_current_user",
    "كابيباس_اوث_سيكوريتي_كاب_سيكوريتي_أساس_ريكويريس_اوث": "capebase.auth.security.CapeSecurityBase.requires_auth",
    "كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي": "capebase.auth.security.MagicLinkSecurity",
    "كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي_إنشاء_ماجيك_لينك": "capebase.auth.security.MagicLinkSecurity.create_magic_link",
    "كابيباس_اوث_سيكوريتي_ماجيك_لينك_سيكوريتي_فيريفي_ماجيك_لينك": "capebase.auth.security.MagicLinkSecurity.verify_magic_link",
    "كابيباس_اوث_سيكوريتي_ماجيك_لينك_وسير_ستشيما": "capebase.auth.security.MagicLinkUserSchema",
    "كابيباس_اوديت_اوديت_سجل": "capebase.audit.AuditLog",
    "كابيباس_اوديت_ينابل_اوديت_تريل": "capebase.audit.enable_audit_trail",
    "كابيباس_توربو_ستريمس_توربو_ستريمس": "capebase.turbo_streams.TurboStreams",
    "كابيباس_توربو_ستريمس_توربو_ستريمس_إنشاء_راوت": "capebase.turbo_streams.TurboStreams.create_route",
    "كابيباس_توربو_ستريمس_توربو_ستريمس_احذف_راوت": "capebase.turbo_streams.TurboStreams.delete_route",
    "كابيباس_توربو_ستريمس_توربو_ستريمس_جلب_راوت": "capebase.turbo_streams.TurboStreams.get_route",
    "كابيباس_توربو_ستريمس_توربو_ستريمس_حدّث_راوت": "capebase.turbo_streams.TurboStreams.update_route",
    "كابيباس_داتاباس_اسينك_داتاباس_ماناجير": "capebase.database.AsyncDatabaseManager",
    "كابيباس_داتاباس_اسينك_داتاباس_ماناجير_أغلق": "capebase.database.AsyncDatabaseManager.close",
    "كابيباس_داتاباس_اسينك_داتاباس_ماناجير_سيسيون": "capebase.database.AsyncDatabaseManager.session",
    "كابيباس_داتاباس_اسينك_داتاباس_ماناجير_كونيكت": "capebase.database.AsyncDatabaseManager.connect",
    "كابيباس_موديلس_اوث_فيلد": "capebase.models.AuthField",
    "كابيباس_موديلس_اوث_فيلد_جلب_قيمة_فروم_كونتيكست": "capebase.models.AuthField.get_value_from_context",
    "كابيباس_موديلس_اوث_كونتيكست": "capebase.models.AuthContext",
    "كابيباس_موديلس_فروم_كونتيكست": "capebase.models.from_context",
    "كابيباس_موديلس_موديل_تشانج": "capebase.models.ModelChange",
    "كابيباس_موديلس_موديل_تشانج_إلى_جسون": "capebase.models.ModelChange.to_json",
    "كابيباس_موديلس_نوتيفيكاتيون_سجل": "capebase.models.NotificationLog",
    "كابيباس_موديلس_نوتيفيكاتيون_مفتاح": "capebase.models.NotificationKey",
    "كابيباس_نوتيفيكاتيون_برودكاست_تشانيل": "capebase.notification.BroadcastChannel",
    "كابيباس_نوتيفيكاتيون_برودكاست_تشانيل_بوبليش": "capebase.notification.BroadcastChannel.publish",
    "كابيباس_نوتيفيكاتيون_برودكاست_تشانيل_سوبسكريب": "capebase.notification.BroadcastChannel.subscribe",
    "كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين": "capebase.notification.NotificationEngine",
    "كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين_جلب_تشانيل": "capebase.notification.NotificationEngine.get_channel",
    "كابيباس_نوتيفيكاتيون_نوتيفيكاتيون_ينجين_نوتيفي": "capebase.notification.NotificationEngine.notify",
    "كابيباس_وتيلس_جلب_وريجينال_حالة": "capebase.utils.get_original_state",
    "كابيباس_يكسيبتيونس_بيرميسيون_دينيد_خطأ": "capebase.exceptions.PermissionDeniedError",
    "كابيباس_يكسيبتيونس_سيستيم_ماناجيد_فيلد_ريكويريد": "capebase.exceptions.SystemManagedFieldRequired",
    "كابيباس_يكسيبتيونس_سيستيم_ماناجيد_فيلد_فيولاتيون": "capebase.exceptions.SystemManagedFieldViolation",
}

CAPEBASE_CONSTS = {
    "كابيباس_اوث_اكسيس_كونترول_افتراضي_MODEL": "capebase.auth.access_control.DEFAULT_MODEL",
    "كابيباس_اوث_رو_ليفيل_سيكوريتي_ويلدكارد": "capebase.auth.row_level_security.WILDCARD",
}

IMPORT_MODULES = ['capebase', 'capebase.api', 'capebase.audit', 'capebase.auth.access_control', 'capebase.auth.row_level_security', 'capebase.auth.security', 'capebase.database', 'capebase.exceptions', 'capebase.models', 'capebase.notification', 'capebase.turbo_streams', 'capebase.utils']
IMPORT_CHECK = r"(?<![\w.])(?:capebase)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CAPEBASE_HELP = [
    "# capebase - مكتبة capebase للغة APL",
]

_CAPEBASE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _capebase_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CAPEBASE_CONSTS:
        return CAPEBASE_CONSTS[word]
    if word in CAPEBASE_FUNCS:
        return CAPEBASE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CAPEBASE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CAPEBASE_TOKEN.sub(_capebase_replace, text)
