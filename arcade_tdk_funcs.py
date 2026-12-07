"""مولّد تلقائياً — مكتبة arcade_tdk لـ APL.

مكتبة arcade_tdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية arcade_tdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ARCADE_TDK_FUNCS = {
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_جراف_QL_خطأ_ادابتير": "arcade_tdk.providers.graphql.error_adapter.GraphQLErrorAdapter",
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_جراف_QL_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.providers.graphql.error_adapter.GraphQLErrorAdapter.from_exception",
    "اركاد_تدك_بروفيديرس_جوجل_خطأ_ادابتير_جوجل_خطأ_ادابتير": "arcade_tdk.providers.google.error_adapter.GoogleErrorAdapter",
    "اركاد_تدك_بروفيديرس_جوجل_خطأ_ادابتير_جوجل_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.providers.google.error_adapter.GoogleErrorAdapter.from_exception",
    "اركاد_تدك_بروفيديرس_سلاك_خطأ_ادابتير_سلاك_خطأ_ادابتير": "arcade_tdk.providers.slack.error_adapter.SlackErrorAdapter",
    "اركاد_تدك_بروفيديرس_سلاك_خطأ_ادابتير_سلاك_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.providers.slack.error_adapter.SlackErrorAdapter.from_exception",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_ميكروسوفت_جراف_خطأ_ادابتير": "arcade_tdk.providers.microsoft.error_adapter.MicrosoftGraphErrorAdapter",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_ميكروسوفت_جراف_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.providers.microsoft.error_adapter.MicrosoftGraphErrorAdapter.from_exception",
    "اركاد_تدك_بروفيديرس_هتب_خطأ_ادابتير_HTTP_خطأ_ادابتير": "arcade_tdk.providers.http.error_adapter.HTTPErrorAdapter",
    "اركاد_تدك_بروفيديرس_هتب_خطأ_ادابتير_HTTP_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.providers.http.error_adapter.HTTPErrorAdapter.from_exception",
    "اركاد_تدك_بروفيديرس_هتب_خطأ_ادابتير_أساس_HTTP_خطأ_مابير": "arcade_tdk.providers.http.error_adapter.BaseHTTPErrorMapper",
    "اركاد_تدك_خطأ_ادابتيرس_أساس_خطأ_ادابتير": "arcade_tdk.error_adapters.base.ErrorAdapter",
    "اركاد_تدك_خطأ_ادابتيرس_أساس_خطأ_ادابتير_فروم_استثناء": "arcade_tdk.error_adapters.base.ErrorAdapter.from_exception",
    "اركاد_تدك_خطأ_ادابتيرس_وتيلس_جلب_ادابتير_فور_اوث_بروفيدير": "arcade_tdk.error_adapters.utils.get_adapter_for_auth_provider",
    "اركاد_تدك_وتيلس_سناك_إلى_باسكال_كاس": "arcade_tdk.utils.snake_to_pascal_case",
    "اركاد_تدك_يرورس_SDK_خطأ": "arcade_tdk.errors.SDKError",
    "اركاد_تدك_يرورس_ويغت_خطأ": "arcade_tdk.errors.WeightError",
}

ARCADE_TDK_CONSTS = {
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_RATE_ليميتيد_ميساج": "arcade_tdk.providers.graphql.error_adapter.RATE_LIMITED_MESSAGE",
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_ريفوسيد_ميساج": "arcade_tdk.providers.graphql.error_adapter.REFUSED_MESSAGE",
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_سيرفير_ERROR_ميساج": "arcade_tdk.providers.graphql.error_adapter.SERVER_ERROR_MESSAGE",
    "اركاد_تدك_بروفيديرس_جرافقل_خطأ_ادابتير_وناوثوريزيد_ميساج": "arcade_tdk.providers.graphql.error_adapter.UNAUTHORIZED_MESSAGE",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_RATE_ليميتيد_ميساج": "arcade_tdk.providers.microsoft.error_adapter.RATE_LIMITED_MESSAGE",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_ريفوسيد_ميساج": "arcade_tdk.providers.microsoft.error_adapter.REFUSED_MESSAGE",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_سيرفير_ERROR_ميساج": "arcade_tdk.providers.microsoft.error_adapter.SERVER_ERROR_MESSAGE",
    "اركاد_تدك_بروفيديرس_ميكروسوفت_خطأ_ادابتير_وناوثوريزيد_ميساج": "arcade_tdk.providers.microsoft.error_adapter.UNAUTHORIZED_MESSAGE",
}

IMPORT_MODULES = ['arcade_tdk', 'arcade_tdk.error_adapters.base', 'arcade_tdk.error_adapters.utils', 'arcade_tdk.errors', 'arcade_tdk.providers.google.error_adapter', 'arcade_tdk.providers.graphql.error_adapter', 'arcade_tdk.providers.http.error_adapter', 'arcade_tdk.providers.microsoft.error_adapter', 'arcade_tdk.providers.slack.error_adapter', 'arcade_tdk.tool', 'arcade_tdk.utils']
IMPORT_CHECK = r"(?<![\w.])(?:arcade_tdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ARCADE_TDK_HELP = [
    "# arcade_tdk - مكتبة arcade_tdk للغة APL",
]

_ARCADE_TDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _arcade_tdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ARCADE_TDK_CONSTS:
        return ARCADE_TDK_CONSTS[word]
    if word in ARCADE_TDK_FUNCS:
        return ARCADE_TDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ARCADE_TDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ARCADE_TDK_TOKEN.sub(_arcade_tdk_replace, text)
