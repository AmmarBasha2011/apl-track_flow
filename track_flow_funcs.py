"""مولّد تلقائياً — مكتبة track_flow لـ APL.

مكتبة track_flow للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية track_flow، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TRACK_FLOW_FUNCS = {
    "مكتبة_DTO_دتو_تراك_DTO": "track_flow.DTO.dto.TrackDTO",
    "مكتبة_DTO_دتو_داتافرام_إلى_تراك_دتوس": "track_flow.DTO.dto.dataframe_to_track_dtos",
    "مكتبة_ترانسفورم_ترانسفورم_ترانسفورم_إلى_DTO": "track_flow.transform.transform.transform_to_DTO",
    "مكتبة_ترانسفورم_ترانسفورم_ترانسفورم_إلى_DTO_ترانسفورم": "track_flow.transform.transform.transform_to_DTO.transform",
    "مكتبة_حمّل_حمّل_لودير_S_3": "track_flow.load.load.LoaderS3",
    "مكتبة_حمّل_حمّل_لودير_S_3_حمّل": "track_flow.load.load.LoaderS3.load",
    "مكتبة_كونتراكتس_تراسفورمير_ترانسفورمير": "track_flow.contracts.trasformer.transformer",
    "مكتبة_كونتراكتس_تراسفورمير_ترانسفورمير_ترانسفورم": "track_flow.contracts.trasformer.transformer.transform",
    "مكتبة_كونتراكتس_لودير_لودير": "track_flow.contracts.loader.loader",
    "مكتبة_كونتراكتس_لودير_لودير_حمّل": "track_flow.contracts.loader.loader.load",
    "مكتبة_كونتراكتس_يكستراكتور_يكستراكتور": "track_flow.contracts.extractor.extractor",
    "مكتبة_كونتراكتس_يكستراكتور_يكستراكتور_يكستراكت": "track_flow.contracts.extractor.extractor.extract",
    "مكتبة_مين_شغّل_تراكس_يتل": "track_flow.main.run_tracks_etl",
    "مكتبة_وتيلس_ملف_ماناجير_جلب_اوتبوت_دير": "track_flow.utils.file_manager.get_output_dir",
    "مكتبة_وتيلس_ملف_ماناجير_جلب_اوتبوت_مسار": "track_flow.utils.file_manager.get_output_path",
    "مكتبة_وتيلس_ملف_ماناجير_ينسور_دير_يكسيستس": "track_flow.utils.file_manager.ensure_dir_exists",
    "مكتبة_يكستراكت_يكستراكت_يكستراكسيون_ابي": "track_flow.extract.extract.extraccion_Api",
    "مكتبة_يكستراكت_يكستراكت_يكستراكسيون_ابي_جلب_توكين": "track_flow.extract.extract.extraccion_Api.get_token",
    "مكتبة_يكستراكت_يكستراكت_يكستراكسيون_ابي_يكستراكت": "track_flow.extract.extract.extraccion_Api.extract",
}

TRACK_FLOW_CONSTS = {
    "مكتبة_وتيلس_ملف_ماناجير_BASE_DIR": "track_flow.utils.file_manager.BASE_DIR",
    "مكتبة_وتيلس_ملف_ماناجير_افتراضي_اوتبوت_DIR": "track_flow.utils.file_manager.DEFAULT_OUTPUT_DIR",
}

IMPORT_MODULES = ['track_flow', 'track_flow.DTO.dto', 'track_flow.contracts.extractor', 'track_flow.contracts.loader', 'track_flow.contracts.trasformer', 'track_flow.extract.extract', 'track_flow.load.load', 'track_flow.main', 'track_flow.transform.transform', 'track_flow.utils.file_manager']
IMPORT_CHECK = r"(?<![\w.])(?:track_flow)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TRACK_FLOW_HELP = [
    "# track_flow - مكتبة track_flow للغة APL",
]

_TRACK_FLOW_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _track_flow_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TRACK_FLOW_CONSTS:
        return TRACK_FLOW_CONSTS[word]
    if word in TRACK_FLOW_FUNCS:
        return TRACK_FLOW_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TRACK_FLOW_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TRACK_FLOW_TOKEN.sub(_track_flow_replace, text)
