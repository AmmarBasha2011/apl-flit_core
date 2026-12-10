# مكتبة flit_core للغة APL

مكتبة flit_core للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flit_core`.

## التثبيت

```
عمار مكتبة تحميل flit_core
```

أو من داخل مشروعك:

```apl
استورد flit_core
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flit_core`، فلازم تكون متسطبة:

```
pip install flit_core
```

## الكلمات اللي بتضيفها

**67 عنصراً عربياً** (الدوال: 67، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فليت_كور_إعداد_إعداد_خطأ` | `flit_core.config.ConfigError` | دالة |
| `فليت_كور_إعداد_اسم_هل_فاليد` | `flit_core.config.name_is_valid` | دالة |
| `فليت_كور_إعداد_اقرأ_بيب_621_ميتاداتا` | `flit_core.config.read_pep621_metadata` | دالة |
| `فليت_كور_إعداد_اقرأ_فليت_إعداد` | `flit_core.config.read_flit_config` | دالة |
| `فليت_كور_إعداد_بريب_تومل_إعداد` | `flit_core.config.prep_toml_config` | دالة |
| `فليت_كور_إعداد_بيب_621_بيوبل` | `flit_core.config.pep621_people` | دالة |
| `فليت_كور_إعداد_ديسكريبتيون_فروم_ملف` | `flit_core.config.description_from_file` | دالة |
| `فليت_كور_إعداد_لوديد_إعداد` | `flit_core.config.LoadedConfig` | دالة |
| `فليت_كور_إعداد_لوديد_إعداد_أضف_سكريبتس` | `flit_core.config.LoadedConfig.add_scripts` | دالة |
| `فليت_كور_إعداد_نورماليز_بكج_اسم` | `flit_core.config.normalize_pkg_name` | دالة |
| `فليت_كور_إعداد_نورماليز_يمبورت_اسم` | `flit_core.config.normalize_import_name` | دالة |
| `فليت_كور_إعداد_نورماليس_سيمبل_ليسينس_يكسبر` | `flit_core.config.normalise_simple_license_expr` | دالة |
| `فليت_كور_إعداد_نورماليس_كومباوند_ليسينس_يكسبر` | `flit_core.config.normalise_compound_license_expr` | دالة |
| `فليت_كور_إعداد_نورماليس_ليسينس_استثناء` | `flit_core.config.normalise_license_exception` | دالة |
| `فليت_كور_إعداد_يسابس_يش` | `flit_core.config.isabs_ish` | دالة |
| `فليت_كور_إعداد_ينتري_بوينتس_كونفليكت` | `flit_core.config.EntryPointsConflict` | دالة |
| `فليت_كور_بويلدابي_بريبار_ميتاداتا_فور_بويلد_وهيل` | `flit_core.buildapi.prepare_metadata_for_build_wheel` | دالة |
| `فليت_كور_بويلدابي_بويلد_سديست` | `flit_core.buildapi.build_sdist` | دالة |
| `فليت_كور_بويلدابي_بويلد_وهيل` | `flit_core.buildapi.build_wheel` | دالة |
| `فليت_كور_بويلدابي_بويلد_يديتابل` | `flit_core.buildapi.build_editable` | دالة |
| `فليت_كور_بويلدابي_جلب_ريكويريس_فور_بويلد_وهيل` | `flit_core.buildapi.get_requires_for_build_wheel` | دالة |
| `فليت_كور_سديست_سديست_بويلدير` | `flit_core.sdist.SdistBuilder` | دالة |
| `فليت_كور_سديست_سديست_بويلدير_ابلي_ينكلوديس_يكسكلوديس` | `flit_core.sdist.SdistBuilder.apply_includes_excludes` | دالة |
| `فليت_كور_سديست_سديست_بويلدير_بريب_ينتري_بوينتس` | `flit_core.sdist.SdistBuilder.prep_entry_points` | دالة |
| `فليت_كور_سديست_سديست_بويلدير_بويلد` | `flit_core.sdist.SdistBuilder.build` | دالة |
| `فليت_كور_سديست_سديست_بويلدير_سيليكت_فيليس` | `flit_core.sdist.SdistBuilder.select_files` | دالة |
| `فليت_كور_سديست_سديست_بويلدير_فروم_يني_مسار` | `flit_core.sdist.SdistBuilder.from_ini_path` | دالة |
| `فليت_كور_سديست_كلين_تارينفو` | `flit_core.sdist.clean_tarinfo` | دالة |
| `فليت_كور_سديست_ملف_باتيرنس` | `flit_core.sdist.FilePatterns` | دالة |
| `فليت_كور_سديست_ملف_باتيرنس_طابق_دير` | `flit_core.sdist.FilePatterns.match_dir` | دالة |
| `فليت_كور_سديست_ملف_باتيرنس_طابق_ملف` | `flit_core.sdist.FilePatterns.match_file` | دالة |
| `فليت_كور_فيرسيونو_نورماليس_فيرسيون` | `flit_core.versionno.normalise_version` | دالة |
| `فليت_كور_كومون_VCS_خطأ` | `flit_core.common.VCSError` | دالة |
| `فليت_كور_كومون_اكتب_ينتري_بوينتس` | `flit_core.common.write_entry_points` | دالة |
| `فليت_كور_كومون_بارس_ينتري_بوينت` | `flit_core.common.parse_entry_point` | دالة |
| `فليت_كور_كومون_بروبليم_ين_مودول` | `flit_core.common.ProblemInModule` | دالة |
| `فليت_كور_كومون_تشيك_فيرسيون` | `flit_core.common.check_version` | دالة |
| `فليت_كور_كومون_جلب_دوكسترينج_اند_فيرسيون_فيا_است` | `flit_core.common.get_docstring_and_version_via_ast` | دالة |
| `فليت_كور_كومون_جلب_دوكسترينج_اند_فيرسيون_فيا_يمبورت` | `flit_core.common.get_docstring_and_version_via_import` | دالة |
| `فليت_كور_كومون_جلب_معلومات_فروم_مودول` | `flit_core.common.get_info_from_module` | دالة |
| `فليت_كور_كومون_ديست_معلومات_اسم` | `flit_core.common.dist_info_name` | دالة |
| `فليت_كور_كومون_ماك_ميتاداتا` | `flit_core.common.make_metadata` | دالة |
| `فليت_كور_كومون_مسار_هل_ويثين_ديريكتوري` | `flit_core.common.path_is_within_directory` | دالة |
| `فليت_كور_كومون_مودول` | `flit_core.common.Module` | دالة |
| `فليت_كور_كومون_مودول_تكرار_فيليس` | `flit_core.common.Module.iter_files` | دالة |
| `فليت_كور_كومون_ميتاداتا` | `flit_core.common.Metadata` | دالة |
| `فليت_كور_كومون_ميتاداتا_اكتب_ميتاداتا_ملف` | `flit_core.common.Metadata.write_metadata_file` | دالة |
| `فليت_كور_كومون_نو_دوكسترينج_خطأ` | `flit_core.common.NoDocstringError` | دالة |
| `فليت_كور_كومون_نو_فيرسيون_خطأ` | `flit_core.common.NoVersionError` | دالة |
| `فليت_كور_كومون_نورماليز_ديست_اسم` | `flit_core.common.normalize_dist_name` | دالة |
| `فليت_كور_كومون_نورماليز_ملف_بيرميسيونس` | `flit_core.common.normalize_file_permissions` | دالة |
| `فليت_كور_كومون_نورماليس_كور_ميتاداتا_اسم` | `flit_core.common.normalise_core_metadata_name` | دالة |
| `فليت_كور_كومون_هاش_ملف` | `flit_core.common.hash_file` | دالة |
| `فليت_كور_كومون_هل_فيرسيون_نص_اسيجنمينت` | `flit_core.common.is_version_str_assignment` | دالة |
| `فليت_كور_كومون_والك_بيانات_دير` | `flit_core.common.walk_data_dir` | دالة |
| `فليت_كور_كومون_ينفاليد_فيرسيون` | `flit_core.common.InvalidVersion` | دالة |
| `فليت_كور_وهيل_اضمم_تيميستامب_فروم_ينف` | `flit_core.wheel.zip_timestamp_from_env` | دالة |
| `فليت_كور_وهيل_ماك_وهيل_ين` | `flit_core.wheel.make_wheel_in` | دالة |
| `فليت_كور_وهيل_مين` | `flit_core.wheel.main` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير` | `flit_core.wheel.WheelBuilder` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_أضف_بث` | `flit_core.wheel.WheelBuilder.add_pth` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_أضف_بيانات_ديريكتوري` | `flit_core.wheel.WheelBuilder.add_data_directory` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_اكتب_ريكورد` | `flit_core.wheel.WheelBuilder.write_record` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_اكتب_ميتاداتا` | `flit_core.wheel.WheelBuilder.write_metadata` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_انسخ_مودول` | `flit_core.wheel.WheelBuilder.copy_module` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_بويلد` | `flit_core.wheel.WheelBuilder.build` | دالة |
| `فليت_كور_وهيل_وهيل_بويلدير_فروم_يني_مسار` | `flit_core.wheel.WheelBuilder.from_ini_path` | دالة |
