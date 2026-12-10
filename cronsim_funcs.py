"""مولّد تلقائياً — مكتبة cronsim لـ APL.

مكتبة cronsim للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cronsim، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRONSIM_FUNCS = {
    "كرونسيم_كرونسيم_آخر_ويكدي": "cronsim.cronsim.last_weekday",
    "كرونسيم_كرونسيم_فيلد": "cronsim.cronsim.Field",
    "كرونسيم_كرونسيم_فيلد_بارس": "cronsim.cronsim.Field.parse",
    "كرونسيم_كرونسيم_فيلد_صحيح": "cronsim.cronsim.Field.int",
    "كرونسيم_كرونسيم_فيلد_مسج": "cronsim.cronsim.Field.msg",
    "كرونسيم_كرونسيم_كرون_سيم": "cronsim.cronsim.CronSim",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك": "cronsim.cronsim.CronSim.advance",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك_ثانية": "cronsim.cronsim.CronSim.advance_second",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك_دقيقة": "cronsim.cronsim.CronSim.advance_minute",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك_ساعة": "cronsim.cronsim.CronSim.advance_hour",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك_شهر": "cronsim.cronsim.CronSim.advance_month",
    "كرونسيم_كرونسيم_كرون_سيم_ادفانك_يوم": "cronsim.cronsim.CronSim.advance_day",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس": "cronsim.cronsim.CronSim.reverse",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس_ثانية": "cronsim.cronsim.CronSim.reverse_second",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس_دقيقة": "cronsim.cronsim.CronSim.reverse_minute",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس_ساعة": "cronsim.cronsim.CronSim.reverse_hour",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس_شهر": "cronsim.cronsim.CronSim.reverse_month",
    "كرونسيم_كرونسيم_كرون_سيم_اعكس_يوم": "cronsim.cronsim.CronSim.reverse_day",
    "كرونسيم_كرونسيم_كرون_سيم_تيك": "cronsim.cronsim.CronSim.tick",
    "كرونسيم_كرونسيم_كرون_سيم_خطأ": "cronsim.cronsim.CronSimError",
    "كرونسيم_كرونسيم_كرون_سيم_طابق_دو": "cronsim.cronsim.CronSim.match_dow",
    "كرونسيم_كرونسيم_كرون_سيم_طابق_دوم": "cronsim.cronsim.CronSim.match_dom",
    "كرونسيم_كرونسيم_كرون_سيم_طابق_يوم": "cronsim.cronsim.CronSim.match_day",
    "كرونسيم_كرونسيم_كرون_سيم_يكسبلين": "cronsim.cronsim.CronSim.explain",
    "كرونسيم_كرونسيم_هل_يماجيناري": "cronsim.cronsim.is_imaginary",
    "كرونسيم_يكسبلين_اربط": "cronsim.explain.join",
    "كرونسيم_يكسبلين_ترتيبي": "cronsim.explain.ordinal",
    "كرونسيم_يكسبلين_تسلسل": "cronsim.explain.Sequence",
    "كرونسيم_يكسبلين_تسلسل_هل_ستار": "cronsim.explain.Sequence.is_star",
    "كرونسيم_يكسبلين_تسلسل_هل_سينجل": "cronsim.explain.Sequence.is_single",
    "كرونسيم_يكسبلين_ثانية": "cronsim.explain.Second",
    "كرونسيم_يكسبلين_ثانية_فورمات": "cronsim.explain.Second.format",
    "كرونسيم_يكسبلين_دقيقة": "cronsim.explain.Minute",
    "كرونسيم_يكسبلين_دقيقة_فورمات": "cronsim.explain.Minute.format",
    "كرونسيم_يكسبلين_ساعة": "cronsim.explain.Hour",
    "كرونسيم_يكسبلين_ساعة_فورمات": "cronsim.explain.Hour.format",
    "كرونسيم_يكسبلين_شهر": "cronsim.explain.Month",
    "كرونسيم_يكسبلين_شهر_فورمات_سينجل": "cronsim.explain.Month.format_single",
    "كرونسيم_يكسبلين_شهر_لابيل": "cronsim.explain.Month.label",
    "كرونسيم_يكسبلين_فورمات_وقت": "cronsim.explain.format_time",
    "كرونسيم_يكسبلين_فيلد": "cronsim.explain.Field",
    "كرونسيم_يكسبلين_فيلد_بارس": "cronsim.explain.Field.parse",
    "كرونسيم_يكسبلين_فيلد_سينجليس": "cronsim.explain.Field.singles",
    "كرونسيم_يكسبلين_فيلد_فورمات": "cronsim.explain.Field.format",
    "كرونسيم_يكسبلين_فيلد_فورمات_الترتيب": "cronsim.explain.Field.format_nth",
    "كرونسيم_يكسبلين_فيلد_فورمات_تسلسل": "cronsim.explain.Field.format_seq",
    "كرونسيم_يكسبلين_فيلد_فورمات_سينجل": "cronsim.explain.Field.format_single",
    "كرونسيم_يكسبلين_فيلد_فورمات_يفيري": "cronsim.explain.Field.format_every",
    "كرونسيم_يكسبلين_فيلد_لابيل": "cronsim.explain.Field.label",
    "كرونسيم_يكسبلين_ويكدي": "cronsim.explain.Weekday",
    "كرونسيم_يكسبلين_ويكدي_فورمات_الترتيب": "cronsim.explain.Weekday.format_nth",
    "كرونسيم_يكسبلين_ويكدي_فورمات_تسلسل": "cronsim.explain.Weekday.format_seq",
    "كرونسيم_يكسبلين_ويكدي_فورمات_سينجل": "cronsim.explain.Weekday.format_single",
    "كرونسيم_يكسبلين_ويكدي_لابيل": "cronsim.explain.Weekday.label",
    "كرونسيم_يكسبلين_يكسبريسيون": "cronsim.explain.Expression",
    "كرونسيم_يكسبلين_يكسبريسيون_ترانسلات_تاريخ": "cronsim.explain.Expression.translate_date",
    "كرونسيم_يكسبلين_يكسبريسيون_ترانسلات_وقت": "cronsim.explain.Expression.translate_time",
    "كرونسيم_يكسبلين_يكسبريسيون_وبتيميزيد_تيميس": "cronsim.explain.Expression.optimized_times",
    "كرونسيم_يكسبلين_يكسبريسيون_وبتيميزيد_داتيس": "cronsim.explain.Expression.optimized_dates",
    "كرونسيم_يكسبلين_يكسبريسيون_يكسبلين": "cronsim.explain.Expression.explain",
    "كرونسيم_يكسبلين_يكسبلين": "cronsim.explain.explain",
    "كرونسيم_يكسبلين_يوم": "cronsim.explain.Day",
    "كرونسيم_يكسبلين_يوم_فورمات": "cronsim.explain.Day.format",
    "كرونسيم_يكسبلين_يوم_فورمات_الترتيب": "cronsim.explain.Day.format_nth",
    "كرونسيم_يكسبلين_يوم_فورمات_سينجل": "cronsim.explain.Day.format_single",
}

CRONSIM_CONSTS = {
    "كرونسيم_كرونسيم_فيلد_DAY": "cronsim.cronsim.Field.DAY",
    "كرونسيم_كرونسيم_فيلد_DOW": "cronsim.cronsim.Field.DOW",
    "كرونسيم_كرونسيم_فيلد_HOUR": "cronsim.cronsim.Field.HOUR",
    "كرونسيم_كرونسيم_فيلد_MONTH": "cronsim.cronsim.Field.MONTH",
    "كرونسيم_كرونسيم_فيلد_ثانية": "cronsim.cronsim.Field.SECOND",
    "كرونسيم_كرونسيم_فيلد_دقيقة": "cronsim.cronsim.Field.MINUTE",
    "كرونسيم_كرونسيم_كرون_سيم_LAST": "cronsim.cronsim.CronSim.LAST",
    "كرونسيم_كرونسيم_كرون_سيم_LAST_ويكدي": "cronsim.cronsim.CronSim.LAST_WEEKDAY",
}

IMPORT_MODULES = ['cronsim', 'cronsim.cronsim', 'cronsim.explain']
IMPORT_CHECK = r"(?<![\w.])(?:cronsim)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRONSIM_HELP = [
    "# cronsim - مكتبة cronsim للغة APL",
]

_CRONSIM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cronsim_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRONSIM_CONSTS:
        return CRONSIM_CONSTS[word]
    if word in CRONSIM_FUNCS:
        return CRONSIM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRONSIM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRONSIM_TOKEN.sub(_cronsim_replace, text)
