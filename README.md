# مكتبة kibana_ql للغة APL

مكتبة kibana_ql للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kibana_ql`.

## التثبيت

```
عمار مكتبة تحميل kibana_ql
```

أو من داخل مشروعك:

```apl
استورد kibana_ql
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kibana_ql`، فلازم تكون متسطبة:

```
pip install kibana_ql
```

## الكلمات اللي بتضيفها

**42 عنصراً عربياً** (الدوال: 42، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كيبانا_قل_كقل_فيسيتور` | `kibana_ql.kql.Visitor` | دالة |
| `كيبانا_قل_كقل_فيسيتور_جينيريك_فيسيت` | `kibana_ql.kql.Visitor.generic_visit` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_اند` | `kibana_ql.kql.Visitor.visit_And` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_اند_قائمة_من_قيم` | `kibana_ql.kql.Visitor.visit_AndListOfValues` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_اند_كويري` | `kibana_ql.kql.Visitor.visit_AndQuery` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_بدء` | `kibana_ql.kql.Visitor.visit_start` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_سباك` | `kibana_ql.kql.Visitor.visit_Space` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_سبيسيال_تشاراكتير` | `kibana_ql.kql.Visitor.visit_SpecialCharacter` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_سوب_كويري` | `kibana_ql.kql.Visitor.visit_SubQuery` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد` | `kibana_ql.kql.Visitor.visit_Field` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد_قيمة_يكسبريسيون` | `kibana_ql.kql.Visitor.visit_FieldValueExpression` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_فيلد_مدى_يكسبريسيون` | `kibana_ql.kql.Visitor.visit_FieldRangeExpression` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_قائمة_من_قيم` | `kibana_ql.kql.Visitor.visit_ListOfValues` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_قيمة` | `kibana_ql.kql.Visitor.visit_Value` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_قيمة_يكسبريسيون` | `kibana_ql.kql.Visitor.visit_ValueExpression` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_كوتيد_تشاراكتير` | `kibana_ql.kql.Visitor.visit_QuotedCharacter` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_كوتيد_نص` | `kibana_ql.kql.Visitor.visit_QuotedString` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_كيورد` | `kibana_ql.kql.Visitor.visit_Keyword` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ليتيرال` | `kibana_ql.kql.Visitor.visit_Literal` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_مدى_وبيراتور` | `kibana_ql.kql.Visitor.visit_RangeOperator` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_نوت` | `kibana_ql.kql.Visitor.visit_Not` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_نوت_قائمة_من_قيم` | `kibana_ql.kql.Visitor.visit_NotListOfValues` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_نوت_كويري` | `kibana_ql.kql.Visitor.visit_NotQuery` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_نيستيد_كويري` | `kibana_ql.kql.Visitor.visit_NestedQuery` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_هيكس_ديجيت` | `kibana_ql.kql.Visitor.visit_HexDigit` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_وبتيونال_سباك` | `kibana_ql.kql.Visitor.visit_OptionalSpace` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ور` | `kibana_ql.kql.Visitor.visit_Or` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ور_قائمة_من_قيم` | `kibana_ql.kql.Visitor.visit_OrListOfValues` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ور_كويري` | `kibana_ql.kql.Visitor.visit_OrQuery` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ونكوتيد_تشاراكتير` | `kibana_ql.kql.Visitor.visit_UnquotedCharacter` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ونكوتيد_ليتيرال` | `kibana_ql.kql.Visitor.visit_UnquotedLiteral` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ونيكود_تسلسل` | `kibana_ql.kql.Visitor.visit_UnicodeSequence` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_ويلدكارد` | `kibana_ql.kql.Visitor.visit_Wildcard` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_سبيسيال_تشاراكتير` | `kibana_ql.kql.Visitor.visit_EscapedSpecialCharacter` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_كيورد` | `kibana_ql.kql.Visitor.visit_EscapedKeyword` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_ونيكود_تسلسل` | `kibana_ql.kql.Visitor.visit_EscapedUnicodeSequence` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_يسكابيد_وهيتيسباك` | `kibana_ql.kql.Visitor.visit_EscapedWhitespace` | دالة |
| `كيبانا_قل_كقل_فيسيتور_فيسيت_يكسبريسيون` | `kibana_ql.kql.Visitor.visit_Expression` | دالة |
| `كيبانا_قل_كقل_كقل_بارسير` | `kibana_ql.kql.KqlParser` | دالة |
| `كيبانا_قل_كقل_كقل_بارسير_است` | `kibana_ql.kql.KqlParser.ast` | دالة |
| `كيبانا_قل_كقل_كقل_بارسير_بارس` | `kibana_ql.kql.KqlParser.parse` | دالة |
| `كيبانا_قل_كقل_ونيسكاب` | `kibana_ql.kql.unescape` | دالة |
