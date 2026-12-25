"""مولّد تلقائياً — مكتبة langchain_cli لـ APL.

مكتبة langchain_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_CLI_FUNCS = {
    "مكتبة_ديف_سكريبتس_إنشاء_ديمو_سيرفير": "langchain_cli.dev_scripts.create_demo_server",
    "مكتبة_ديف_سكريبتس_إنشاء_ديمو_سيرفير_تشات": "langchain_cli.dev_scripts.create_demo_server_chat",
    "مكتبة_ديف_سكريبتس_إنشاء_ديمو_سيرفير_كونفيجورابل": "langchain_cli.dev_scripts.create_demo_server_configurable",
    "مكتبة_كلي_سيرف": "langchain_cli.cli.serve",
    "مكتبة_ناميسباسيس_اب_أضف": "langchain_cli.namespaces.app.add",
    "مكتبة_ناميسباسيس_اب_احذف": "langchain_cli.namespaces.app.remove",
    "مكتبة_ناميسباسيس_اب_جديد": "langchain_cli.namespaces.app.new",
    "مكتبة_ناميسباسيس_اب_سيرف": "langchain_cli.namespaces.app.serve",
    "مكتبة_ناميسباسيس_تيمبلات_جديد": "langchain_cli.namespaces.template.new",
    "مكتبة_ناميسباسيس_تيمبلات_سيرف": "langchain_cli.namespaces.template.serve",
    "مكتبة_ناميسباسيس_تيمبلات_قائمة": "langchain_cli.namespaces.template.list",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_بارتنير_جلب_ميجراتيونس_فور_بارتنير_باكاج": "langchain_cli.namespaces.migrate.generate.partner.get_migrations_for_partner_package",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_جريت_فرّغ_ميجراتيونس_اس_جريت": "langchain_cli.namespaces.migrate.generate.grit.dump_migrations_as_grit",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_جريت_قسّم_باكاج": "langchain_cli.namespaces.migrate.generate.grit.split_package",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_جينيريك_جينيرات_توب_ليفيل_يمبورتس": "langchain_cli.namespaces.migrate.generate.generic.generate_top_level_imports",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_جينيريك_جينيرات_راو_ميجراتيونس": "langchain_cli.namespaces.migrate.generate.generic.generate_raw_migrations",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_جينيريك_جينيرات_سيمبليفيد_ميجراتيونس": "langchain_cli.namespaces.migrate.generate.generic.generate_simplified_migrations",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_جد_سوبكلاسيس_ين_مودول": "langchain_cli.namespaces.migrate.generate.utils.find_subclasses_in_module",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_جد_يمبورتس_فروم_باكاج": "langchain_cli.namespaces.migrate.generate.utils.find_imports_from_package",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_قائمة_كلاسيس_حسب_باكاج": "langchain_cli.namespaces.migrate.generate.utils.list_classes_by_package",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_قائمة_ينيت_يمبورتس_حسب_باكاج": "langchain_cli.namespaces.migrate.generate.utils.list_init_imports_by_package",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_هل_سوبكلاس": "langchain_cli.namespaces.migrate.generate.utils.is_subclass",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_يدينتيفي_بكج_ساورك": "langchain_cli.namespaces.migrate.generate.utils.identify_pkg_source",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_يدينتيفي_كل_يمبورتس_ين_ملف": "langchain_cli.namespaces.migrate.generate.utils.identify_all_imports_in_file",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_يمبورت_يكستراكتور": "langchain_cli.namespaces.migrate.generate.utils.ImportExtractor",
    "مكتبة_ناميسباسيس_ميجرات_جينيرات_وتيلس_يمبورت_يكستراكتور_فيسيت_يمبورت_فروم": "langchain_cli.namespaces.migrate.generate.utils.ImportExtractor.visit_ImportFrom",
    "مكتبة_ناميسباسيس_ميجرات_مين_جلب_جريتدير_مسار": "langchain_cli.namespaces.migrate.main.get_gritdir_path",
    "مكتبة_ناميسباسيس_ميجرات_مين_ميجرات": "langchain_cli.namespaces.migrate.main.migrate",
    "مكتبة_ناميسباسيس_ينتيجراتيون_إنشاء_دوك": "langchain_cli.namespaces.integration.create_doc",
    "مكتبة_ناميسباسيس_ينتيجراتيون_جديد": "langchain_cli.namespaces.integration.new",
    "مكتبة_ناميسباسيس_ينتيجراتيون_ريبلاسيمينتس": "langchain_cli.namespaces.integration.Replacements",
    "مكتبة_وتيلس_باكاجيس_جلب_باكاج_روت": "langchain_cli.utils.packages.get_package_root",
    "مكتبة_وتيلس_باكاجيس_جلب_لانجسيرف_يكسبورت": "langchain_cli.utils.packages.get_langserve_export",
    "مكتبة_وتيلس_باكاجيس_لانج_سيرف_يكسبورت": "langchain_cli.utils.packages.LangServeExport",
    "مكتبة_وتيلس_بيبروجيكت_أضف_ديبيندينسيس_إلى_بيبروجيكت_تومل": "langchain_cli.utils.pyproject.add_dependencies_to_pyproject_toml",
    "مكتبة_وتيلس_بيبروجيكت_احذف_ديبيندينسيس_فروم_بيبروجيكت_تومل": "langchain_cli.utils.pyproject.remove_dependencies_from_pyproject_toml",
    "مكتبة_وتيلس_جد_ريبلاك_جد_اند_ريبلاك": "langchain_cli.utils.find_replace.find_and_replace",
    "مكتبة_وتيلس_جد_ريبلاك_ريبلاك_جلوب": "langchain_cli.utils.find_replace.replace_glob",
    "مكتبة_وتيلس_جد_ريبلاك_ريبلاك_ملف": "langchain_cli.utils.find_replace.replace_file",
    "مكتبة_وتيلس_جيت_انسخ_ريبو": "langchain_cli.utils.git.copy_repo",
    "مكتبة_وتيلس_جيت_بارس_ديبيندينسي_نص": "langchain_cli.utils.git.parse_dependency_string",
    "مكتبة_وتيلس_جيت_بارس_ديبيندينسيس": "langchain_cli.utils.git.parse_dependencies",
    "مكتبة_وتيلس_جيت_حدّث_ريبو": "langchain_cli.utils.git.update_repo",
    "مكتبة_وتيلس_جيت_ديبيندينسي_ساورك": "langchain_cli.utils.git.DependencySource",
    "مكتبة_وتيلس_جيثوب_قائمة_باكاجيس": "langchain_cli.utils.github.list_packages",
    "مكتبة_وتيلس_يفينتس_إنشاء_يفينتس": "langchain_cli.utils.events.create_events",
    "مكتبة_وتيلس_يفينتس_يفينت_قاموس": "langchain_cli.utils.events.EventDict",
}

LANGCHAIN_CLI_CONSTS = {
    "مكتبة_كونستانتس_افتراضي_GIT_REF": "langchain_cli.constants.DEFAULT_GIT_REF",
    "مكتبة_كونستانتس_افتراضي_GIT_REPO": "langchain_cli.constants.DEFAULT_GIT_REPO",
    "مكتبة_كونستانتس_افتراضي_GIT_سوبديريكتوري": "langchain_cli.constants.DEFAULT_GIT_SUBDIRECTORY",
    "مكتبة_وتيلس_جيت_افتراضي_GIT_REF": "langchain_cli.utils.git.DEFAULT_GIT_REF",
    "مكتبة_وتيلس_جيت_افتراضي_GIT_REPO": "langchain_cli.utils.git.DEFAULT_GIT_REPO",
    "مكتبة_وتيلس_جيت_افتراضي_GIT_سوبديريكتوري": "langchain_cli.utils.git.DEFAULT_GIT_SUBDIRECTORY",
    "مكتبة_وتيلس_يفينتس_WRITE_KEY": "langchain_cli.utils.events.WRITE_KEY",
}

IMPORT_MODULES = ['langchain_cli', 'langchain_cli.cli', 'langchain_cli.constants', 'langchain_cli.dev_scripts', 'langchain_cli.namespaces.app', 'langchain_cli.namespaces.integration', 'langchain_cli.namespaces.migrate.generate.generic', 'langchain_cli.namespaces.migrate.generate.grit', 'langchain_cli.namespaces.migrate.generate.partner', 'langchain_cli.namespaces.migrate.generate.utils', 'langchain_cli.namespaces.migrate.main', 'langchain_cli.namespaces.template', 'langchain_cli.utils.events', 'langchain_cli.utils.find_replace', 'langchain_cli.utils.git', 'langchain_cli.utils.github', 'langchain_cli.utils.packages', 'langchain_cli.utils.pyproject']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_CLI_HELP = [
    "# langchain_cli - مكتبة langchain_cli للغة APL",
]

_LANGCHAIN_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_CLI_CONSTS:
        return LANGCHAIN_CLI_CONSTS[word]
    if word in LANGCHAIN_CLI_FUNCS:
        return LANGCHAIN_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_CLI_TOKEN.sub(_langchain_cli_replace, text)
