Last updated: 2026-12-11

# مكتبة obs_ws_client للغة APL

مكتبة obswsc للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `obswsc`.

## التثبيت

```
عمار مكتبة تحميل obs_ws_client
```

أو من داخل مشروعك:

```apl
استورد obswsc
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `obswsc`، فلازم تكون متسطبة:

```
pip install obs-ws-client
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 48، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبسوسك_بيانات_ريسبونس_1` | `obswsc.data.Response1` | دالة |
| `وبسوسك_بيانات_ريسبونس_2` | `obswsc.data.Response2` | دالة |
| `وبسوسك_بيانات_ريكويست` | `obswsc.data.Request` | دالة |
| `وبسوسك_بيانات_يفينت` | `obswsc.data.Event` | دالة |
| `وبسوسك_ريجيستري_ريجيستري` | `obswsc.registry.Registry` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_امسح` | `obswsc.registry.Registry.clear` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_ريج` | `obswsc.registry.Registry.reg` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_كويري` | `obswsc.registry.Registry.query` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_هاش` | `obswsc.registry.RegistryHash` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_هاش_هاش` | `obswsc.registry.RegistryHash.hash` | دالة |
| `وبسوسك_ريجيستري_ريجيستري_ونريج` | `obswsc.registry.Registry.unreg` | دالة |
| `وبسوسك_كلينت_ريسيت_يفينت` | `obswsc.client.reset_event` | دالة |
| `وبسوسك_كلينت_ريكويست_ريجيستري_هاش` | `obswsc.client.RequestRegistryHash` | دالة |
| `وبسوسك_كلينت_ريكويست_ريجيستري_هاش_هاش` | `obswsc.client.RequestRegistryHash.hash` | دالة |
| `وبسوسك_كلينت_ريكويست_ريكورد` | `obswsc.client.RequestRecord` | دالة |
| `وبسوسك_كلينت_ريكويست_ريكورد_انتظار` | `obswsc.client.RequestRecord.wait` | دالة |
| `وبسوسك_كلينت_ريكويست_ريكورد_جلب_بيانات` | `obswsc.client.RequestRecord.get_data` | دالة |
| `وبسوسك_كلينت_ريكويست_ريكورد_دون` | `obswsc.client.RequestRecord.done` | دالة |
| `وبسوسك_كلينت_ريكويست_ريكورد_ضبط_بيانات` | `obswsc.client.RequestRecord.set_data` | دالة |
| `وبسوسك_كلينت_ضبط_يفينت` | `obswsc.client.set_event` | دالة |
| `وبسوسك_كلينت_وبس_وس_اوث` | `obswsc.client.obs_ws_auth` | دالة |
| `وبسوسك_كلينت_وبس_وس_ريكف` | `obswsc.client.obs_ws_recv` | دالة |
| `وبسوسك_كلينت_وبس_وس_ريكويست_1` | `obswsc.client.obs_ws_request_1` | دالة |
| `وبسوسك_كلينت_وبس_وس_ريكويست_2` | `obswsc.client.obs_ws_request_2` | دالة |
| `وبسوسك_كلينت_وبس_وس_سوبس` | `obswsc.client.obs_ws_subs` | دالة |
| `وبسوسك_كلينت_وبس_وس_سيند` | `obswsc.client.obs_ws_send` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت` | `obswsc.client.ObsWsClient` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_باتش_ريكويست` | `obswsc.client.ObsWsClient.batch_request` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ديسكونيكت` | `obswsc.client.ObsWsClient.disconnect` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ريج_ريكويست_كب` | `obswsc.client.ObsWsClient.reg_request_cb` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ريج_يفينت_كب` | `obswsc.client.ObsWsClient.reg_event_cb` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ريكويست` | `obswsc.client.ObsWsClient.request` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_سوبسكريب` | `obswsc.client.ObsWsClient.subscribe` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_عند_ميساج` | `obswsc.client.ObsWsClient.on_message` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_كونيكت` | `obswsc.client.ObsWsClient.connect` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ونريج_ريكويست_كب` | `obswsc.client.ObsWsClient.unreg_request_cb` | دالة |
| `وبسوسك_كلينت_وبس_وس_كلينت_ونريج_يفينت_كب` | `obswsc.client.ObsWsClient.unreg_event_cb` | دالة |
| `وبسوسك_كلينت_وس_ريكف_لوب` | `obswsc.client.ws_recv_loop` | دالة |
| `وبسوسك_كلينت_ونتيل_يفينت` | `obswsc.client.until_event` | دالة |
| `وبسوسك_كلينت_يفينت_ريجيستري_هاش` | `obswsc.client.EventRegistryHash` | دالة |
| `وبسوسك_كلينت_يفينت_ريجيستري_هاش_هاش` | `obswsc.client.EventRegistryHash.hash` | دالة |
| `وبسوسك_ينومس_ريكويست_باتش_يكسيكوتيون_نوع` | `obswsc.enums.RequestBatchExecutionType` | دالة |
| `وبسوسك_ينومس_ريكويست_ستاتوس` | `obswsc.enums.RequestStatus` | دالة |
| `وبسوسك_ينومس_وبس_اوتبوت_حالة` | `obswsc.enums.ObsOutputState` | دالة |
| `وبسوسك_ينومس_وبس_ميديا_ينبوت_اكتيون` | `obswsc.enums.ObsMediaInputAction` | دالة |
| `وبسوسك_ينومس_ويب_سوكيت_أغلق_كود` | `obswsc.enums.WebSocketCloseCode` | دالة |
| `وبسوسك_ينومس_ويب_سوكيت_وب_كود` | `obswsc.enums.WebSocketOpCode` | دالة |
| `وبسوسك_ينومس_يفينت_سوبسكريبتيون` | `obswsc.enums.EventSubscription` | دالة |
| `وبسوسك_كلينت_RPC_فيرسيون` | `obswsc.client.RPC_VERSION` | ثابت |
