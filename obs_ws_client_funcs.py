"""مولّد تلقائياً — مكتبة obs_ws_client لـ APL.

مكتبة obswsc للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية obswsc، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OBS_WS_CLIENT_FUNCS = {
    "وبسوسك_بيانات_ريسبونس_1": "obswsc.data.Response1",
    "وبسوسك_بيانات_ريسبونس_2": "obswsc.data.Response2",
    "وبسوسك_بيانات_ريكويست": "obswsc.data.Request",
    "وبسوسك_بيانات_يفينت": "obswsc.data.Event",
    "وبسوسك_ريجيستري_ريجيستري": "obswsc.registry.Registry",
    "وبسوسك_ريجيستري_ريجيستري_امسح": "obswsc.registry.Registry.clear",
    "وبسوسك_ريجيستري_ريجيستري_ريج": "obswsc.registry.Registry.reg",
    "وبسوسك_ريجيستري_ريجيستري_كويري": "obswsc.registry.Registry.query",
    "وبسوسك_ريجيستري_ريجيستري_هاش": "obswsc.registry.RegistryHash",
    "وبسوسك_ريجيستري_ريجيستري_هاش_هاش": "obswsc.registry.RegistryHash.hash",
    "وبسوسك_ريجيستري_ريجيستري_ونريج": "obswsc.registry.Registry.unreg",
    "وبسوسك_كلينت_ريسيت_يفينت": "obswsc.client.reset_event",
    "وبسوسك_كلينت_ريكويست_ريجيستري_هاش": "obswsc.client.RequestRegistryHash",
    "وبسوسك_كلينت_ريكويست_ريجيستري_هاش_هاش": "obswsc.client.RequestRegistryHash.hash",
    "وبسوسك_كلينت_ريكويست_ريكورد": "obswsc.client.RequestRecord",
    "وبسوسك_كلينت_ريكويست_ريكورد_انتظار": "obswsc.client.RequestRecord.wait",
    "وبسوسك_كلينت_ريكويست_ريكورد_جلب_بيانات": "obswsc.client.RequestRecord.get_data",
    "وبسوسك_كلينت_ريكويست_ريكورد_دون": "obswsc.client.RequestRecord.done",
    "وبسوسك_كلينت_ريكويست_ريكورد_ضبط_بيانات": "obswsc.client.RequestRecord.set_data",
    "وبسوسك_كلينت_ضبط_يفينت": "obswsc.client.set_event",
    "وبسوسك_كلينت_وبس_وس_اوث": "obswsc.client.obs_ws_auth",
    "وبسوسك_كلينت_وبس_وس_ريكف": "obswsc.client.obs_ws_recv",
    "وبسوسك_كلينت_وبس_وس_ريكويست_1": "obswsc.client.obs_ws_request_1",
    "وبسوسك_كلينت_وبس_وس_ريكويست_2": "obswsc.client.obs_ws_request_2",
    "وبسوسك_كلينت_وبس_وس_سوبس": "obswsc.client.obs_ws_subs",
    "وبسوسك_كلينت_وبس_وس_سيند": "obswsc.client.obs_ws_send",
    "وبسوسك_كلينت_وبس_وس_كلينت": "obswsc.client.ObsWsClient",
    "وبسوسك_كلينت_وبس_وس_كلينت_باتش_ريكويست": "obswsc.client.ObsWsClient.batch_request",
    "وبسوسك_كلينت_وبس_وس_كلينت_ديسكونيكت": "obswsc.client.ObsWsClient.disconnect",
    "وبسوسك_كلينت_وبس_وس_كلينت_ريج_ريكويست_كب": "obswsc.client.ObsWsClient.reg_request_cb",
    "وبسوسك_كلينت_وبس_وس_كلينت_ريج_يفينت_كب": "obswsc.client.ObsWsClient.reg_event_cb",
    "وبسوسك_كلينت_وبس_وس_كلينت_ريكويست": "obswsc.client.ObsWsClient.request",
    "وبسوسك_كلينت_وبس_وس_كلينت_سوبسكريب": "obswsc.client.ObsWsClient.subscribe",
    "وبسوسك_كلينت_وبس_وس_كلينت_عند_ميساج": "obswsc.client.ObsWsClient.on_message",
    "وبسوسك_كلينت_وبس_وس_كلينت_كونيكت": "obswsc.client.ObsWsClient.connect",
    "وبسوسك_كلينت_وبس_وس_كلينت_ونريج_ريكويست_كب": "obswsc.client.ObsWsClient.unreg_request_cb",
    "وبسوسك_كلينت_وبس_وس_كلينت_ونريج_يفينت_كب": "obswsc.client.ObsWsClient.unreg_event_cb",
    "وبسوسك_كلينت_وس_ريكف_لوب": "obswsc.client.ws_recv_loop",
    "وبسوسك_كلينت_ونتيل_يفينت": "obswsc.client.until_event",
    "وبسوسك_كلينت_يفينت_ريجيستري_هاش": "obswsc.client.EventRegistryHash",
    "وبسوسك_كلينت_يفينت_ريجيستري_هاش_هاش": "obswsc.client.EventRegistryHash.hash",
    "وبسوسك_ينومس_ريكويست_باتش_يكسيكوتيون_نوع": "obswsc.enums.RequestBatchExecutionType",
    "وبسوسك_ينومس_ريكويست_ستاتوس": "obswsc.enums.RequestStatus",
    "وبسوسك_ينومس_وبس_اوتبوت_حالة": "obswsc.enums.ObsOutputState",
    "وبسوسك_ينومس_وبس_ميديا_ينبوت_اكتيون": "obswsc.enums.ObsMediaInputAction",
    "وبسوسك_ينومس_ويب_سوكيت_أغلق_كود": "obswsc.enums.WebSocketCloseCode",
    "وبسوسك_ينومس_ويب_سوكيت_وب_كود": "obswsc.enums.WebSocketOpCode",
    "وبسوسك_ينومس_يفينت_سوبسكريبتيون": "obswsc.enums.EventSubscription",
}

OBS_WS_CLIENT_CONSTS = {
    "وبسوسك_كلينت_RPC_فيرسيون": "obswsc.client.RPC_VERSION",
}

IMPORT_MODULES = ['obswsc', 'obswsc.client', 'obswsc.data', 'obswsc.enums', 'obswsc.registry']
IMPORT_CHECK = r"(?<![\w.])(?:obswsc)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OBS_WS_CLIENT_HELP = [
    "# obs_ws_client - مكتبة obswsc للغة APL",
]

_OBS_WS_CLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _obs_ws_client_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OBS_WS_CLIENT_CONSTS:
        return OBS_WS_CLIENT_CONSTS[word]
    if word in OBS_WS_CLIENT_FUNCS:
        return OBS_WS_CLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OBS_WS_CLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OBS_WS_CLIENT_TOKEN.sub(_obs_ws_client_replace, text)
