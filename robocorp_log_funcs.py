"""مولّد تلقائياً — مكتبة robocorp_log لـ APL.

مكتبة robocorp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية robocorp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROBOCORP_LOG_FUNCS = {
    "روبوكورب_سجل_I_ريداكت_كونفيجوراتيون": "robocorp.log.IRedactConfiguration",
    "روبوكورب_سجل_I_كونتيكست_ماناجير": "robocorp.log.IContextManager",
    "روبوكورب_سجل_أضف_سجل_اوتبوت": "robocorp.log.add_log_output",
    "روبوكورب_سجل_أضف_سينسيتيف_فاريابل_اسم": "robocorp.log.add_sensitive_variable_name",
    "روبوكورب_سجل_أضف_سينسيتيف_فاريابل_اسم_باتيرن": "robocorp.log.add_sensitive_variable_name_pattern",
    "روبوكورب_سجل_أضف_ين_ميموري_سجل_اوتبوت": "robocorp.log.add_in_memory_log_output",
    "روبوكورب_سجل_أغلق_سجل_اوتبوتس": "robocorp.log.close_log_outputs",
    "روبوكورب_سجل_استثناء": "robocorp.log.exception",
    "روبوكورب_سجل_بدء_تاسك": "robocorp.log.start_task",
    "روبوكورب_سجل_بدء_شغّل": "robocorp.log.start_run",
    "روبوكورب_سجل_بروتوكولس_I_اقرأ_أسطر": "robocorp.log.protocols.IReadLines",
    "روبوكورب_سجل_بروتوكولس_I_اقرأ_أسطر_ريدلينيس": "robocorp.log.protocols.IReadLines.readlines",
    "روبوكورب_سجل_بروتوكولس_I_كونتيكست_خطأ_ريبورت": "robocorp.log.protocols.IContextErrorReport",
    "روبوكورب_سجل_بروتوكولس_I_كونتيكست_خطأ_ريبورت_شو_خطأ": "robocorp.log.protocols.IContextErrorReport.show_error",
    "روبوكورب_سجل_بروتوكولس_ستاتوس": "robocorp.log.protocols.Status",
    "روبوكورب_سجل_بروسيس_سنابشوت": "robocorp.log.process_snapshot",
    "روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_بيبروجيكت_تومل": "robocorp.log.pyproject_config.read_pyproject_toml",
    "روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_روبوكورب_اوتو_سجل_إعداد": "robocorp.log.pyproject_config.read_robocorp_auto_log_config",
    "روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_سيكتيون_فروم_تومل": "robocorp.log.pyproject_config.read_section_from_toml",
    "روبوكورب_سجل_بيبروجيكت_إعداد_بي_بروجيكت_معلومات": "robocorp.log.pyproject_config.PyProjectInfo",
    "روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_تدفق": "robocorp.log.iter_decoded_log_format_from_stream",
    "روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_سجل_هتمل": "robocorp.log.iter_decoded_log_format_from_log_html",
    "روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_سجل_هتمل_كونتينتس": "robocorp.log.iter_decoded_log_format_from_log_html_contents",
    "روبوكورب_سجل_ديبوج": "robocorp.log.debug",
    "روبوكورب_سجل_ريديريكت_سيتوب_ستداوت_تسجيل": "robocorp.log.redirect.setup_stdout_logging",
    "روبوكورب_سجل_سوبريس": "robocorp.log.suppress",
    "روبوكورب_سجل_سوبريس_فاريابليس": "robocorp.log.suppress_variables",
    "روبوكورب_سجل_سوبريس_ميثودس": "robocorp.log.suppress_methods",
    "روبوكورب_سجل_سيتوب_اوتو_تسجيل": "robocorp.log.setup_auto_logging",
    "روبوكورب_سجل_سيتوب_سجل": "robocorp.log.setup_log",
    "روبوكورب_سجل_صفّي_سجل_ليفيل": "robocorp.log.FilterLogLevel",
    "روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_تدفق": "robocorp.log.verify_log_messages_from_stream",
    "روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_ديكوديد_نص": "robocorp.log.verify_log_messages_from_decoded_str",
    "روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_سجل_هتمل": "robocorp.log.verify_log_messages_from_log_html",
    "روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_ميساجيس_مكرر": "robocorp.log.verify_log_messages_from_messages_iterator",
    "روبوكورب_سجل_كريتيكال": "robocorp.log.critical",
    "روبوكورب_سجل_كونسول_ضبط_كولور": "robocorp.log.console.set_color",
    "روبوكورب_سجل_كونسول_ضبط_نمط": "robocorp.log.console.set_mode",
    "روبوكورب_سجل_كونسول_ميساج": "robocorp.log.console_message",
    "روبوكورب_سجل_كونسول_ميساج_كيند": "robocorp.log.ConsoleMessageKind",
    "روبوكورب_سجل_معلومات": "robocorp.log.info",
    "روبوكورب_سجل_نهاية_تاسك": "robocorp.log.end_task",
    "روبوكورب_سجل_نهاية_شغّل": "robocorp.log.end_run",
    "روبوكورب_سجل_هتمل": "robocorp.log.html",
    "روبوكورب_سجل_هل_سينسيتيف_فاريابل_اسم": "robocorp.log.is_sensitive_variable_name",
    "روبوكورب_سجل_هيد_سترينجس_إعداد": "robocorp.log.hide_strings_config",
    "روبوكورب_سجل_هيد_فروم_اوتبوت": "robocorp.log.hide_from_output",
    "روبوكورب_سجل_وارن": "robocorp.log.warn",
}

ROBOCORP_LOG_CONSTS = {
    "روبوكورب_سجل_بروتوكولس_ستاتوس_DEBUG": "robocorp.log.protocols.Status.DEBUG",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_ERROR": "robocorp.log.protocols.Status.ERROR",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_FAIL": "robocorp.log.protocols.Status.FAIL",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_INFO": "robocorp.log.protocols.Status.INFO",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_NOT_RUN": "robocorp.log.protocols.Status.NOT_RUN",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_PASS": "robocorp.log.protocols.Status.PASS",
    "روبوكورب_سجل_بروتوكولس_ستاتوس_WARN": "robocorp.log.protocols.Status.WARN",
    "روبوكورب_سجل_كونسول_COLOR_BLACK": "robocorp.log.console.COLOR_BLACK",
    "روبوكورب_سجل_كونسول_COLOR_BLUE": "robocorp.log.console.COLOR_BLUE",
    "روبوكورب_سجل_كونسول_COLOR_CYAN": "robocorp.log.console.COLOR_CYAN",
    "روبوكورب_سجل_كونسول_COLOR_GREEN": "robocorp.log.console.COLOR_GREEN",
    "روبوكورب_سجل_كونسول_COLOR_RED": "robocorp.log.console.COLOR_RED",
    "روبوكورب_سجل_كونسول_COLOR_WHITE": "robocorp.log.console.COLOR_WHITE",
    "روبوكورب_سجل_كونسول_COLOR_ماجينتا": "robocorp.log.console.COLOR_MAGENTA",
    "روبوكورب_سجل_كونسول_COLOR_يلو": "robocorp.log.console.COLOR_YELLOW",
    "روبوكورب_سجل_كونسول_ميساج_كيند_ERROR": "robocorp.log.ConsoleMessageKind.ERROR",
    "روبوكورب_سجل_كونسول_ميساج_كيند_TASK_NAME": "robocorp.log.ConsoleMessageKind.TASK_NAME",
    "روبوكورب_سجل_كونسول_ميساج_كيند_تراسيباك": "robocorp.log.ConsoleMessageKind.TRACEBACK",
    "روبوكورب_سجل_كونسول_ميساج_كيند_ريجولار": "robocorp.log.ConsoleMessageKind.REGULAR",
    "روبوكورب_سجل_كونسول_ميساج_كيند_ستداوت": "robocorp.log.ConsoleMessageKind.STDOUT",
    "روبوكورب_سجل_كونسول_ميساج_كيند_ستدير": "robocorp.log.ConsoleMessageKind.STDERR",
    "روبوكورب_سجل_كونسول_ميساج_كيند_يمبورتانت": "robocorp.log.ConsoleMessageKind.IMPORTANT",
}

IMPORT_MODULES = ['robocorp', 'robocorp.log', 'robocorp.log.console', 'robocorp.log.protocols', 'robocorp.log.pyproject_config', 'robocorp.log.redirect']
IMPORT_CHECK = r"(?<![\w.])(?:robocorp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROBOCORP_LOG_HELP = [
    "# robocorp_log - مكتبة robocorp للغة APL",
]

_ROBOCORP_LOG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _robocorp_log_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROBOCORP_LOG_CONSTS:
        return ROBOCORP_LOG_CONSTS[word]
    if word in ROBOCORP_LOG_FUNCS:
        return ROBOCORP_LOG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROBOCORP_LOG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROBOCORP_LOG_TOKEN.sub(_robocorp_log_replace, text)
