"""مولّد تلقائياً — مكتبة ansible_builder لـ APL.

مكتبة ansible_builder للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية ansible_builder، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANSIBLE_BUILDER_FUNCS = {
    "انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي": "ansible_builder.policies.BaseImagePolicy",
    "انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي_اكتب_بوليسي": "ansible_builder.policies.BaseImagePolicy.write_policy",
    "انسيبل_بويلدير_بوليسيس_أساس_يماج_بوليسي_جينيرات_بوليسي": "ansible_builder.policies.BaseImagePolicy.generate_policy",
    "انسيبل_بويلدير_بوليسيس_بوليسي_تشويسيس": "ansible_builder.policies.PolicyChoices",
    "انسيبل_بويلدير_بوليسيس_ريجيكت_كل": "ansible_builder.policies.RejectAll",
    "انسيبل_بويلدير_بوليسيس_ريجيكت_كل_جينيرات_بوليسي": "ansible_builder.policies.RejectAll.generate_policy",
    "انسيبل_بويلدير_بوليسيس_سيجنيد_يدينتيتي_نوع": "ansible_builder.policies.SignedIdentityType",
    "انسيبل_بويلدير_بوليسيس_يجنور_كل": "ansible_builder.policies.IgnoreAll",
    "انسيبل_بويلدير_بوليسيس_يجنور_كل_جينيرات_بوليسي": "ansible_builder.policies.IgnoreAll.generate_policy",
    "انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك": "ansible_builder.policies.ExactReference",
    "انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك_أضف_يماج": "ansible_builder.policies.ExactReference.add_image",
    "انسيبل_بويلدير_بوليسيس_يكساكت_ريفيرينك_جينيرات_بوليسي": "ansible_builder.policies.ExactReference.generate_policy",
    "انسيبل_بويلدير_كلي_أضف_كونتينير_خيارات": "ansible_builder.cli.add_container_options",
    "انسيبل_بويلدير_كلي_بارس_ارجس": "ansible_builder.cli.parse_args",
    "انسيبل_بويلدير_كلي_بويلد_ارج_اكتيون": "ansible_builder.cli.BuildArgAction",
    "انسيبل_بويلدير_كلي_جلب_فيرسيون": "ansible_builder.cli.get_version",
    "انسيبل_بويلدير_كلي_شغّل": "ansible_builder.cli.run",
    "انسيبل_بويلدير_كلي_كوستوم_فيربوسيتي_اكتيون": "ansible_builder.cli.CustomVerbosityAction",
    "انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل": "ansible_builder.containerfile.Containerfile",
    "انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل_اكتب": "ansible_builder.containerfile.Containerfile.write",
    "انسيبل_بويلدير_كونتينيرفيل_كونتينيرفيل_بريبار": "ansible_builder.containerfile.Containerfile.prepare",
    "انسيبل_بويلدير_مين_انسيبل_بويلدير": "ansible_builder.main.AnsibleBuilder",
    "انسيبل_بويلدير_مين_انسيبل_بويلدير_إنشاء": "ansible_builder.main.AnsibleBuilder.create",
    "انسيبل_بويلدير_مين_انسيبل_بويلدير_بويلد": "ansible_builder.main.AnsibleBuilder.build",
    "انسيبل_بويلدير_وتيلس_اكتب_ملف": "ansible_builder.utils.write_file",
    "انسيبل_بويلدير_وتيلس_انسخ_ديريكتوري": "ansible_builder.utils.copy_directory",
    "انسيبل_بويلدير_وتيلس_انسخ_ملف": "ansible_builder.utils.copy_file",
    "انسيبل_بويلدير_وتيلس_ديبريكاتيون_نوتيك": "ansible_builder.utils.deprecation_notice",
    "انسيبل_بويلدير_وتيلس_شغّل_كوماند": "ansible_builder.utils.run_command",
    "انسيبل_بويلدير_وتيلس_ضبط_افتراضي_ملف_بيرميسيونس": "ansible_builder.utils.set_default_file_permissions",
    "انسيبل_بويلدير_وتيلس_كولور_صفّي": "ansible_builder.utils.ColorFilter",
    "انسيبل_بويلدير_وتيلس_كولور_صفّي_صفّي": "ansible_builder.utils.ColorFilter.filter",
    "انسيبل_بويلدير_وتيلس_كونفيجور_لوجير": "ansible_builder.utils.configure_logger",
    "انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون": "ansible_builder.user_definition.UserDefinition",
    "انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون_جلب_ديب_ابس_مسار": "ansible_builder.user_definition.UserDefinition.get_dep_abs_path",
    "انسيبل_بويلدير_وسير_ديفينيتيون_وسير_ديفينيتيون_فاليدات": "ansible_builder.user_definition.UserDefinition.validate",
    "انسيبل_بويلدير_وسير_ديفينيتيون_يماج_ديسكريبتيون": "ansible_builder.user_definition.ImageDescription",
    "انسيبل_بويلدير_ي_ستشيما_فاليدات_ستشيما": "ansible_builder.ee_schema.validate_schema",
    "انسيبل_بويلدير_يكسيبتيونس_ديفينيتيون_خطأ": "ansible_builder.exceptions.DefinitionError",
}

ANSIBLE_BUILDER_CONSTS = {
    "انسيبل_بويلدير_كونستانتس_EXCL_كوليكتيونس_فيلينام": "ansible_builder.constants.EXCL_COLLECTIONS_FILENAME",
    "انسيبل_بويلدير_كونستانتس_FINAL_IMAGE_BIN_PATH": "ansible_builder.constants.FINAL_IMAGE_BIN_PATH",
    "انسيبل_بويلدير_كونستانتس_STD_PIP_فيلينام": "ansible_builder.constants.STD_PIP_FILENAME",
    "انسيبل_بويلدير_كونستانتس_STD_بينديب_فيلينام": "ansible_builder.constants.STD_BINDEP_FILENAME",
    "انسيبل_بويلدير_كونستانتس_STD_جالاكسي_فيلينام": "ansible_builder.constants.STD_GALAXY_FILENAME",
    "انسيبل_بويلدير_كونستانتس_افتراضي_EE_باسينام": "ansible_builder.constants.DEFAULT_EE_BASENAME",
    "انسيبل_بويلدير_كونستانتس_سوكسيس_لوجليفيل": "ansible_builder.constants.SUCCESS_LOGLEVEL",
}

IMPORT_MODULES = ['ansible_builder', 'ansible_builder.cli', 'ansible_builder.constants', 'ansible_builder.containerfile', 'ansible_builder.ee_schema', 'ansible_builder.exceptions', 'ansible_builder.main', 'ansible_builder.policies', 'ansible_builder.user_definition', 'ansible_builder.utils']
IMPORT_CHECK = r"(?<![\w.])(?:ansible_builder)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANSIBLE_BUILDER_HELP = [
    "# ansible_builder - مكتبة ansible_builder للغة APL",
]

_ANSIBLE_BUILDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _ansible_builder_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANSIBLE_BUILDER_CONSTS:
        return ANSIBLE_BUILDER_CONSTS[word]
    if word in ANSIBLE_BUILDER_FUNCS:
        return ANSIBLE_BUILDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANSIBLE_BUILDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANSIBLE_BUILDER_TOKEN.sub(_ansible_builder_replace, text)
