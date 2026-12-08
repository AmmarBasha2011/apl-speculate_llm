"""مولّد تلقائياً — مكتبة speculate_llm لـ APL.

مكتبة speculate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية speculate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPECULATE_LLM_FUNCS = {
    "سبيكولات_بروفيديرس_ولاما_بروفيدير_ولاما_بروفيدير": "speculate.providers.ollama_provider.OllamaProvider",
    "سبيكولات_بروفيديرس_ولاما_بروفيدير_ولاما_بروفيدير_جينيرات": "speculate.providers.ollama_provider.OllamaProvider.generate",
    "سبيكولات_كلي_مين": "speculate.cli.main",
    "سبيكولات_كور_برينت_سوماري": "speculate.core.print_summary",
    "سبيكولات_كور_سيناريو": "speculate.core.Scenario",
    "سبيكولات_كور_سيناريو_برومبت": "speculate.core.Scenario.prompt",
    "سبيكولات_كور_سيناريو_جيفين": "speculate.core.Scenario.given",
    "سبيكولات_كور_سيناريو_راندوميز_سيد": "speculate.core.Scenario.randomize_seed",
    "سبيكولات_كور_سيناريو_رونس": "speculate.core.Scenario.runs",
    "سبيكولات_كور_سيناريو_ريكوير_اكوراسي": "speculate.core.Scenario.require_accuracy",
    "سبيكولات_كور_سيناريو_سيد": "speculate.core.Scenario.seed",
    "سبيكولات_كور_سيناريو_شغّل": "speculate.core.Scenario.run",
    "سبيكولات_كور_سيناريو_ضبط_سيستيم_برومبت": "speculate.core.Scenario.set_system_prompt",
    "سبيكولات_كور_سيناريو_فرّغ_راو": "speculate.core.Scenario.dump_raw",
    "سبيكولات_كور_سيناريو_مولتي_شوت": "speculate.core.Scenario.multi_shot",
    "سبيكولات_كور_سيناريو_وهين": "speculate.core.Scenario.when",
    "سبيكولات_كور_سيناريو_يكسبيكت_ريجيكس": "speculate.core.Scenario.expect_regex",
    "سبيكولات_كور_سيناريو_يكسبيكت_ستشيما": "speculate.core.Scenario.expect_schema",
    "سبيكولات_كور_سيناريو_يكسبيكت_نوت_يحتوي": "speculate.core.Scenario.expect_not_contains",
    "سبيكولات_كور_سيناريو_يكسبيكت_نوت_يكوال": "speculate.core.Scenario.expect_not_equal",
    "سبيكولات_كور_سيناريو_يكسبيكت_يحتوي": "speculate.core.Scenario.expect_contains",
    "سبيكولات_كور_سيناريو_يكسبيكت_يكساكت": "speculate.core.Scenario.expect_exact",
}

SPECULATE_LLM_CONSTS = {
    "سبيكولات_كور_RAW_DUMP_DIR": "speculate.core.RAW_DUMP_DIR",
    "سبيكولات_كور_RAW_DUMP_MODE": "speculate.core.RAW_DUMP_MODE",
    "سبيكولات_كور_افتراضي_RUNS": "speculate.core.DEFAULT_RUNS",
}

IMPORT_MODULES = ['speculate', 'speculate.cli', 'speculate.core', 'speculate.providers.ollama_provider']
IMPORT_CHECK = r"(?<![\w.])(?:speculate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPECULATE_LLM_HELP = [
    "# speculate_llm - مكتبة speculate للغة APL",
]

_SPECULATE_LLM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _speculate_llm_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPECULATE_LLM_CONSTS:
        return SPECULATE_LLM_CONSTS[word]
    if word in SPECULATE_LLM_FUNCS:
        return SPECULATE_LLM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPECULATE_LLM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPECULATE_LLM_TOKEN.sub(_speculate_llm_replace, text)
