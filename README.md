Last updated: 2026-12-06

# مكتبة xbbg للغة APL

مكتبة xbbg للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xbbg`.

## التثبيت

```
عمار مكتبة تحميل xbbg
```

أو من داخل مشروعك:

```apl
استورد xbbg
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xbbg`، فلازم تكون متسطبة:

```
pip install xbbg
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 36، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كسبج_ستشيما_اجيت_ستشيما` | `xbbg.schema.aget_schema` | دالة |
| `كسبج_ستشيما_اجيت_وبيراتيون` | `xbbg.schema.aget_operation` | دالة |
| `كسبج_ستشيما_اجيت_ينوم_قيم` | `xbbg.schema.aget_enum_values` | دالة |
| `كسبج_ستشيما_اليست_فاليد_يليمينتس` | `xbbg.schema.alist_valid_elements` | دالة |
| `كسبج_ستشيما_اليست_وبيراتيونس` | `xbbg.schema.alist_operations` | دالة |
| `كسبج_ستشيما_امسح_ستشيما_ذاكرة_مؤقتة` | `xbbg.schema.clear_schema_cache` | دالة |
| `كسبج_ستشيما_جلب_ستشيما` | `xbbg.schema.get_schema` | دالة |
| `كسبج_ستشيما_جلب_وبيراتيون` | `xbbg.schema.get_operation` | دالة |
| `كسبج_ستشيما_جلب_ينوم_قيم` | `xbbg.schema.get_enum_values` | دالة |
| `كسبج_ستشيما_جينيرات_ستوبس` | `xbbg.schema.generate_stubs` | دالة |
| `كسبج_ستشيما_سيرفيك_ستشيما` | `xbbg.schema.ServiceSchema` | دالة |
| `كسبج_ستشيما_سيرفيك_ستشيما_جلب_وبيراتيون` | `xbbg.schema.ServiceSchema.get_operation` | دالة |
| `كسبج_ستشيما_سيرفيك_ستشيما_فروم_جسون` | `xbbg.schema.ServiceSchema.from_json` | دالة |
| `كسبج_ستشيما_سيرفيك_ستشيما_فروم_قاموس` | `xbbg.schema.ServiceSchema.from_dict` | دالة |
| `كسبج_ستشيما_قائمة_فاليد_يليمينتس` | `xbbg.schema.list_valid_elements` | دالة |
| `كسبج_ستشيما_قائمة_مخزّن_ستشيماس` | `xbbg.schema.list_cached_schemas` | دالة |
| `كسبج_ستشيما_قائمة_وبيراتيونس` | `xbbg.schema.list_operations` | دالة |
| `كسبج_ستشيما_كونفيجور_يد_ستوبس` | `xbbg.schema.configure_ide_stubs` | دالة |
| `كسبج_ستشيما_وبيراتيون_ستشيما` | `xbbg.schema.OperationSchema` | دالة |
| `كسبج_ستشيما_وبيراتيون_ستشيما_فروم_قاموس` | `xbbg.schema.OperationSchema.from_dict` | دالة |
| `كسبج_ستشيما_يليمينت_معلومات` | `xbbg.schema.ElementInfo` | دالة |
| `كسبج_ستشيما_يليمينت_معلومات_فروم_قاموس` | `xbbg.schema.ElementInfo.from_dict` | دالة |
| `كسبج_ستشيما_ينفاليدات_ستشيما` | `xbbg.schema.invalidate_schema` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_اريسولف_فيلد_أنواع` | `xbbg.field_cache.aresolve_field_types` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_امسح_فيلد_ذاكرة_مؤقتة` | `xbbg.field_cache.clear_field_cache` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_جلب_فيلد_ذاكرة_مؤقتة_إحصاءات` | `xbbg.field_cache.get_field_cache_stats` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_جلب_فيلد_معلومات` | `xbbg.field_cache.get_field_info` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فيلد_أنواع` | `xbbg.field_cache.cache_field_types` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_ريسولف_فيلد_أنواع` | `xbbg.field_cache.resolve_field_types` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_معلومات` | `xbbg.field_cache.FieldInfo` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة` | `xbbg.field_cache.FieldTypeCache` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_اريسولف_أنواع` | `xbbg.field_cache.FieldTypeCache.aresolve_types` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_امسح_ذاكرة_مؤقتة` | `xbbg.field_cache.FieldTypeCache.clear_cache` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_جلب_فيلد_معلومات` | `xbbg.field_cache.FieldTypeCache.get_field_info` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_ذاكرة_مؤقتة_فيلد_أنواع` | `xbbg.field_cache.FieldTypeCache.cache_field_types` | دالة |
| `كسبج_فيلد_ذاكرة_مؤقتة_فيلد_نوع_ذاكرة_مؤقتة_ريسولف_أنواع` | `xbbg.field_cache.FieldTypeCache.resolve_types` | دالة |
| `كسبج_TYPE_تشيكينج` | `xbbg.TYPE_CHECKING` | ثابت |
| `كسبج_فيلد_ذاكرة_مؤقتة_TYPE_تشيكينج` | `xbbg.field_cache.TYPE_CHECKING` | ثابت |
