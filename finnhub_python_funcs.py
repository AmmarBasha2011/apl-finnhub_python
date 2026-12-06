"""مولّد تلقائياً — مكتبة finnhub_python لـ APL.

مكتبة finnhub للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية finnhub، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FINNHUB_PYTHON_FUNCS = {
    "فينهوب_كلينت_كلينت": "finnhub.client.Client",
    "فينهوب_كلينت_كلينت_آخر_بيد_اسك": "finnhub.client.Client.last_bid_ask",
    "فينهوب_كلينت_كلينت_أغلق": "finnhub.client.Client.close",
    "فينهوب_كلينت_كلينت_اجريجات_ينديكاتور": "finnhub.client.Client.aggregate_indicator",
    "فينهوب_كلينت_كلينت_باتيرن_ريكوجنيتيون": "finnhub.client.Client.pattern_recognition",
    "فينهوب_كلينت_كلينت_بانك_برانتش": "finnhub.client.Client.bank_branch",
    "فينهوب_كلينت_كلينت_بريس_ريليسيس": "finnhub.client.Client.press_releases",
    "فينهوب_كلينت_كلينت_بريك_تارجيت": "finnhub.client.Client.price_target",
    "فينهوب_كلينت_كلينت_بريك_ميتريكس": "finnhub.client.Client.price_metrics",
    "فينهوب_كلينت_كلينت_بوند_بروفيل": "finnhub.client.Client.bond_profile",
    "فينهوب_كلينت_كلينت_بوند_بريك": "finnhub.client.Client.bond_price",
    "فينهوب_كلينت_كلينت_بوند_تيك": "finnhub.client.Client.bond_tick",
    "فينهوب_كلينت_كلينت_بوند_يلد_كورف": "finnhub.client.Client.bond_yield_curve",
    "فينهوب_كلينت_كلينت_ترانسكريبتس": "finnhub.client.Client.transcripts",
    "فينهوب_كلينت_كلينت_ترانسكريبتس_قائمة": "finnhub.client.Client.transcripts_list",
    "فينهوب_كلينت_كلينت_تيتشنيكال_ينديكاتور": "finnhub.client.Client.technical_indicator",
    "فينهوب_كلينت_كلينت_جينيرال_نيوس": "finnhub.client.Client.general_news",
    "فينهوب_كلينت_كلينت_خيار_سلسلة": "finnhub.client.Client.option_chain",
    "فينهوب_كلينت_كلينت_ريكومينداتيون_تريندس": "finnhub.client.Client.recommendation_trends",
    "فينهوب_كلينت_كلينت_ستوك_باسيك_ديفيديندس": "finnhub.client.Client.stock_basic_dividends",
    "فينهوب_كلينت_كلينت_ستوك_بريسينتاتيون": "finnhub.client.Client.stock_presentation",
    "فينهوب_كلينت_كلينت_ستوك_تيك": "finnhub.client.Client.stock_tick",
    "فينهوب_كلينت_كلينت_ستوك_ديفيديندس": "finnhub.client.Client.stock_dividends",
    "فينهوب_كلينت_كلينت_ستوك_ريفينوي_بريكدون": "finnhub.client.Client.stock_revenue_breakdown",
    "فينهوب_كلينت_كلينت_ستوك_ريفينوي_بريكدون_2": "finnhub.client.Client.stock_revenue_breakdown2",
    "فينهوب_كلينت_كلينت_ستوك_سبليتس": "finnhub.client.Client.stock_splits",
    "فينهوب_كلينت_كلينت_ستوك_سوبلي_سلسلة": "finnhub.client.Client.stock_supply_chain",
    "فينهوب_كلينت_كلينت_ستوك_سوسيال_سينتيمينت": "finnhub.client.Client.stock_social_sentiment",
    "فينهوب_كلينت_كلينت_ستوك_سيمبول": "finnhub.client.Client.stock_symbol",
    "فينهوب_كلينت_كلينت_ستوك_سيمبولس": "finnhub.client.Client.stock_symbols",
    "فينهوب_كلينت_كلينت_ستوك_فيسا_ابليكاتيون": "finnhub.client.Client.stock_visa_application",
    "فينهوب_كلينت_كلينت_ستوك_كاندليس": "finnhub.client.Client.stock_candles",
    "فينهوب_كلينت_كلينت_ستوك_لوبينج": "finnhub.client.Client.stock_lobbying",
    "فينهوب_كلينت_كلينت_ستوك_نبو": "finnhub.client.Client.stock_nbbo",
    "فينهوب_كلينت_كلينت_ستوك_وسا_سبيندينج": "finnhub.client.Client.stock_usa_spending",
    "فينهوب_كلينت_كلينت_ستوك_وسبتو_باتينت": "finnhub.client.Client.stock_uspto_patent",
    "فينهوب_كلينت_كلينت_ستوك_ينسيدير_ترانساكتيونس": "finnhub.client.Client.stock_insider_transactions",
    "فينهوب_كلينت_كلينت_ستوك_ينسيدير_سينتيمينت": "finnhub.client.Client.stock_insider_sentiment",
    "فينهوب_كلينت_كلينت_ستوك_ينفيستمينت_ثيم": "finnhub.client.Client.stock_investment_theme",
    "فينهوب_كلينت_كلينت_سوبورت_ريسيستانك": "finnhub.client.Client.support_resistance",
    "فينهوب_كلينت_كلينت_سيك_سيميلاريتي_فهرس": "finnhub.client.Client.sec_similarity_index",
    "فينهوب_كلينت_كلينت_سيك_سينتيمينت_اناليسيس": "finnhub.client.Client.sec_sentiment_analysis",
    "فينهوب_كلينت_كلينت_سيكتور_متري": "finnhub.client.Client.sector_metric",
    "فينهوب_كلينت_كلينت_سيم_فهرس": "finnhub.client.Client.sim_index",
    "فينهوب_كلينت_كلينت_سيمبول_تشانج": "finnhub.client.Client.symbol_change",
    "فينهوب_كلينت_كلينت_سيمبول_لوكوب": "finnhub.client.Client.symbol_lookup",
    "فينهوب_كلينت_كلينت_فدا_كاليندار": "finnhub.client.Client.fda_calendar",
    "فينهوب_كلينت_كلينت_فوريكس_راتيس": "finnhub.client.Client.forex_rates",
    "فينهوب_كلينت_كلينت_فوريكس_سيمبولس": "finnhub.client.Client.forex_symbols",
    "فينهوب_كلينت_كلينت_فوريكس_كاندليس": "finnhub.client.Client.forex_candles",
    "فينهوب_كلينت_كلينت_فوريكس_يكستشانجيس": "finnhub.client.Client.forex_exchanges",
    "فينهوب_كلينت_كلينت_فوند_ونيرشيب": "finnhub.client.Client.fund_ownership",
    "فينهوب_كلينت_كلينت_فيلينجس": "finnhub.client.Client.filings",
    "فينهوب_كلينت_كلينت_فينانسيالس": "finnhub.client.Client.financials",
    "فينهوب_كلينت_كلينت_فينانسيالس_ريبورتيد": "finnhub.client.Client.financials_reported",
    "فينهوب_كلينت_كلينت_كاليندار_يكونوميك": "finnhub.client.Client.calendar_economic",
    "فينهوب_كلينت_كلينت_كاونتري": "finnhub.client.Client.country",
    "فينهوب_كلينت_كلينت_كريبتو_بروفيل": "finnhub.client.Client.crypto_profile",
    "فينهوب_كلينت_كلينت_كريبتو_سيمبولس": "finnhub.client.Client.crypto_symbols",
    "فينهوب_كلينت_كلينت_كريبتو_كاندليس": "finnhub.client.Client.crypto_candles",
    "فينهوب_كلينت_كلينت_كريبتو_يكستشانجيس": "finnhub.client.Client.crypto_exchanges",
    "فينهوب_كلينت_كلينت_كوت": "finnhub.client.Client.quote",
    "فينهوب_كلينت_كلينت_كوفيد_19": "finnhub.client.Client.covid19",
    "فينهوب_كلينت_كلينت_كومباني_باسيك_فينانسيالس": "finnhub.client.Client.company_basic_financials",
    "فينهوب_كلينت_كلينت_كومباني_بروفيل": "finnhub.client.Client.company_profile",
    "فينهوب_كلينت_كلينت_كومباني_بروفيل_2": "finnhub.client.Client.company_profile2",
    "فينهوب_كلينت_كلينت_كومباني_بريتاكس_ينكوم_يستيماتيس": "finnhub.client.Client.company_pretax_income_estimates",
    "فينهوب_كلينت_كلينت_كومباني_بيرس": "finnhub.client.Client.company_peers",
    "فينهوب_كلينت_كلينت_كومباني_جروس_ينكوم_يستيماتيس": "finnhub.client.Client.company_gross_income_estimates",
    "فينهوب_كلينت_كلينت_كومباني_دبس_يستيماتيس": "finnhub.client.Client.company_dps_estimates",
    "فينهوب_كلينت_كلينت_كومباني_ريفينوي_يستيماتيس": "finnhub.client.Client.company_revenue_estimates",
    "فينهوب_كلينت_كلينت_كومباني_فكف_يستيماتيس": "finnhub.client.Client.company_fcf_estimates",
    "فينهوب_كلينت_كلينت_كومباني_كابيكس_يستيماتيس": "finnhub.client.Client.company_capex_estimates",
    "فينهوب_كلينت_كلينت_كومباني_نيت_ينكوم_يستيماتيس": "finnhub.client.Client.company_net_income_estimates",
    "فينهوب_كلينت_كلينت_كومباني_نيوس": "finnhub.client.Client.company_news",
    "فينهوب_كلينت_كلينت_كومباني_هيستوريكال_يسج_سكور": "finnhub.client.Client.company_historical_esg_score",
    "فينهوب_كلينت_كلينت_كومباني_وكف_يستيماتيس": "finnhub.client.Client.company_ocf_estimates",
    "فينهوب_كلينت_كلينت_كومباني_يبس_يستيماتيس": "finnhub.client.Client.company_eps_estimates",
    "فينهوب_كلينت_كلينت_كومباني_يبيت_يستيماتيس": "finnhub.client.Client.company_ebit_estimates",
    "فينهوب_كلينت_كلينت_كومباني_يبيتدا_يستيماتيس": "finnhub.client.Client.company_ebitda_estimates",
    "فينهوب_كلينت_كلينت_كومباني_يرنينجس": "finnhub.client.Client.company_earnings",
    "فينهوب_كلينت_كلينت_كومباني_يرنينجس_كواليتي_سكور": "finnhub.client.Client.company_earnings_quality_score",
    "فينهوب_كلينت_كلينت_كومباني_يسج_سكور": "finnhub.client.Client.company_esg_score",
    "فينهوب_كلينت_كلينت_كومباني_يكسيكوتيف": "finnhub.client.Client.company_executive",
    "فينهوب_كلينت_كلينت_كونجريسيونال_ترادينج": "finnhub.client.Client.congressional_trading",
    "فينهوب_كلينت_كلينت_ماركيت_ستاتوس": "finnhub.client.Client.market_status",
    "فينهوب_كلينت_كلينت_ماركيت_هوليدي": "finnhub.client.Client.market_holiday",
    "فينهوب_كلينت_كلينت_موتوال_فوند_بروفيل": "finnhub.client.Client.mutual_fund_profile",
    "فينهوب_كلينت_كلينت_موتوال_فوند_سيكتور_يكسب": "finnhub.client.Client.mutual_fund_sector_exp",
    "فينهوب_كلينت_كلينت_موتوال_فوند_كاونتري_يكسب": "finnhub.client.Client.mutual_fund_country_exp",
    "فينهوب_كلينت_كلينت_موتوال_فوند_هولدينجس": "finnhub.client.Client.mutual_fund_holdings",
    "فينهوب_كلينت_كلينت_موتوال_فوند_يت": "finnhub.client.Client.mutual_fund_eet",
    "فينهوب_كلينت_كلينت_موتوال_فوند_يت_بي": "finnhub.client.Client.mutual_fund_eet_pai",
    "فينهوب_كلينت_كلينت_نيوس_سينتيمينت": "finnhub.client.Client.news_sentiment",
    "فينهوب_كلينت_كلينت_نيوسروم": "finnhub.client.Client.newsroom",
    "فينهوب_كلينت_كلينت_هيستوريكال_بريك_تارجيت": "finnhub.client.Client.historical_price_target",
    "فينهوب_كلينت_كلينت_هيستوريكال_ماركيت_كاب": "finnhub.client.Client.historical_market_cap",
    "فينهوب_كلينت_كلينت_هيستوريكال_يمبلوي_عدد": "finnhub.client.Client.historical_employee_count",
    "فينهوب_كلينت_كلينت_وبجراد_دونجراد": "finnhub.client.Client.upgrade_downgrade",
    "فينهوب_كلينت_كلينت_ونيرشيب": "finnhub.client.Client.ownership",
    "فينهوب_كلينت_كلينت_يبو_كاليندار": "finnhub.client.Client.ipo_calendar",
    "فينهوب_كلينت_كلينت_يتفس_الوكاتيون": "finnhub.client.Client.etfs_allocation",
    "فينهوب_كلينت_كلينت_يتفس_بروفيل": "finnhub.client.Client.etfs_profile",
    "فينهوب_كلينت_كلينت_يتفس_سيكتور_يكسب": "finnhub.client.Client.etfs_sector_exp",
    "فينهوب_كلينت_كلينت_يتفس_كاونتري_يكسب": "finnhub.client.Client.etfs_country_exp",
    "فينهوب_كلينت_كلينت_يتفس_هولدينجس": "finnhub.client.Client.etfs_holdings",
    "فينهوب_كلينت_كلينت_يرلين_بريك_فهرس": "finnhub.client.Client.airline_price_index",
    "فينهوب_كلينت_كلينت_يرنينجس_استدعاء_ليف": "finnhub.client.Client.earnings_call_live",
    "فينهوب_كلينت_كلينت_يرنينجس_كاليندار": "finnhub.client.Client.earnings_calendar",
    "فينهوب_كلينت_كلينت_يسين_تشانج": "finnhub.client.Client.isin_change",
    "فينهوب_كلينت_كلينت_يكستشانج": "finnhub.client.Client.exchange",
    "فينهوب_كلينت_كلينت_يكونوميك_بيانات": "finnhub.client.Client.economic_data",
    "فينهوب_كلينت_كلينت_يكونوميك_كود": "finnhub.client.Client.economic_code",
    "فينهوب_كلينت_كلينت_ينتيرناتيونال_فيلينجس": "finnhub.client.Client.international_filings",
    "فينهوب_كلينت_كلينت_ينديسيس_كونست": "finnhub.client.Client.indices_const",
    "فينهوب_كلينت_كلينت_ينديسيس_هيست_كونست": "finnhub.client.Client.indices_hist_const",
    "فينهوب_كلينت_كلينت_ينستيتوتيونال_بروفيل": "finnhub.client.Client.institutional_profile",
    "فينهوب_كلينت_كلينت_ينستيتوتيونال_بورتفوليو": "finnhub.client.Client.institutional_portfolio",
    "فينهوب_كلينت_كلينت_ينستيتوتيونال_ونيرشيب": "finnhub.client.Client.institutional_ownership",
    "فينهوب_يكسيبتيونس_فينهوب_API_استثناء": "finnhub.exceptions.FinnhubAPIException",
    "فينهوب_يكسيبتيونس_فينهوب_ريكويست_استثناء": "finnhub.exceptions.FinnhubRequestException",
}

FINNHUB_PYTHON_CONSTS = {
    "فينهوب_كلينت_كلينت_API_URL": "finnhub.client.Client.API_URL",
    "فينهوب_كلينت_كلينت_افتراضي_مهلة": "finnhub.client.Client.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['finnhub', 'finnhub.client', 'finnhub.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:finnhub)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FINNHUB_PYTHON_HELP = [
    "# finnhub_python - مكتبة finnhub للغة APL",
]

_FINNHUB_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _finnhub_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FINNHUB_PYTHON_CONSTS:
        return FINNHUB_PYTHON_CONSTS[word]
    if word in FINNHUB_PYTHON_FUNCS:
        return FINNHUB_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FINNHUB_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FINNHUB_PYTHON_TOKEN.sub(_finnhub_python_replace, text)
