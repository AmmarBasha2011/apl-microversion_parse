Last updated: 2026-12-06

# مكتبة microversion_parse للغة APL

مكتبة microversion_parse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `microversion_parse`.

## التثبيت

```
عمار مكتبة تحميل microversion_parse
```

أو من داخل مشروعك:

```apl
استورد microversion_parse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `microversion_parse`، فلازم تكون متسطبة:

```
pip install microversion_parse
```

## الكلمات اللي بتضيفها

**15 عنصراً عربياً** (الدوال: 12، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميكروفيرسيون_بارس_بارس_فيرسيون_نص` | `microversion_parse.parse_version_string` | دالة |
| `ميكروفيرسيون_بارس_تشيك_ستاندارد_هيدير` | `microversion_parse.check_standard_header` | دالة |
| `ميكروفيرسيون_بارس_تشيك_ليجاسي_هيديرس` | `microversion_parse.check_legacy_headers` | دالة |
| `ميكروفيرسيون_بارس_جلب_فيرسيون` | `microversion_parse.get_version` | دالة |
| `ميكروفيرسيون_بارس_فولد_هيديرس` | `microversion_parse.fold_headers` | دالة |
| `ميكروفيرسيون_بارس_فيرسيون` | `microversion_parse.Version` | دالة |
| `ميكروفيرسيون_بارس_فيرسيون_مدى` | `microversion_parse.VersionRange` | دالة |
| `ميكروفيرسيون_بارس_فيرسيون_مدى_وفيرلابس` | `microversion_parse.VersionRange.overlaps` | دالة |
| `ميكروفيرسيون_بارس_فيرسيون_مطابقات` | `microversion_parse.Version.matches` | دالة |
| `ميكروفيرسيون_بارس_ميدليوار_ميكروفيرسيون_ميدليوار` | `microversion_parse.middleware.MicroversionMiddleware` | دالة |
| `ميكروفيرسيون_بارس_هيديرس_فروم_وسجي_ينفيرون` | `microversion_parse.headers_from_wsgi_environ` | دالة |
| `ميكروفيرسيون_بارس_يكستراكت_فيرسيون` | `microversion_parse.extract_version` | دالة |
| `ميكروفيرسيون_بارس_ستاندارد_هيدير` | `microversion_parse.STANDARD_HEADER` | ثابت |
| `ميكروفيرسيون_بارس_ميدليوار_TYPE_تشيكينج` | `microversion_parse.middleware.TYPE_CHECKING` | ثابت |
| `ميكروفيرسيون_بارس_ينفيرون_HTTP_هيدير_FMT` | `microversion_parse.ENVIRON_HTTP_HEADER_FMT` | ثابت |
