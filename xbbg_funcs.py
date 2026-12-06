"""مولّد تلقائياً — مكتبة xbbg لـ APL.

مكتبة xbbg للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xbbg، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XBBG_FUNCS = {
    "كسبج_ستشيما_اجيت_ستشيما": "xbbg.schema.aget_schema",
    "كسبج_ستشيما_اجيت_وبيراتيون": "xbbg.schema.aget_operation",
    "كسبج_ستشيما_اجيت_ينوم_قيم": "xbbg.schema.aget_enum_values",
    "كسبج_ستشيما_اليست_فاليد_يليمينتس": "xbbg.schema.alist_valid_elements",
    "كسبج_ستشيما_اليست_وبيراتيونس": "xbbg.schema.alist_operations",
    "كسبج_ستشيما_امسح_ستشيما_ذاكرة_مؤقتة": "xbbg.schema.clear_schema_cache",
    "كسبج_ستشيما_جلب_ستشيما": "xbbg.schema.get_schema",
    "كسبج_ستشيما_جلب_وبيراتيون": "xbbg.schema.get_operation",
    "كسبج_ستشيما_جلب_ينوم_قيم": "xbbg.schema.get_enum_values",
    "كسبج_ستشيما_جينيرات_ستوبس": "xbbg.schema.generate_stubs",
    "كسبج_ستشيما_سيرفيك_ستشيما": "xbbg.schema.ServiceSchema",
    "كسبج_ستشيما_سيرفيك_ستشيما_جلب_وبيراتيون": "xbbg.schema.ServiceSchema.get_operation",
    "كسبج_ستشيما_سيرفيك_ستشيما_فروم_جسون": "xbbg.schema.ServiceSchema.from_json",
    "كسبج_ستشيما_سيرفيك_ستشيما_فروم_قاموس": "xbbg.schema.ServiceSchema.from_dict",
    "كسبج_ستشيما_قائمة_فاليد_يليمينتس": "xbbg.schema.list_valid_elements",
    "كسبج_ستشيما_قائمة_مخزّن_ستشيماس": "xbbg.schema.list_cached_schemas",
    "كسبج_ستشيما_قائمة_وبيراتيونس": "xbbg.schema.list_operations",
    "كسبج_ستشيما_كونفيجور_يد_ستوبس": "xbbg.schema.configure_ide_stubs",
    "كسبج_ستشيما_وبيراتيون_ستشيما": "xbbg.schema.OperationSchema",
    "كسبج_ستشيما_وبيراتيون_ستشيما_فروم_قاموس": "xbbg.schema.OperationSchema.from_dict",
    "كسبج_ستشيما_يليمينت_معلومات": "xbbg.schema.ElementInfo",
    "كسبج_ستشيما_يليمينت_معلومات_فروم_قاموس": "xbbg.schema.ElementInfo.from_dict",
    "كسبج_ستشيما_ينفاليدات_ستشيما": "xbbg.schema.invalidate_schema",
    "كسبج_فيلد_ذاكرة_مؤقتة_اريسولف_فيلد_أنواع": "xbbg.field_cache.aresolve_field_types",
    "كسبج_فيلد_ذاكرة_مؤقتة_امسح_فيلد_ذاكرة_مؤقتة": "xbbg.field_cache.clear_field_cache",
    "كسبج_فيلد_ذاكرة_مؤقتة_جلب_فيلد_ذاكرة_مؤقتة_إحصاءات": "xbbg.field_cache.get_field_cache_stats",
    "كسبج_فيلد_ذاكرة_مؤقتة_جلب_فيلد_معلومات": "xbbg.field_cache.get_field_info",
    "كسبج_فيلد_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فيلد_أنواع": "xbbg.field_cache.cache_field_types",
    "كسبج_فيلد_ذاكرة_مؤقتة_ريسولف_فيلد_أنواع": "xbbg.field_cache.resolve_field_types",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_معلومات": "xbbg.field_cache.FieldInfo",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة": "xbbg.field_cache.FieldTypeCache",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_اريسولف_أنواع": "xbbg.field_cache.FieldTypeCache.aresolve_types",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة": "xbbg.field_cache.FieldTypeCache.clear_cache",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_جلب_فيلد_معلومات": "xbbg.field_cache.FieldTypeCache.get_field_info",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فيلد_أنواع": "xbbg.field_cache.FieldTypeCache.cache_field_types",
    "كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_ريسولف_أنواع": "xbbg.field_cache.FieldTypeCache.resolve_types",
}

XBBG_CONSTS = {
    "كسبج_TYPE_تشيكينج": "xbbg.TYPE_CHECKING",
    "كسبج_فيلد_ذاكرة_مؤقتة_TYPE_تشيكينج": "xbbg.field_cache.TYPE_CHECKING",
}

IMPORT_MODULES = ['xbbg', 'xbbg.field_cache', 'xbbg.schema']
IMPORT_CHECK = r"(?<![\w.])(?:xbbg)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XBBG_HELP = [
    "# xbbg - مكتبة xbbg للغة APL",
]

_XBBG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xbbg_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XBBG_CONSTS:
        return XBBG_CONSTS[word]
    if word in XBBG_FUNCS:
        return XBBG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XBBG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XBBG_TOKEN.sub(_xbbg_replace, text)
