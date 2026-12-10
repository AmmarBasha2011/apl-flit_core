"""مولّد تلقائياً — مكتبة flit_core لـ APL.

مكتبة flit_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flit_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLIT_CORE_FUNCS = {
    "فليت_كور_إعداد_إعداد_خطأ": "flit_core.config.ConfigError",
    "فليت_كور_إعداد_اسم_هل_فاليد": "flit_core.config.name_is_valid",
    "فليت_كور_إعداد_اقرأ_بيب_621_ميتاداتا": "flit_core.config.read_pep621_metadata",
    "فليت_كور_إعداد_اقرأ_فليت_إعداد": "flit_core.config.read_flit_config",
    "فليت_كور_إعداد_بريب_تومل_إعداد": "flit_core.config.prep_toml_config",
    "فليت_كور_إعداد_بيب_621_بيوبل": "flit_core.config.pep621_people",
    "فليت_كور_إعداد_ديسكريبتيون_فروم_ملف": "flit_core.config.description_from_file",
    "فليت_كور_إعداد_لوديد_إعداد": "flit_core.config.LoadedConfig",
    "فليت_كور_إعداد_لوديد_إعداد_أضف_سكريبتس": "flit_core.config.LoadedConfig.add_scripts",
    "فليت_كور_إعداد_نورماليز_بكج_اسم": "flit_core.config.normalize_pkg_name",
    "فليت_كور_إعداد_نورماليز_يمبورت_اسم": "flit_core.config.normalize_import_name",
    "فليت_كور_إعداد_نورماليس_سيمبل_ليسينس_يكسبر": "flit_core.config.normalise_simple_license_expr",
    "فليت_كور_إعداد_نورماليس_كومباوند_ليسينس_يكسبر": "flit_core.config.normalise_compound_license_expr",
    "فليت_كور_إعداد_نورماليس_ليسينس_استثناء": "flit_core.config.normalise_license_exception",
    "فليت_كور_إعداد_يسابس_يش": "flit_core.config.isabs_ish",
    "فليت_كور_إعداد_ينتري_بوينتس_كونفليكت": "flit_core.config.EntryPointsConflict",
    "فليت_كور_بويلدابي_بريبار_ميتاداتا_فور_بويلد_وهيل": "flit_core.buildapi.prepare_metadata_for_build_wheel",
    "فليت_كور_بويلدابي_بويلد_سديست": "flit_core.buildapi.build_sdist",
    "فليت_كور_بويلدابي_بويلد_وهيل": "flit_core.buildapi.build_wheel",
    "فليت_كور_بويلدابي_بويلد_يديتابل": "flit_core.buildapi.build_editable",
    "فليت_كور_بويلدابي_جلب_ريكويريس_فور_بويلد_وهيل": "flit_core.buildapi.get_requires_for_build_wheel",
    "فليت_كور_سديست_سديست_بويلدير": "flit_core.sdist.SdistBuilder",
    "فليت_كور_سديست_سديست_بويلدير_ابلي_ينكلوديس_يكسكلوديس": "flit_core.sdist.SdistBuilder.apply_includes_excludes",
    "فليت_كور_سديست_سديست_بويلدير_بريب_ينتري_بوينتس": "flit_core.sdist.SdistBuilder.prep_entry_points",
    "فليت_كور_سديست_سديست_بويلدير_بويلد": "flit_core.sdist.SdistBuilder.build",
    "فليت_كور_سديست_سديست_بويلدير_سيليكت_فيليس": "flit_core.sdist.SdistBuilder.select_files",
    "فليت_كور_سديست_سديست_بويلدير_فروم_يني_مسار": "flit_core.sdist.SdistBuilder.from_ini_path",
    "فليت_كور_سديست_كلين_تارينفو": "flit_core.sdist.clean_tarinfo",
    "فليت_كور_سديست_ملف_باتيرنس": "flit_core.sdist.FilePatterns",
    "فليت_كور_سديست_ملف_باتيرنس_طابق_دير": "flit_core.sdist.FilePatterns.match_dir",
    "فليت_كور_سديست_ملف_باتيرنس_طابق_ملف": "flit_core.sdist.FilePatterns.match_file",
    "فليت_كور_فيرسيونو_نورماليس_فيرسيون": "flit_core.versionno.normalise_version",
    "فليت_كور_كومون_VCS_خطأ": "flit_core.common.VCSError",
    "فليت_كور_كومون_اكتب_ينتري_بوينتس": "flit_core.common.write_entry_points",
    "فليت_كور_كومون_بارس_ينتري_بوينت": "flit_core.common.parse_entry_point",
    "فليت_كور_كومون_بروبليم_ين_مودول": "flit_core.common.ProblemInModule",
    "فليت_كور_كومون_تشيك_فيرسيون": "flit_core.common.check_version",
    "فليت_كور_كومون_جلب_دوكسترينج_اند_فيرسيون_فيا_است": "flit_core.common.get_docstring_and_version_via_ast",
    "فليت_كور_كومون_جلب_دوكسترينج_اند_فيرسيون_فيا_يمبورت": "flit_core.common.get_docstring_and_version_via_import",
    "فليت_كور_كومون_جلب_معلومات_فروم_مودول": "flit_core.common.get_info_from_module",
    "فليت_كور_كومون_ديست_معلومات_اسم": "flit_core.common.dist_info_name",
    "فليت_كور_كومون_ماك_ميتاداتا": "flit_core.common.make_metadata",
    "فليت_كور_كومون_مسار_هل_ويثين_ديريكتوري": "flit_core.common.path_is_within_directory",
    "فليت_كور_كومون_مودول": "flit_core.common.Module",
    "فليت_كور_كومون_مودول_تكرار_فيليس": "flit_core.common.Module.iter_files",
    "فليت_كور_كومون_ميتاداتا": "flit_core.common.Metadata",
    "فليت_كور_كومون_ميتاداتا_اكتب_ميتاداتا_ملف": "flit_core.common.Metadata.write_metadata_file",
    "فليت_كور_كومون_نو_دوكسترينج_خطأ": "flit_core.common.NoDocstringError",
    "فليت_كور_كومون_نو_فيرسيون_خطأ": "flit_core.common.NoVersionError",
    "فليت_كور_كومون_نورماليز_ديست_اسم": "flit_core.common.normalize_dist_name",
    "فليت_كور_كومون_نورماليز_ملف_بيرميسيونس": "flit_core.common.normalize_file_permissions",
    "فليت_كور_كومون_نورماليس_كور_ميتاداتا_اسم": "flit_core.common.normalise_core_metadata_name",
    "فليت_كور_كومون_هاش_ملف": "flit_core.common.hash_file",
    "فليت_كور_كومون_هل_فيرسيون_نص_اسيجنمينت": "flit_core.common.is_version_str_assignment",
    "فليت_كور_كومون_والك_بيانات_دير": "flit_core.common.walk_data_dir",
    "فليت_كور_كومون_ينفاليد_فيرسيون": "flit_core.common.InvalidVersion",
    "فليت_كور_وهيل_اضمم_تيميستامب_فروم_ينف": "flit_core.wheel.zip_timestamp_from_env",
    "فليت_كور_وهيل_ماك_وهيل_ين": "flit_core.wheel.make_wheel_in",
    "فليت_كور_وهيل_مين": "flit_core.wheel.main",
    "فليت_كور_وهيل_وهيل_بويلدير": "flit_core.wheel.WheelBuilder",
    "فليت_كور_وهيل_وهيل_بويلدير_أضف_بث": "flit_core.wheel.WheelBuilder.add_pth",
    "فليت_كور_وهيل_وهيل_بويلدير_أضف_بيانات_ديريكتوري": "flit_core.wheel.WheelBuilder.add_data_directory",
    "فليت_كور_وهيل_وهيل_بويلدير_اكتب_ريكورد": "flit_core.wheel.WheelBuilder.write_record",
    "فليت_كور_وهيل_وهيل_بويلدير_اكتب_ميتاداتا": "flit_core.wheel.WheelBuilder.write_metadata",
    "فليت_كور_وهيل_وهيل_بويلدير_انسخ_مودول": "flit_core.wheel.WheelBuilder.copy_module",
    "فليت_كور_وهيل_وهيل_بويلدير_بويلد": "flit_core.wheel.WheelBuilder.build",
    "فليت_كور_وهيل_وهيل_بويلدير_فروم_يني_مسار": "flit_core.wheel.WheelBuilder.from_ini_path",
}

FLIT_CORE_CONSTS = {
}

IMPORT_MODULES = ['flit_core', 'flit_core.buildapi', 'flit_core.common', 'flit_core.config', 'flit_core.sdist', 'flit_core.versionno', 'flit_core.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:flit_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLIT_CORE_HELP = [
    "# flit_core - مكتبة flit_core للغة APL",
]

_FLIT_CORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flit_core_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLIT_CORE_CONSTS:
        return FLIT_CORE_CONSTS[word]
    if word in FLIT_CORE_FUNCS:
        return FLIT_CORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLIT_CORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLIT_CORE_TOKEN.sub(_flit_core_replace, text)
