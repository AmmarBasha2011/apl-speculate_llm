# مكتبة speculate_llm للغة APL

مكتبة speculate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `speculate`.

## التثبيت

```
عمار مكتبة تحميل speculate_llm
```

أو من داخل مشروعك:

```apl
استورد speculate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `speculate`، فلازم تكون متسطبة:

```
pip install speculate-llm
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 22، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيكولات_بروفيديرس_ولاما_بروفيدير_ولاما_بروفيدير` | `speculate.providers.ollama_provider.OllamaProvider` | دالة |
| `سبيكولات_بروفيديرس_ولاما_بروفيدير_ولاما_بروفيدير_جينيرات` | `speculate.providers.ollama_provider.OllamaProvider.generate` | دالة |
| `سبيكولات_كلي_مين` | `speculate.cli.main` | دالة |
| `سبيكولات_كور_برينت_سوماري` | `speculate.core.print_summary` | دالة |
| `سبيكولات_كور_سيناريو` | `speculate.core.Scenario` | دالة |
| `سبيكولات_كور_سيناريو_برومبت` | `speculate.core.Scenario.prompt` | دالة |
| `سبيكولات_كور_سيناريو_جيفين` | `speculate.core.Scenario.given` | دالة |
| `سبيكولات_كور_سيناريو_راندوميز_سيد` | `speculate.core.Scenario.randomize_seed` | دالة |
| `سبيكولات_كور_سيناريو_رونس` | `speculate.core.Scenario.runs` | دالة |
| `سبيكولات_كور_سيناريو_ريكوير_اكوراسي` | `speculate.core.Scenario.require_accuracy` | دالة |
| `سبيكولات_كور_سيناريو_سيد` | `speculate.core.Scenario.seed` | دالة |
| `سبيكولات_كور_سيناريو_شغّل` | `speculate.core.Scenario.run` | دالة |
| `سبيكولات_كور_سيناريو_ضبط_سيستيم_برومبت` | `speculate.core.Scenario.set_system_prompt` | دالة |
| `سبيكولات_كور_سيناريو_فرّغ_راو` | `speculate.core.Scenario.dump_raw` | دالة |
| `سبيكولات_كور_سيناريو_مولتي_شوت` | `speculate.core.Scenario.multi_shot` | دالة |
| `سبيكولات_كور_سيناريو_وهين` | `speculate.core.Scenario.when` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_ريجيكس` | `speculate.core.Scenario.expect_regex` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_ستشيما` | `speculate.core.Scenario.expect_schema` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_نوت_يحتوي` | `speculate.core.Scenario.expect_not_contains` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_نوت_يكوال` | `speculate.core.Scenario.expect_not_equal` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_يحتوي` | `speculate.core.Scenario.expect_contains` | دالة |
| `سبيكولات_كور_سيناريو_يكسبيكت_يكساكت` | `speculate.core.Scenario.expect_exact` | دالة |
| `سبيكولات_كور_RAW_DUMP_DIR` | `speculate.core.RAW_DUMP_DIR` | ثابت |
| `سبيكولات_كور_RAW_DUMP_MODE` | `speculate.core.RAW_DUMP_MODE` | ثابت |
| `سبيكولات_كور_افتراضي_RUNS` | `speculate.core.DEFAULT_RUNS` | ثابت |
