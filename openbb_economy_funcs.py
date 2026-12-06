"""مولّد تلقائياً — مكتبة openbb_economy لـ APL.

مكتبة openbb_economy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openbb_economy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENBB_ECONOMY_FUNCS = {
    "وبينب_يكونومي_شيبينج_شيبينج_راوتير_بورت_فولوم": "openbb_economy.shipping.shipping_router.port_volume",
    "وبينب_يكونومي_شيبينج_شيبينج_راوتير_بورت_معلومات": "openbb_economy.shipping.shipping_router.port_info",
    "وبينب_يكونومي_شيبينج_شيبينج_راوتير_تشوكيبوينت_فولوم": "openbb_economy.shipping.shipping_router.chokepoint_volume",
    "وبينب_يكونومي_شيبينج_شيبينج_راوتير_تشوكيبوينت_معلومات": "openbb_economy.shipping.shipping_router.chokepoint_info",
    "وبينب_يكونومي_يكونومي_راوتير_افيلابل_ينديكاتورس": "openbb_economy.economy_router.available_indicators",
    "وبينب_يكونومي_يكونومي_راوتير_بالانك_من_بيمينتس": "openbb_economy.economy_router.balance_of_payments",
    "وبينب_يكونومي_يكونومي_راوتير_بريماري_ديلير_بوسيتيونينج": "openbb_economy.economy_router.primary_dealer_positioning",
    "وبينب_يكونومي_يكونومي_راوتير_بريماري_ديلير_فيلس": "openbb_economy.economy_router.primary_dealer_fails",
    "وبينب_يكونومي_يكونومي_راوتير_بك": "openbb_economy.economy_router.pce",
    "وبينب_يكونومي_يكونومي_راوتير_ديريكتيون_من_تراد": "openbb_economy.economy_router.direction_of_trade",
    "وبينب_يكونومي_يكونومي_راوتير_ريتيل_بريسيس": "openbb_economy.economy_router.retail_prices",
    "وبينب_يكونومي_يكونومي_راوتير_سينترال_بانك_هولدينجس": "openbb_economy.economy_router.central_bank_holdings",
    "وبينب_يكونومي_يكونومي_راوتير_شار_بريك_فهرس": "openbb_economy.economy_router.share_price_index",
    "وبينب_يكونومي_يكونومي_راوتير_فريد_ريجيونال": "openbb_economy.economy_router.fred_regional",
    "وبينب_يكونومي_يكونومي_راوتير_فريد_ريليس_تابل": "openbb_economy.economy_router.fred_release_table",
    "وبينب_يكونومي_يكونومي_راوتير_فريد_سيرتش": "openbb_economy.economy_router.fred_search",
    "وبينب_يكونومي_يكونومي_راوتير_فريد_سيريس": "openbb_economy.economy_router.fred_series",
    "وبينب_يكونومي_يكونومي_راوتير_فومك_دوكومينتس": "openbb_economy.economy_router.fomc_documents",
    "وبينب_يكونومي_يكونومي_راوتير_كاليندار": "openbb_economy.economy_router.calendar",
    "وبينب_يكونومي_يكونومي_راوتير_كبي": "openbb_economy.economy_router.cpi",
    "وبينب_يكونومي_يكونومي_راوتير_كومبوسيت_ليدينج_ينديكاتور": "openbb_economy.economy_router.composite_leading_indicator",
    "وبينب_يكونومي_يكونومي_راوتير_موني_ميسوريس": "openbb_economy.economy_router.money_measures",
    "وبينب_يكونومي_يكونومي_راوتير_هاوس_بريك_فهرس": "openbb_economy.economy_router.house_price_index",
    "وبينب_يكونومي_يكونومي_راوتير_ونيمبلويمينت": "openbb_economy.economy_router.unemployment",
    "وبينب_يكونومي_يكونومي_راوتير_ينتيريست_راتيس": "openbb_economy.economy_router.interest_rates",
    "وبينب_يكونومي_يكونومي_راوتير_ينديكاتورس": "openbb_economy.economy_router.indicators",
    "وبينب_يكونومي_يكونومي_عروض_يكونومي_عروض": "openbb_economy.economy_views.EconomyViews",
    "وبينب_يكونومي_يكونومي_عروض_يكونومي_عروض_يكونومي_سورفي_بلس_سيريس": "openbb_economy.economy_views.EconomyViews.economy_survey_bls_series",
    "وبينب_يكونومي_يكونومي_عروض_يكونومي_عروض_يكونومي_شيبينج_بورت_معلومات": "openbb_economy.economy_views.EconomyViews.economy_shipping_port_info",
    "وبينب_يكونومي_يكونومي_عروض_يكونومي_عروض_يكونومي_شيبينج_تشوكيبوينت_معلومات": "openbb_economy.economy_views.EconomyViews.economy_shipping_chokepoint_info",
    "وبينب_يكونومي_يكونومي_عروض_يكونومي_عروض_يكونومي_فريد_سيريس": "openbb_economy.economy_views.EconomyViews.economy_fred_series",
}

OPENBB_ECONOMY_CONSTS = {
    "وبينب_يكونومي_يكونومي_عروض_TYPE_تشيكينج": "openbb_economy.economy_views.TYPE_CHECKING",
}

IMPORT_MODULES = ['openbb_economy', 'openbb_economy.economy_router', 'openbb_economy.economy_views', 'openbb_economy.shipping.shipping_router']
IMPORT_CHECK = r"(?<![\w.])(?:openbb_economy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENBB_ECONOMY_HELP = [
    "# openbb_economy - مكتبة openbb_economy للغة APL",
]

_OPENBB_ECONOMY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openbb_economy_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENBB_ECONOMY_CONSTS:
        return OPENBB_ECONOMY_CONSTS[word]
    if word in OPENBB_ECONOMY_FUNCS:
        return OPENBB_ECONOMY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENBB_ECONOMY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENBB_ECONOMY_TOKEN.sub(_openbb_economy_replace, text)
