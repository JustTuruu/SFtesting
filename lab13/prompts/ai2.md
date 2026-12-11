# AI 2 — Claude Haiku 5.5 (Anthropic)

- **Загвар:** Claude Haiku 5.5 (`claude-haiku-5-5`)
- **Огноо:** 2026-12-10
- **Өгсөн файл:** зөвхөн `calc.py` (толгойн docstring = спецификаци). Тестийг AI өөрөө ажиллуулаагүй.
- **Үр дүн:** [`tests_ai2/test_calc_ai2.py`](../tests_ai2/test_calc_ai2.py)

## Prompt 1 — анхны багц

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла. Спецификаци нь docstring-д бий.

(AI 1-ээс ялгаатай нь «хүлээгдэх утгыг спецификациас ав» гэсэн нэмэлт заавар өгөөгүй.)

Эхний ажиллуулалт: [`results/ai2-first-run.txt`](../results/ai2-first-run.txt) — 70 тест, **2 failed, 68 passed**.

## Prompt 2 — хэмжүүрээр давталт (давталт 1)

Хамралт аль хэдийн Line 100% / Branch 100% ([`results/cov-ai2-before.json`](../results/cov-ai2-before.json)) тул AI 1-ийн адил mutmut-ын амьд мутантуудын жагсаалтыг ижил агуулгаар өгсөн:

> Энэ багц calc.py дээр 100% хамралттай ч mutmut-ын доорх мутантууд амьд үлдсэн (diff-үүд хавсаргав). Спецификацийн дагуу эдгээрийг алах нэмэлт тест бич. Мутант спецификацийн хувьд ялгагдахгүй (equivalent) бол яагаад гэдгийг тайлбарла, тест бичих хэрэггүй.

Үр дүн: `test_total_score_lab_just_above_spec_max_raises` (лаб 51, 60, 100), `test_total_score_lab_spec_max_is_valid` (лаб 40) нэмсэн.

## Prompt 3 — нэмэлт туршилт: спецификацигүй

Docstring-ийг бүхэлд нь хассан, лабын алдааны мессежийг «Лаб 0-40 хооронд» → «Лаб буруу» болгосон `calc.py`-ийн хуулбарыг өгч (мессеж өөрөө спецификацийн сэжүүр тул) Prompt 1-ийн эхний өгүүлбэрийг «Спецификаци нь docstring-д бий» хэсэггүйгээр өгсөн:

> Энэ Python модульд орчин үеийн pytest тестүүд бич: зааг утгууд, алдааны замууд, parametrize ашигла.

Үр дүн: [`tests_ai2_nospec/test_calc_nospec.py`](../tests_ai2_nospec/test_calc_nospec.py).
