Last updated: 2026-12-10

# مكتبة cronsim للغة APL

مكتبة cronsim للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cronsim`.

## التثبيت

```
عمار مكتبة تحميل cronsim
```

أو من داخل مشروعك:

```apl
استورد cronsim
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cronsim`، فلازم تكون متسطبة:

```
pip install cronsim
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 65، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرونسيم_كرونسيم_آخر_ويكدي` | `cronsim.cronsim.last_weekday` | دالة |
| `كرونسيم_كرونسيم_فيلد` | `cronsim.cronsim.Field` | دالة |
| `كرونسيم_كرونسيم_فيلد_بارس` | `cronsim.cronsim.Field.parse` | دالة |
| `كرونسيم_كرونسيم_فيلد_صحيح` | `cronsim.cronsim.Field.int` | دالة |
| `كرونسيم_كرونسيم_فيلد_مسج` | `cronsim.cronsim.Field.msg` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم` | `cronsim.cronsim.CronSim` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك` | `cronsim.cronsim.CronSim.advance` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك_ثانية` | `cronsim.cronsim.CronSim.advance_second` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك_دقيقة` | `cronsim.cronsim.CronSim.advance_minute` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك_ساعة` | `cronsim.cronsim.CronSim.advance_hour` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك_شهر` | `cronsim.cronsim.CronSim.advance_month` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_ادفانك_يوم` | `cronsim.cronsim.CronSim.advance_day` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس` | `cronsim.cronsim.CronSim.reverse` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس_ثانية` | `cronsim.cronsim.CronSim.reverse_second` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس_دقيقة` | `cronsim.cronsim.CronSim.reverse_minute` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس_ساعة` | `cronsim.cronsim.CronSim.reverse_hour` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس_شهر` | `cronsim.cronsim.CronSim.reverse_month` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_اعكس_يوم` | `cronsim.cronsim.CronSim.reverse_day` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_تيك` | `cronsim.cronsim.CronSim.tick` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_خطأ` | `cronsim.cronsim.CronSimError` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_طابق_دو` | `cronsim.cronsim.CronSim.match_dow` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_طابق_دوم` | `cronsim.cronsim.CronSim.match_dom` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_طابق_يوم` | `cronsim.cronsim.CronSim.match_day` | دالة |
| `كرونسيم_كرونسيم_كرون_سيم_يكسبلين` | `cronsim.cronsim.CronSim.explain` | دالة |
| `كرونسيم_كرونسيم_هل_يماجيناري` | `cronsim.cronsim.is_imaginary` | دالة |
| `كرونسيم_يكسبلين_اربط` | `cronsim.explain.join` | دالة |
| `كرونسيم_يكسبلين_ترتيبي` | `cronsim.explain.ordinal` | دالة |
| `كرونسيم_يكسبلين_تسلسل` | `cronsim.explain.Sequence` | دالة |
| `كرونسيم_يكسبلين_تسلسل_هل_ستار` | `cronsim.explain.Sequence.is_star` | دالة |
| `كرونسيم_يكسبلين_تسلسل_هل_سينجل` | `cronsim.explain.Sequence.is_single` | دالة |
| `كرونسيم_يكسبلين_ثانية` | `cronsim.explain.Second` | دالة |
| `كرونسيم_يكسبلين_ثانية_فورمات` | `cronsim.explain.Second.format` | دالة |
| `كرونسيم_يكسبلين_دقيقة` | `cronsim.explain.Minute` | دالة |
| `كرونسيم_يكسبلين_دقيقة_فورمات` | `cronsim.explain.Minute.format` | دالة |
| `كرونسيم_يكسبلين_ساعة` | `cronsim.explain.Hour` | دالة |
| `كرونسيم_يكسبلين_ساعة_فورمات` | `cronsim.explain.Hour.format` | دالة |
| `كرونسيم_يكسبلين_شهر` | `cronsim.explain.Month` | دالة |
| `كرونسيم_يكسبلين_شهر_فورمات_سينجل` | `cronsim.explain.Month.format_single` | دالة |
| `كرونسيم_يكسبلين_شهر_لابيل` | `cronsim.explain.Month.label` | دالة |
| `كرونسيم_يكسبلين_فورمات_وقت` | `cronsim.explain.format_time` | دالة |
| `كرونسيم_يكسبلين_فيلد` | `cronsim.explain.Field` | دالة |
| `كرونسيم_يكسبلين_فيلد_بارس` | `cronsim.explain.Field.parse` | دالة |
| `كرونسيم_يكسبلين_فيلد_سينجليس` | `cronsim.explain.Field.singles` | دالة |
| `كرونسيم_يكسبلين_فيلد_فورمات` | `cronsim.explain.Field.format` | دالة |
| `كرونسيم_يكسبلين_فيلد_فورمات_الترتيب` | `cronsim.explain.Field.format_nth` | دالة |
| `كرونسيم_يكسبلين_فيلد_فورمات_تسلسل` | `cronsim.explain.Field.format_seq` | دالة |
| `كرونسيم_يكسبلين_فيلد_فورمات_سينجل` | `cronsim.explain.Field.format_single` | دالة |
| `كرونسيم_يكسبلين_فيلد_فورمات_يفيري` | `cronsim.explain.Field.format_every` | دالة |
| `كرونسيم_يكسبلين_فيلد_لابيل` | `cronsim.explain.Field.label` | دالة |
| `كرونسيم_يكسبلين_ويكدي` | `cronsim.explain.Weekday` | دالة |
| `كرونسيم_يكسبلين_ويكدي_فورمات_الترتيب` | `cronsim.explain.Weekday.format_nth` | دالة |
| `كرونسيم_يكسبلين_ويكدي_فورمات_تسلسل` | `cronsim.explain.Weekday.format_seq` | دالة |
| `كرونسيم_يكسبلين_ويكدي_فورمات_سينجل` | `cronsim.explain.Weekday.format_single` | دالة |
| `كرونسيم_يكسبلين_ويكدي_لابيل` | `cronsim.explain.Weekday.label` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون` | `cronsim.explain.Expression` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون_ترانسلات_تاريخ` | `cronsim.explain.Expression.translate_date` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون_ترانسلات_وقت` | `cronsim.explain.Expression.translate_time` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون_وبتيميزيد_تيميس` | `cronsim.explain.Expression.optimized_times` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون_وبتيميزيد_داتيس` | `cronsim.explain.Expression.optimized_dates` | دالة |
| `كرونسيم_يكسبلين_يكسبريسيون_يكسبلين` | `cronsim.explain.Expression.explain` | دالة |
| `كرونسيم_يكسبلين_يكسبلين` | `cronsim.explain.explain` | دالة |
| `كرونسيم_يكسبلين_يوم` | `cronsim.explain.Day` | دالة |
| `كرونسيم_يكسبلين_يوم_فورمات` | `cronsim.explain.Day.format` | دالة |
| `كرونسيم_يكسبلين_يوم_فورمات_الترتيب` | `cronsim.explain.Day.format_nth` | دالة |
| `كرونسيم_يكسبلين_يوم_فورمات_سينجل` | `cronsim.explain.Day.format_single` | دالة |
| `كرونسيم_كرونسيم_فيلد_DAY` | `cronsim.cronsim.Field.DAY` | ثابت |
| `كرونسيم_كرونسيم_فيلد_DOW` | `cronsim.cronsim.Field.DOW` | ثابت |
| `كرونسيم_كرونسيم_فيلد_HOUR` | `cronsim.cronsim.Field.HOUR` | ثابت |
| `كرونسيم_كرونسيم_فيلد_MONTH` | `cronsim.cronsim.Field.MONTH` | ثابت |
| `كرونسيم_كرونسيم_فيلد_ثانية` | `cronsim.cronsim.Field.SECOND` | ثابت |
| `كرونسيم_كرونسيم_فيلد_دقيقة` | `cronsim.cronsim.Field.MINUTE` | ثابت |
| `كرونسيم_كرونسيم_كرون_سيم_LAST` | `cronsim.cronsim.CronSim.LAST` | ثابت |
| `كرونسيم_كرونسيم_كرون_سيم_LAST_ويكدي` | `cronsim.cronsim.CronSim.LAST_WEEKDAY` | ثابت |
