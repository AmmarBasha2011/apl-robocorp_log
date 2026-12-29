Last updated: 2026-12-07

# مكتبة robocorp_log للغة APL

مكتبة robocorp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `robocorp`.

## التثبيت

```
عمار مكتبة تحميل robocorp_log
```

أو من داخل مشروعك:

```apl
استورد robocorp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `robocorp`، فلازم تكون متسطبة:

```
pip install robocorp-log
```

## الكلمات اللي بتضيفها

**70 عنصراً عربياً** (الدوال: 48، الثوابت: 22).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روبوكورب_سجل_I_ريداكت_كونفيجوراتيون` | `robocorp.log.IRedactConfiguration` | دالة |
| `روبوكورب_سجل_I_كونتيكست_ماناجير` | `robocorp.log.IContextManager` | دالة |
| `روبوكورب_سجل_أضف_سجل_اوتبوت` | `robocorp.log.add_log_output` | دالة |
| `روبوكورب_سجل_أضف_سينسيتيف_فاريابل_اسم` | `robocorp.log.add_sensitive_variable_name` | دالة |
| `روبوكورب_سجل_أضف_سينسيتيف_فاريابل_اسم_باتيرن` | `robocorp.log.add_sensitive_variable_name_pattern` | دالة |
| `روبوكورب_سجل_أضف_ين_ميموري_سجل_اوتبوت` | `robocorp.log.add_in_memory_log_output` | دالة |
| `روبوكورب_سجل_أغلق_سجل_اوتبوتس` | `robocorp.log.close_log_outputs` | دالة |
| `روبوكورب_سجل_استثناء` | `robocorp.log.exception` | دالة |
| `روبوكورب_سجل_بدء_تاسك` | `robocorp.log.start_task` | دالة |
| `روبوكورب_سجل_بدء_شغّل` | `robocorp.log.start_run` | دالة |
| `روبوكورب_سجل_بروتوكولس_I_اقرأ_أسطر` | `robocorp.log.protocols.IReadLines` | دالة |
| `روبوكورب_سجل_بروتوكولس_I_اقرأ_أسطر_ريدلينيس` | `robocorp.log.protocols.IReadLines.readlines` | دالة |
| `روبوكورب_سجل_بروتوكولس_I_كونتيكست_خطأ_ريبورت` | `robocorp.log.protocols.IContextErrorReport` | دالة |
| `روبوكورب_سجل_بروتوكولس_I_كونتيكست_خطأ_ريبورت_شو_خطأ` | `robocorp.log.protocols.IContextErrorReport.show_error` | دالة |
| `روبوكورب_سجل_بروتوكولس_ستاتوس` | `robocorp.log.protocols.Status` | دالة |
| `روبوكورب_سجل_بروسيس_سنابشوت` | `robocorp.log.process_snapshot` | دالة |
| `روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_بيبروجيكت_تومل` | `robocorp.log.pyproject_config.read_pyproject_toml` | دالة |
| `روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_روبوكورب_اوتو_سجل_إعداد` | `robocorp.log.pyproject_config.read_robocorp_auto_log_config` | دالة |
| `روبوكورب_سجل_بيبروجيكت_إعداد_اقرأ_سيكتيون_فروم_تومل` | `robocorp.log.pyproject_config.read_section_from_toml` | دالة |
| `روبوكورب_سجل_بيبروجيكت_إعداد_بي_بروجيكت_معلومات` | `robocorp.log.pyproject_config.PyProjectInfo` | دالة |
| `روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_تدفق` | `robocorp.log.iter_decoded_log_format_from_stream` | دالة |
| `روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_سجل_هتمل` | `robocorp.log.iter_decoded_log_format_from_log_html` | دالة |
| `روبوكورب_سجل_تكرار_ديكوديد_سجل_فورمات_فروم_سجل_هتمل_كونتينتس` | `robocorp.log.iter_decoded_log_format_from_log_html_contents` | دالة |
| `روبوكورب_سجل_ديبوج` | `robocorp.log.debug` | دالة |
| `روبوكورب_سجل_ريديريكت_سيتوب_ستداوت_تسجيل` | `robocorp.log.redirect.setup_stdout_logging` | دالة |
| `روبوكورب_سجل_سوبريس` | `robocorp.log.suppress` | دالة |
| `روبوكورب_سجل_سوبريس_فاريابليس` | `robocorp.log.suppress_variables` | دالة |
| `روبوكورب_سجل_سوبريس_ميثودس` | `robocorp.log.suppress_methods` | دالة |
| `روبوكورب_سجل_سيتوب_اوتو_تسجيل` | `robocorp.log.setup_auto_logging` | دالة |
| `روبوكورب_سجل_سيتوب_سجل` | `robocorp.log.setup_log` | دالة |
| `روبوكورب_سجل_صفّي_سجل_ليفيل` | `robocorp.log.FilterLogLevel` | دالة |
| `روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_تدفق` | `robocorp.log.verify_log_messages_from_stream` | دالة |
| `روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_ديكوديد_نص` | `robocorp.log.verify_log_messages_from_decoded_str` | دالة |
| `روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_سجل_هتمل` | `robocorp.log.verify_log_messages_from_log_html` | دالة |
| `روبوكورب_سجل_فيريفي_سجل_ميساجيس_فروم_ميساجيس_مكرر` | `robocorp.log.verify_log_messages_from_messages_iterator` | دالة |
| `روبوكورب_سجل_كريتيكال` | `robocorp.log.critical` | دالة |
| `روبوكورب_سجل_كونسول_ضبط_كولور` | `robocorp.log.console.set_color` | دالة |
| `روبوكورب_سجل_كونسول_ضبط_نمط` | `robocorp.log.console.set_mode` | دالة |
| `روبوكورب_سجل_كونسول_ميساج` | `robocorp.log.console_message` | دالة |
| `روبوكورب_سجل_كونسول_ميساج_كيند` | `robocorp.log.ConsoleMessageKind` | دالة |
| `روبوكورب_سجل_معلومات` | `robocorp.log.info` | دالة |
| `روبوكورب_سجل_نهاية_تاسك` | `robocorp.log.end_task` | دالة |
| `روبوكورب_سجل_نهاية_شغّل` | `robocorp.log.end_run` | دالة |
| `روبوكورب_سجل_هتمل` | `robocorp.log.html` | دالة |
| `روبوكورب_سجل_هل_سينسيتيف_فاريابل_اسم` | `robocorp.log.is_sensitive_variable_name` | دالة |
| `روبوكورب_سجل_هيد_سترينجس_إعداد` | `robocorp.log.hide_strings_config` | دالة |
| `روبوكورب_سجل_هيد_فروم_اوتبوت` | `robocorp.log.hide_from_output` | دالة |
| `روبوكورب_سجل_وارن` | `robocorp.log.warn` | دالة |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_DEBUG` | `robocorp.log.protocols.Status.DEBUG` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_ERROR` | `robocorp.log.protocols.Status.ERROR` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_FAIL` | `robocorp.log.protocols.Status.FAIL` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_INFO` | `robocorp.log.protocols.Status.INFO` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_NOT_RUN` | `robocorp.log.protocols.Status.NOT_RUN` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_PASS` | `robocorp.log.protocols.Status.PASS` | ثابت |
| `روبوكورب_سجل_بروتوكولس_ستاتوس_WARN` | `robocorp.log.protocols.Status.WARN` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_BLACK` | `robocorp.log.console.COLOR_BLACK` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_BLUE` | `robocorp.log.console.COLOR_BLUE` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_CYAN` | `robocorp.log.console.COLOR_CYAN` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_GREEN` | `robocorp.log.console.COLOR_GREEN` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_RED` | `robocorp.log.console.COLOR_RED` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_WHITE` | `robocorp.log.console.COLOR_WHITE` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_ماجينتا` | `robocorp.log.console.COLOR_MAGENTA` | ثابت |
| `روبوكورب_سجل_كونسول_COLOR_يلو` | `robocorp.log.console.COLOR_YELLOW` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_ERROR` | `robocorp.log.ConsoleMessageKind.ERROR` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_TASK_NAME` | `robocorp.log.ConsoleMessageKind.TASK_NAME` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_تراسيباك` | `robocorp.log.ConsoleMessageKind.TRACEBACK` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_ريجولار` | `robocorp.log.ConsoleMessageKind.REGULAR` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_ستداوت` | `robocorp.log.ConsoleMessageKind.STDOUT` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_ستدير` | `robocorp.log.ConsoleMessageKind.STDERR` | ثابت |
| `روبوكورب_سجل_كونسول_ميساج_كيند_يمبورتانت` | `robocorp.log.ConsoleMessageKind.IMPORTANT` | ثابت |
