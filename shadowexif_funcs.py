"""مولّد تلقائياً — مكتبة shadowexif لـ APL.

مكتبة shadowexif للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية shadowexif، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SHADOWEXIF_FUNCS = {
    "شادويكسيف_كلي_CLI_بروجريس_تراكير": "shadowexif.cli.CLIProgressTracker",
    "شادويكسيف_كلي_CLI_بروجريس_تراكير_حدّث": "shadowexif.cli.CLIProgressTracker.update",
    "شادويكسيف_كلي_إنشاء_بارسير": "shadowexif.cli.create_parser",
    "شادويكسيف_كلي_برينت_إحصاءات": "shadowexif.cli.print_statistics",
    "شادويكسيف_كلي_برينت_بانير": "shadowexif.cli.print_banner",
    "شادويكسيف_كلي_برينت_بروجريس_بار": "shadowexif.cli.print_progress_bar",
    "شادويكسيف_كلي_برينت_كومبليتيون_ميساج": "shadowexif.cli.print_completion_message",
    "شادويكسيف_كلي_فاليدات_اوتبوت_مسار": "shadowexif.cli.validate_output_path",
    "شادويكسيف_كلي_فاليدات_ينبوت_مسار": "shadowexif.cli.validate_input_path",
    "شادويكسيف_كلي_فورمات_بايتات": "shadowexif.cli.format_bytes",
    "شادويكسيف_كلي_مين": "shadowexif.cli.main",
    "شادويكسيف_كور_بروسيسينج_إحصاءات": "shadowexif.core.ProcessingStats",
    "شادويكسيف_كور_بروسيسينج_إحصاءات_سوكسيس_معدل": "shadowexif.core.ProcessingStats.success_rate",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور": "shadowexif.core.ShadowEXIFProcessor",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_بروسيس_باتش": "shadowexif.core.ShadowEXIFProcessor.process_batch",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_بروسيس_ديريكتوري": "shadowexif.core.ShadowEXIFProcessor.process_directory",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_بروسيس_ملف": "shadowexif.core.ShadowEXIFProcessor.process_file",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_جد_يماجيس": "shadowexif.core.ShadowEXIFProcessor.find_images",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_جلب_ملف_حجم": "shadowexif.core.ShadowEXIFProcessor.get_file_size",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_ريداكت_يكسيف": "shadowexif.core.ShadowEXIFProcessor.redact_exif",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_ستريب_يكسيف": "shadowexif.core.ShadowEXIFProcessor.strip_exif",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_هل_سوبورتيد_فورمات": "shadowexif.core.ShadowEXIFProcessor.is_supported_format",
    "شادويكسيف_كور_شادو_EXIF_بروسيسور_يملك_يكسيف_بيانات": "shadowexif.core.ShadowEXIFProcessor.has_exif_data",
}

SHADOWEXIF_CONSTS = {
}

IMPORT_MODULES = ['shadowexif', 'shadowexif.cli', 'shadowexif.core']
IMPORT_CHECK = r"(?<![\w.])(?:shadowexif)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SHADOWEXIF_HELP = [
    "# shadowexif - مكتبة shadowexif للغة APL",
]

_SHADOWEXIF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _shadowexif_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SHADOWEXIF_CONSTS:
        return SHADOWEXIF_CONSTS[word]
    if word in SHADOWEXIF_FUNCS:
        return SHADOWEXIF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SHADOWEXIF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SHADOWEXIF_TOKEN.sub(_shadowexif_replace, text)
