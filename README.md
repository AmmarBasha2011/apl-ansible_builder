Last updated: 2026-12-08

# مكتبة ansible_builder للغة APL

مكتبة ansible_builder للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `ansible_builder`.

## التثبيت

```
عمار مكتبة تحميل ansible_builder
```

أو من داخل مشروعك:

```apl
استورد ansible_builder
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `ansible_builder`، فلازم تكون متسطبة:

```
pip install ansible-builder
```

## الكلمات اللي بتضيفها

**46 عنصراً عربياً** (الدوال: 39، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي` | `ansible_builder.policies.BaseImagePolicy` | دالة |
| `انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي_اكتب_بوليسي` | `ansible_builder.policies.BaseImagePolicy.write_policy` | دالة |
| `انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي_جينيرات_بوليسي` | `ansible_builder.policies.BaseImagePolicy.generate_policy` | دالة |
| `انسيبل_بويلدير_بوليسيس_بوليسي_تشويسيس` | `ansible_builder.policies.PolicyChoices` | دالة |
| `انسيبل_بويلدير_بوليسيس_ريجيكت_كل` | `ansible_builder.policies.RejectAll` | دالة |
| `انسيبل_بويلدير_بوليسيس_ريجيكت_كل_جينيرات_بوليسي` | `ansible_builder.policies.RejectAll.generate_policy` | دالة |
| `انسيبل_بويلدير_بوليسيس_سيجنيد_يدينتيتي_نوع` | `ansible_builder.policies.SignedIdentityType` | دالة |
| `انسيبل_بويلدير_بوليسيس_يجنور_كل` | `ansible_builder.policies.IgnoreAll` | دالة |
| `انسيبل_بويلدير_بوليسيس_يجنور_كل_جينيرات_بوليسي` | `ansible_builder.policies.IgnoreAll.generate_policy` | دالة |
| `انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك` | `ansible_builder.policies.ExactReference` | دالة |
| `انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك_أضف_يماج` | `ansible_builder.policies.ExactReference.add_image` | دالة |
| `انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك_جينيرات_بوليسي` | `ansible_builder.policies.ExactReference.generate_policy` | دالة |
| `انسيبل_بويلدير_كلي_أضف_كونتينير_خيارات` | `ansible_builder.cli.add_container_options` | دالة |
| `انسيبل_بويلدير_كلي_بارس_ارجس` | `ansible_builder.cli.parse_args` | دالة |
| `انسيبل_بويلدير_كلي_بويلد_ارج_اكتيون` | `ansible_builder.cli.BuildArgAction` | دالة |
| `انسيبل_بويلدير_كلي_جلب_فيرسيون` | `ansible_builder.cli.get_version` | دالة |
| `انسيبل_بويلدير_كلي_شغّل` | `ansible_builder.cli.run` | دالة |
| `انسيبل_بويلدير_كلي_كوستوم_فيربوسيتي_اكتيون` | `ansible_builder.cli.CustomVerbosityAction` | دالة |
| `انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل` | `ansible_builder.containerfile.Containerfile` | دالة |
| `انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل_اكتب` | `ansible_builder.containerfile.Containerfile.write` | دالة |
| `انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل_بريبار` | `ansible_builder.containerfile.Containerfile.prepare` | دالة |
| `انسيبل_بويلدير_مين_انسيبل_بويلدير` | `ansible_builder.main.AnsibleBuilder` | دالة |
| `انسيبل_بويلدير_مين_انسيبل_بويلدير_إنشاء` | `ansible_builder.main.AnsibleBuilder.create` | دالة |
| `انسيبل_بويلدير_مين_انسيبل_بويلدير_بويلد` | `ansible_builder.main.AnsibleBuilder.build` | دالة |
| `انسيبل_بويلدير_وتيلس_اكتب_ملف` | `ansible_builder.utils.write_file` | دالة |
| `انسيبل_بويلدير_وتيلس_انسخ_ديريكتوري` | `ansible_builder.utils.copy_directory` | دالة |
| `انسيبل_بويلدير_وتيلس_انسخ_ملف` | `ansible_builder.utils.copy_file` | دالة |
| `انسيبل_بويلدير_وتيلس_ديبريكاتيون_نوتيك` | `ansible_builder.utils.deprecation_notice` | دالة |
| `انسيبل_بويلدير_وتيلس_شغّل_كوماند` | `ansible_builder.utils.run_command` | دالة |
| `انسيبل_بويلدير_وتيلس_ضبط_افتراضي_ملف_بيرميسيونس` | `ansible_builder.utils.set_default_file_permissions` | دالة |
| `انسيبل_بويلدير_وتيلس_كولور_صفّي` | `ansible_builder.utils.ColorFilter` | دالة |
| `انسيبل_بويلدير_وتيلس_كولور_صفّي_صفّي` | `ansible_builder.utils.ColorFilter.filter` | دالة |
| `انسيبل_بويلدير_وتيلس_كونفيجور_لوجير` | `ansible_builder.utils.configure_logger` | دالة |
| `انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون` | `ansible_builder.user_definition.UserDefinition` | دالة |
| `انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون_جلب_ديب_ابس_مسار` | `ansible_builder.user_definition.UserDefinition.get_dep_abs_path` | دالة |
| `انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون_فاليدات` | `ansible_builder.user_definition.UserDefinition.validate` | دالة |
| `انسيبل_بويلدير_وسير_ديفينيتيون_يماج_ديسكريبتيون` | `ansible_builder.user_definition.ImageDescription` | دالة |
| `انسيبل_بويلدير_ي_ستشيما_فاليدات_ستشيما` | `ansible_builder.ee_schema.validate_schema` | دالة |
| `انسيبل_بويلدير_يكسيبتيونس_ديفينيتيون_خطأ` | `ansible_builder.exceptions.DefinitionError` | دالة |
| `انسيبل_بويلدير_كونستانتس_EXCL_كوليكتيونس_فيلينام` | `ansible_builder.constants.EXCL_COLLECTIONS_FILENAME` | ثابت |
| `انسيبل_بويلدير_كونستانتس_FINAL_IMAGE_BIN_PATH` | `ansible_builder.constants.FINAL_IMAGE_BIN_PATH` | ثابت |
| `انسيبل_بويلدير_كونستانتس_STD_PIP_فيلينام` | `ansible_builder.constants.STD_PIP_FILENAME` | ثابت |
| `انسيبل_بويلدير_كونستانتس_STD_بينديب_فيلينام` | `ansible_builder.constants.STD_BINDEP_FILENAME` | ثابت |
| `انسيبل_بويلدير_كونستانتس_STD_جالاكسي_فيلينام` | `ansible_builder.constants.STD_GALAXY_FILENAME` | ثابت |
| `انسيبل_بويلدير_كونستانتس_افتراضي_EE_باسينام` | `ansible_builder.constants.DEFAULT_EE_BASENAME` | ثابت |
| `انسيبل_بويلدير_كونستانتس_سوكسيس_لوجليفيل` | `ansible_builder.constants.SUCCESS_LOGLEVEL` | ثابت |
