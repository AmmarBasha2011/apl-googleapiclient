"""مولّد تلقائياً — مكتبة googleapiclient لـ APL.

واجهات جوجل.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية googleapiclient، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLEAPICLIENT_FUNCS = {
    "جوجل_ايه_بي_اي_تشانيل_تشانيل": "googleapiclient.channel.Channel",
    "جوجل_ايه_بي_اي_تشانيل_تشانيل_بودي": "googleapiclient.channel.Channel.body",
    "جوجل_ايه_بي_اي_تشانيل_تشانيل_حدّث": "googleapiclient.channel.Channel.update",
    "جوجل_ايه_بي_اي_تشانيل_جديد_ويبهوك_تشانيل": "googleapiclient.channel.new_webhook_channel",
    "جوجل_ايه_بي_اي_تشانيل_نوتيفيكاتيون": "googleapiclient.channel.Notification",
    "جوجل_ايه_بي_اي_تشانيل_نوتيفيكاتيون_فروم_هيديرس": "googleapiclient.channel.notification_from_headers",
    "جوجل_ايه_بي_اي_ديسكوفيري_API_كور_فيرسيون_خطأ": "googleapiclient.discovery.APICoreVersionError",
    "جوجل_ايه_بي_اي_ديسكوفيري_إنشاء_التالي_ميثود": "googleapiclient.discovery.createNextMethod",
    "جوجل_ايه_بي_اي_ديسكوفيري_إنشاء_ميثود": "googleapiclient.discovery.createMethod",
    "جوجل_ايه_بي_اي_ديسكوفيري_بويلد": "googleapiclient.discovery.build",
    "جوجل_ايه_بي_اي_ديسكوفيري_بويلد_فروم_دوكومينت": "googleapiclient.discovery.build_from_document",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة": "googleapiclient.discovery_cache.base.Cache",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_جلب": "googleapiclient.discovery_cache.base.Cache.get",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_ضبط": "googleapiclient.discovery_cache.base.Cache.set",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_اوتوديتيكت": "googleapiclient.discovery_cache.autodetect",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_جلب_ستاتيك_دوك": "googleapiclient.discovery_cache.get_static_doc",
    "جوجل_ايه_بي_اي_ديسكوفيري_ريساورك": "googleapiclient.discovery.Resource",
    "جوجل_ايه_بي_اي_ديسكوفيري_ريساورك_أغلق": "googleapiclient.discovery.Resource.close",
    "جوجل_ايه_بي_اي_ديسكوفيري_ريساورك_ميثود_باراميتيرس": "googleapiclient.discovery.ResourceMethodParameters",
    "جوجل_ايه_بي_اي_ديسكوفيري_ريساورك_ميثود_باراميتيرس_ضبط_باراميتيرس": "googleapiclient.discovery.ResourceMethodParameters.set_parameters",
    "جوجل_ايه_بي_اي_ديسكوفيري_فيكس_ميثود_اسم": "googleapiclient.discovery.fix_method_name",
    "جوجل_ايه_بي_اي_ديسكوفيري_مفتاح_2_بارام": "googleapiclient.discovery.key2param",
    "جوجل_ايه_بي_اي_ستشيما_ستشيماس": "googleapiclient.schema.Schemas",
    "جوجل_ايه_بي_اي_ستشيما_ستشيماس_بريتي_برينت_حسب_اسم": "googleapiclient.schema.Schemas.prettyPrintByName",
    "جوجل_ايه_بي_اي_ستشيما_ستشيماس_بريتي_برينت_ستشيما": "googleapiclient.schema.Schemas.prettyPrintSchema",
    "جوجل_ايه_بي_اي_ستشيما_ستشيماس_جلب": "googleapiclient.schema.Schemas.get",
    "جوجل_ايه_بي_اي_عينة_تولس_ينيت": "googleapiclient.sample_tools.init",
    "جوجل_ايه_بي_اي_موديل_أساس_موديل": "googleapiclient.model.BaseModel",
    "جوجل_ايه_بي_اي_موديل_أساس_موديل_ديسيرياليز": "googleapiclient.model.BaseModel.deserialize",
    "جوجل_ايه_بي_اي_موديل_أساس_موديل_ريسبونس": "googleapiclient.model.BaseModel.response",
    "جوجل_ايه_بي_اي_موديل_أساس_موديل_ريكويست": "googleapiclient.model.BaseModel.request",
    "جوجل_ايه_بي_اي_موديل_أساس_موديل_سيرياليز": "googleapiclient.model.BaseModel.serialize",
    "جوجل_ايه_بي_اي_موديل_بروتوكول_بوفير_موديل": "googleapiclient.model.ProtocolBufferModel",
    "جوجل_ايه_بي_اي_موديل_بروتوكول_بوفير_موديل_ديسيرياليز": "googleapiclient.model.ProtocolBufferModel.deserialize",
    "جوجل_ايه_بي_اي_موديل_بروتوكول_بوفير_موديل_سيرياليز": "googleapiclient.model.ProtocolBufferModel.serialize",
    "جوجل_ايه_بي_اي_موديل_جسون_موديل": "googleapiclient.model.JsonModel",
    "جوجل_ايه_بي_اي_موديل_جسون_موديل_ديسيرياليز": "googleapiclient.model.JsonModel.deserialize",
    "جوجل_ايه_بي_اي_موديل_جسون_موديل_سيرياليز": "googleapiclient.model.JsonModel.serialize",
    "جوجل_ايه_بي_اي_موديل_راو_موديل": "googleapiclient.model.RawModel",
    "جوجل_ايه_بي_اي_موديل_راو_موديل_ديسيرياليز": "googleapiclient.model.RawModel.deserialize",
    "جوجل_ايه_بي_اي_موديل_ماكيباتش": "googleapiclient.model.makepatch",
    "جوجل_ايه_بي_اي_موديل_موديل": "googleapiclient.model.Model",
    "جوجل_ايه_بي_اي_موديل_موديل_ريسبونس": "googleapiclient.model.Model.response",
    "جوجل_ايه_بي_اي_موديل_موديل_ريكويست": "googleapiclient.model.Model.request",
    "جوجل_ايه_بي_اي_موديل_ميديا_موديل": "googleapiclient.model.MediaModel",
    "جوجل_ايه_بي_اي_موديل_ميديا_موديل_ديسيرياليز": "googleapiclient.model.MediaModel.deserialize",
    "جوجل_ايه_بي_اي_ميميبارس_بارس_ميديا_مدى": "googleapiclient.mimeparse.parse_media_range",
    "جوجل_ايه_بي_اي_ميميبارس_بارس_ميم_نوع": "googleapiclient.mimeparse.parse_mime_type",
    "جوجل_ايه_بي_اي_ميميبارس_بيست_طابق": "googleapiclient.mimeparse.best_match",
    "جوجل_ايه_بي_اي_ميميبارس_فيتنيس_اند_كواليتي_بارسيد": "googleapiclient.mimeparse.fitness_and_quality_parsed",
    "جوجل_ايه_بي_اي_ميميبارس_كواليتي": "googleapiclient.mimeparse.quality",
    "جوجل_ايه_بي_اي_ميميبارس_كواليتي_بارسيد": "googleapiclient.mimeparse.quality_parsed",
    "جوجل_ايه_بي_اي_هتب_باتش_هتب_ريكويست": "googleapiclient.http.BatchHttpRequest",
    "جوجل_ايه_بي_اي_هتب_باتش_هتب_ريكويست_أضف": "googleapiclient.http.BatchHttpRequest.add",
    "جوجل_ايه_بي_اي_هتب_باتش_هتب_ريكويست_يكسيكوت": "googleapiclient.http.BatchHttpRequest.execute",
    "جوجل_ايه_بي_اي_هتب_بويلد_هتب": "googleapiclient.http.build_http",
    "جوجل_ايه_بي_اي_هتب_تونيل_باتش": "googleapiclient.http.tunnel_patch",
    "جوجل_ايه_بي_اي_هتب_ريكويست_موك_بويلدير": "googleapiclient.http.RequestMockBuilder",
    "جوجل_ايه_بي_اي_هتب_ضبط_وسير_اجينت": "googleapiclient.http.set_user_agent",
    "جوجل_ايه_بي_اي_هتب_ميديا_دونلود_بروجريس": "googleapiclient.http.MediaDownloadProgress",
    "جوجل_ايه_بي_اي_هتب_ميديا_دونلود_بروجريس_بروجريس": "googleapiclient.http.MediaDownloadProgress.progress",
    "جوجل_ايه_بي_اي_هتب_ميديا_ملف_وبلود": "googleapiclient.http.MediaFileUpload",
    "جوجل_ايه_بي_اي_هتب_ميديا_ملف_وبلود_إلى_جسون": "googleapiclient.http.MediaFileUpload.to_json",
    "جوجل_ايه_بي_اي_هتب_ميديا_ملف_وبلود_فروم_جسون": "googleapiclient.http.MediaFileUpload.from_json",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود": "googleapiclient.http.MediaUpload",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_إلى_جسون": "googleapiclient.http.MediaUpload.to_json",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_بروجريس": "googleapiclient.http.MediaUploadProgress",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_بروجريس_بروجريس": "googleapiclient.http.MediaUploadProgress.progress",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_تدفق": "googleapiclient.http.MediaUpload.stream",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_تشونكسيز": "googleapiclient.http.MediaUpload.chunksize",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_جديد_فروم_جسون": "googleapiclient.http.MediaUpload.new_from_json",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_جيتبيتيس": "googleapiclient.http.MediaUpload.getbytes",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_حجم": "googleapiclient.http.MediaUpload.size",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_ريسومابل": "googleapiclient.http.MediaUpload.resumable",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_ميميتيب": "googleapiclient.http.MediaUpload.mimetype",
    "جوجل_ايه_بي_اي_هتب_ميديا_وبلود_يملك_تدفق": "googleapiclient.http.MediaUpload.has_stream",
    "جوجل_ايه_بي_اي_هتب_ميديا_ين_ميموري_وبلود": "googleapiclient.http.MediaInMemoryUpload",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_دونلود": "googleapiclient.http.MediaIoBaseDownload",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_دونلود_التالي_مقطع": "googleapiclient.http.MediaIoBaseDownload.next_chunk",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود": "googleapiclient.http.MediaIoBaseUpload",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_إلى_جسون": "googleapiclient.http.MediaIoBaseUpload.to_json",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_تدفق": "googleapiclient.http.MediaIoBaseUpload.stream",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_تشونكسيز": "googleapiclient.http.MediaIoBaseUpload.chunksize",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_جيتبيتيس": "googleapiclient.http.MediaIoBaseUpload.getbytes",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_حجم": "googleapiclient.http.MediaIoBaseUpload.size",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_ريسومابل": "googleapiclient.http.MediaIoBaseUpload.resumable",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_ميميتيب": "googleapiclient.http.MediaIoBaseUpload.mimetype",
    "جوجل_ايه_بي_اي_هتب_ميديا_يو_أساس_وبلود_يملك_تدفق": "googleapiclient.http.MediaIoBaseUpload.has_stream",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست": "googleapiclient.http.HttpRequest",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_أضف_ريسبونس_رد_نداء": "googleapiclient.http.HttpRequest.add_response_callback",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_إلى_جسون": "googleapiclient.http.HttpRequest.to_json",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_التالي_مقطع": "googleapiclient.http.HttpRequest.next_chunk",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_فروم_جسون": "googleapiclient.http.HttpRequest.from_json",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_موك": "googleapiclient.http.HttpRequestMock",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_موك_يكسيكوت": "googleapiclient.http.HttpRequestMock.execute",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_نول_بوستبروك": "googleapiclient.http.HttpRequest.null_postproc",
    "جوجل_ايه_بي_اي_هتب_هتب_ريكويست_يكسيكوت": "googleapiclient.http.HttpRequest.execute",
    "جوجل_ايه_بي_اي_هتب_هتب_موك": "googleapiclient.http.HttpMock",
    "جوجل_ايه_بي_اي_هتب_هتب_موك_أغلق": "googleapiclient.http.HttpMock.close",
    "جوجل_ايه_بي_اي_هتب_هتب_موك_تسلسل": "googleapiclient.http.HttpMockSequence",
    "جوجل_ايه_بي_اي_هتب_هتب_موك_تسلسل_ريكويست": "googleapiclient.http.HttpMockSequence.request",
    "جوجل_ايه_بي_اي_هتب_هتب_موك_ريكويست": "googleapiclient.http.HttpMock.request",
    "جوجل_ايه_بي_اي_يرورس_باتش_خطأ": "googleapiclient.errors.BatchError",
    "جوجل_ايه_بي_اي_يرورس_خطأ": "googleapiclient.errors.Error",
    "جوجل_ايه_بي_اي_يرورس_ريسومابل_وبلود_خطأ": "googleapiclient.errors.ResumableUploadError",
    "جوجل_ايه_بي_اي_يرورس_ميديا_وبلود_حجم_خطأ": "googleapiclient.errors.MediaUploadSizeError",
    "جوجل_ايه_بي_اي_يرورس_هتب_خطأ": "googleapiclient.errors.HttpError",
    "جوجل_ايه_بي_اي_يرورس_وناكسيبتابل_ميم_نوع_خطأ": "googleapiclient.errors.UnacceptableMimeTypeError",
    "جوجل_ايه_بي_اي_يرورس_ونكنون_ابي_اسم_ور_فيرسيون": "googleapiclient.errors.UnknownApiNameOrVersion",
    "جوجل_ايه_بي_اي_يرورس_ونكنون_لينك_نوع": "googleapiclient.errors.UnknownLinkType",
    "جوجل_ايه_بي_اي_يرورس_ونكنون_ملف_نوع": "googleapiclient.errors.UnknownFileType",
    "جوجل_ايه_بي_اي_يرورس_ونيكسبيكتيد_بودي_خطأ": "googleapiclient.errors.UnexpectedBodyError",
    "جوجل_ايه_بي_اي_يرورس_ونيكسبيكتيد_ميثود_خطأ": "googleapiclient.errors.UnexpectedMethodError",
    "جوجل_ايه_بي_اي_يرورس_ينفاليد_جسون_خطأ": "googleapiclient.errors.InvalidJsonError",
    "جوجل_ايه_بي_اي_يرورس_ينفاليد_مقطع_حجم_خطأ": "googleapiclient.errors.InvalidChunkSizeError",
    "جوجل_ايه_بي_اي_يرورس_ينفاليد_نوتيفيكاتيون_خطأ": "googleapiclient.errors.InvalidNotificationError",
}

GOOGLEAPICLIENT_CONSTS = {
    "جوجل_ايه_بي_اي_تشانيل_X_GOOG_تشانيل_ID": "googleapiclient.channel.X_GOOG_CHANNEL_ID",
    "جوجل_ايه_بي_اي_تشانيل_X_GOOG_ريساورك_ID": "googleapiclient.channel.X_GOOG_RESOURCE_ID",
    "جوجل_ايه_بي_اي_تشانيل_X_GOOG_ريساورك_STATE": "googleapiclient.channel.X_GOOG_RESOURCE_STATE",
    "جوجل_ايه_بي_اي_تشانيل_X_GOOG_ريساورك_URI": "googleapiclient.channel.X_GOOG_RESOURCE_URI",
    "جوجل_ايه_بي_اي_تشانيل_X_GOOG_ميساج_رقم": "googleapiclient.channel.X_GOOG_MESSAGE_NUMBER",
    "جوجل_ايه_بي_اي_ديسكوفيري_HAS_ونيفيرس": "googleapiclient.discovery.HAS_UNIVERSE",
    "جوجل_ايه_بي_اي_ديسكوفيري_V1_ديسكوفيري_URI": "googleapiclient.discovery.V1_DISCOVERY_URI",
    "جوجل_ايه_بي_اي_ديسكوفيري_V2_ديسكوفيري_URI": "googleapiclient.discovery.V2_DISCOVERY_URI",
    "جوجل_ايه_بي_اي_ديسكوفيري_افتراضي_ميثود_DOC": "googleapiclient.discovery.DEFAULT_METHOD_DOC",
    "جوجل_ايه_بي_اي_ديسكوفيري_افتراضي_ونيفيرس": "googleapiclient.discovery.DEFAULT_UNIVERSE",
    "جوجل_ايه_بي_اي_ديسكوفيري_جوجل_API_USE_MTLS_يندبوينت": "googleapiclient.discovery.GOOGLE_API_USE_MTLS_ENDPOINT",
    "جوجل_ايه_بي_اي_ديسكوفيري_جوجل_API_USE_كلينت_سيرتيفيكات": "googleapiclient.discovery.GOOGLE_API_USE_CLIENT_CERTIFICATE",
    "جوجل_ايه_بي_اي_ديسكوفيري_جوجل_CLOUD_ونيفيرس_دومين": "googleapiclient.discovery.GOOGLE_CLOUD_UNIVERSE_DOMAIN",
    "جوجل_ايه_بي_اي_ديسكوفيري_ديسكوفيري_URI": "googleapiclient.discovery.DISCOVERY_URI",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_ديسكوفيري_DOC_DIR": "googleapiclient.discovery_cache.DISCOVERY_DOC_DIR",
    "جوجل_ايه_بي_اي_ديسكوفيري_ذاكرة_مؤقتة_ديسكوفيري_DOC_MAX_AGE": "googleapiclient.discovery_cache.DISCOVERY_DOC_MAX_AGE",
    "جوجل_ايه_بي_اي_موديل_API_فيرسيون_ميتاداتا_KEY": "googleapiclient.model.API_VERSION_METADATA_KEY",
    "جوجل_ايه_بي_اي_موديل_HAS_API_فيرسيون": "googleapiclient.model.HAS_API_VERSION",
    "جوجل_ايه_بي_اي_هتب_MAX_BATCH_LIMIT": "googleapiclient.http.MAX_BATCH_LIMIT",
    "جوجل_ايه_بي_اي_هتب_MAX_URI_طول": "googleapiclient.http.MAX_URI_LENGTH",
    "جوجل_ايه_بي_اي_هتب_افتراضي_CHUNK_SIZE": "googleapiclient.http.DEFAULT_CHUNK_SIZE",
    "جوجل_ايه_بي_اي_هتب_افتراضي_HTTP_مهلة_SEC": "googleapiclient.http.DEFAULT_HTTP_TIMEOUT_SEC",
}

IMPORT_MODULES = ['googleapiclient', 'googleapiclient.channel', 'googleapiclient.discovery', 'googleapiclient.discovery_cache', 'googleapiclient.discovery_cache.base', 'googleapiclient.errors', 'googleapiclient.http', 'googleapiclient.mimeparse', 'googleapiclient.model', 'googleapiclient.sample_tools', 'googleapiclient.schema']
IMPORT_CHECK = r"(?<![\w.])(?:googleapiclient)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLEAPICLIENT_HELP = [
    "# googleapiclient - واجهات جوجل",
]

_GOOGLEAPICLIENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _googleapiclient_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLEAPICLIENT_CONSTS:
        return GOOGLEAPICLIENT_CONSTS[word]
    if word in GOOGLEAPICLIENT_FUNCS:
        return GOOGLEAPICLIENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLEAPICLIENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLEAPICLIENT_TOKEN.sub(_googleapiclient_replace, text)
