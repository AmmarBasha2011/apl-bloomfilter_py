"""مولّد تلقائياً — مكتبة bloomfilter_py لـ APL.

مكتبة bloomfilter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bloomfilter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BLOOMFILTER_PY_FUNCS = {
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي": "bloomfilter.bloomfilter.BloomFilter",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_ابروكسيمات_يليمينت_عدد": "bloomfilter.bloomfilter.BloomFilter.approximate_element_count",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_اقرأ_فروم": "bloomfilter.bloomfilter.BloomFilter.read_from",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_اكتب_إلى": "bloomfilter.bloomfilter.BloomFilter.write_to",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_انسخ": "bloomfilter.bloomfilter.BloomFilter.copy",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_بوت": "bloomfilter.bloomfilter.BloomFilter.put",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_بوت_كل": "bloomfilter.bloomfilter.BloomFilter.put_all",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_دومبس": "bloomfilter.bloomfilter.BloomFilter.dumps",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_دومبس_إلى_أساس_64": "bloomfilter.bloomfilter.BloomFilter.dumps_to_base64",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_دومبس_إلى_هيكس": "bloomfilter.bloomfilter.BloomFilter.dumps_to_hex",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_سيتوب": "bloomfilter.bloomfilter.BloomFilter.setup",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_سيرياليزيد_حجم": "bloomfilter.bloomfilter.BloomFilter.serialized_size",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_لودس": "bloomfilter.bloomfilter.BloomFilter.loads",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_لودس_فروم_أساس_64": "bloomfilter.bloomfilter.BloomFilter.loads_from_base64",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_لودس_فروم_هيكس": "bloomfilter.bloomfilter.BloomFilter.loads_from_hex",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_ميغت_يحتوي": "bloomfilter.bloomfilter.BloomFilter.might_contain",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_نوم_من_بيتس": "bloomfilter.bloomfilter.BloomFilter.num_of_bits",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_نوم_من_هاش_فونكتيونس": "bloomfilter.bloomfilter.BloomFilter.num_of_hash_functions",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_نوم_من_هاش_فونكتيونس_فور_خطأ_معدل": "bloomfilter.bloomfilter.BloomFilter.num_of_hash_functions_for_error_rate",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_هل_كومباتيبل": "bloomfilter.bloomfilter.BloomFilter.is_compatible",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_يكسبيكتيد_فب": "bloomfilter.bloomfilter.BloomFilter.expected_fpp",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي": "bloomfilter.bloomfilter_strategy.Strategy",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_بوت": "bloomfilter.bloomfilter_strategy.Strategy.put",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_ترتيبي": "bloomfilter.bloomfilter_strategy.Strategy.ordinal",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_ميغت_يحتوي": "bloomfilter.bloomfilter_strategy.Strategy.might_contain",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_هاش_مفتاح": "bloomfilter.bloomfilter_strategy.Strategy.hash_key",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_32": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_32",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_32_بوت": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_32.put",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_32_ترتيبي": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_32.ordinal",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_32_ميغت_يحتوي": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_32.might_contain",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_64": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_64",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_64_بوت": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_64.put",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_64_ترتيبي": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_64.ordinal",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_مورمور128_MITZ_64_ميغت_يحتوي": "bloomfilter.bloomfilter_strategy.MURMUR128_MITZ_64.might_contain",
    "بلومفيلتير_فونيل_بيت_اري_فونيل": "bloomfilter.funnel.ByteArrayFunnel",
    "بلومفيلتير_فونيل_بيت_اري_فونيل_ينكود": "bloomfilter.funnel.ByteArrayFunnel.encode",
    "بلومفيلتير_فونيل_فونيل": "bloomfilter.funnel.Funnel",
    "بلومفيلتير_فونيل_فونيل_ينكود": "bloomfilter.funnel.Funnel.encode",
    "بلومفيلتير_فونيل_لونج_فونيل": "bloomfilter.funnel.LongFunnel",
    "بلومفيلتير_فونيل_لونج_فونيل_ينكود": "bloomfilter.funnel.LongFunnel.encode",
    "بلومفيلتير_فونيل_ليجاسي_فونيل": "bloomfilter.funnel.LegacyFunnel",
    "بلومفيلتير_فونيل_ليجاسي_فونيل_ينكود": "bloomfilter.funnel.LegacyFunnel.encode",
    "بلومفيلتير_فونيل_نص_فونيل": "bloomfilter.funnel.StringFunnel",
    "بلومفيلتير_فونيل_نص_فونيل_ينكود": "bloomfilter.funnel.StringFunnel.encode",
    "بلومفيلتير_فونيل_ينتيجير_فونيل": "bloomfilter.funnel.IntegerFunnel",
    "بلومفيلتير_فونيل_ينتيجير_فونيل_ينكود": "bloomfilter.funnel.IntegerFunnel.encode",
}

BLOOMFILTER_PY_CONSTS = {
    "بلومفيلتير_بلومفيلتير_CHUNK_BYTES": "bloomfilter.bloomfilter.CHUNK_BYTES",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_MAX_NUM_BITS": "bloomfilter.bloomfilter.BloomFilter.MAX_NUM_BITS",
    "بلومفيلتير_بلومفيلتير_بلوم_صفّي_MAX_NUM_HASH_فونكتيونس": "bloomfilter.bloomfilter.BloomFilter.MAX_NUM_HASH_FUNCTIONS",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_INT_MAX": "bloomfilter.bloomfilter_strategy.Strategy.INT_MAX",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_INT_MIN": "bloomfilter.bloomfilter_strategy.Strategy.INT_MIN",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_LONG_MAX": "bloomfilter.bloomfilter_strategy.Strategy.LONG_MAX",
    "بلومفيلتير_بلومفيلتير_ستراتيجي_ستراتيجي_LONG_MIN": "bloomfilter.bloomfilter_strategy.Strategy.LONG_MIN",
}

IMPORT_MODULES = ['bloomfilter', 'bloomfilter.bloomfilter', 'bloomfilter.bloomfilter_strategy', 'bloomfilter.funnel']
IMPORT_CHECK = r"(?<![\w.])(?:bloomfilter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BLOOMFILTER_PY_HELP = [
    "# bloomfilter_py - مكتبة bloomfilter للغة APL",
]

_BLOOMFILTER_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bloomfilter_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BLOOMFILTER_PY_CONSTS:
        return BLOOMFILTER_PY_CONSTS[word]
    if word in BLOOMFILTER_PY_FUNCS:
        return BLOOMFILTER_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BLOOMFILTER_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BLOOMFILTER_PY_TOKEN.sub(_bloomfilter_py_replace, text)
