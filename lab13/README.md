# Лаборатори №13 — Автомат тест үүсгэлт: Pynguin, Hypothesis, LLM

**Хичээл:** F.CSA313 — Программ хангамжийн чанарын баталгаа ба тест (2026)
**Оюутан:** О.Төрболд
**Оюутны код:** B232270090

```console
$ python3 --version
Python 3.12.10
$ pip freeze | grep -iE "pynguin|hypothesis|pytest|mutmut"
hypothesis==6.170.36
mutmut==3.10.0
pynguin==0.48.0
pytest==8.4.2
pytest-cov==7.1.0
```

Орчин: macOS 26.6.2, venv. Starter-ийг (`calc.py`, `requirements.txt`, `pyproject.toml`, `covpct.py`, `.gitignore`) өөрчлөлтгүйгээр «Лаб13 Starter» commit-д оруулсан; `.gitignore`-д зөвхөн `pynguin-report/` мөр нэмсэн. `calc.py` лабын турш өөрчлөгдөөгүй:

```bash
git diff $(git log --format=%h --grep="Лаб13 Starter" -1) HEAD -- calc.py   # хоосон
```

```bash
python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt
python3 -c "import calc; print(calc.letter_grade(95))"   # A
pytest                                                   # бүх багц: ногоон + xfailed
```

## Хэсэг A — Pynguin (хайлтад суурилсан)

```bash
export PYNGUIN_DANGER_AWARE=1
pynguin --project-path . --module-name calc \
  --output-path tests_pynguin --maximum-search-time 60 2>&1 | tee results/pynguin-run.txt
pytest tests_pynguin --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-pynguin.json 2>&1 | tee results/pytest-pynguin.txt
python covpct.py results/cov-pynguin.json
```

[`results/pytest-pynguin.txt`](results/pytest-pynguin.txt): **28 passed**, `calc.py 39 stmts 1 miss, 30 branch 1 partial, Missing: 51`.

```
results/cov-pynguin.json: Line 38/39 = 97.4%  Branch 29/30 = 96.7%
```

Хамрагдаагүй ганц мөр нь 51 (`scholarship`-ийн `return 100`): 60 секундын хайлтад `gpa_val >= 3.8` **ба** `credits >= 15` **ба** зөрчилгүй гэсэн нөхцөлийг нэгэн зэрэг хангах оролт олдоогүй (`test_27`: `scholarship(3.8, True, None)` — gpa хангасан ч `credits=True`=1). Pynguin санамсаргүй хайлт хийдэг тул дахин ажиллуулахад тоо өөр гарна; дээрх тоо `results/`-ийн файлтай таарна.

**Үүссэн тестүүдийн ажиглалт** ([`tests_pynguin/test_calc.py`](tests_pynguin/test_calc.py)):

```python
def test_22():
    var_7 = True
    var_49 = calc_.total_score(att=var_7, lab=var_7, quiz1=var_7, quiz2=var_7, exam=var_7)
    assert var_49 == 5
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=var_7, quiz1=var_49, quiz2=3.0, exam=225)

def test_0():
    var_7 = calc_.gpa(scores=[3, 0, 3.0])
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)

def test_8():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_58, credits=[], has_violation=b"\x01\xaf...")
```

- Assertion-ууд **regression маягийн**: `assert var_49 == 5` нь «спецификаци 5 гэж заасан» биш, «өнөөдөр код 5 буцаасан» гэсэн тэмдэглэл. Pynguin кодыг ажиллуулаад гарсан утгыг л хадгалдаг.
- Оролтууд нь хүн бичихгүй утгууд: `True` (=1) таван оноо болж нийлсэн, `credits=4984.13`, `has_violation=None`/`b"..."`/`[]` (falsy/truthy утга bool-ын оронд). `test_8`-ын хоёр дахь дуудалт `ValueError` өгсөн нь `gpa_val=70 > 4`-өөс болсон — `credits=[]` огт хамаагүй, гэвч тест үүнийг хэлдэггүй.
- Нэр нь `test_0…test_27`, хувьсагч нь `var_58` — тест юуг шалгаж байгаагаа хэлдэггүй, нэг тест хамааралгүй хоёр функцийг (`gpa` + `total_score`) дуудна. Хүний тест нэрээрээ спецификацийн нэг дүрмийг илэрхийлж, нэг зүйлийг шалгадаг. `test_0`, `test_5`, `test_6`, `test_18` ижил `gpa([3, 0, 3.0])`-аар эхэлдэг — давхардал их.

**`xfail(strict=True)`-ийн тухай.** Энэ ажиллуулалтад Pynguin `xfail` тест үүсгээгүй (28 бүгд passed). Pynguin нь хайлтын явцад `ValueError`-аас **өөр** exception гарсан дуудлагыг (жишээ нь `letter_grade(score=float)` — `float` төрөл өөрөө дамжуулагдвал `float < 0` харьцуулалт `TypeError` өгнө) «гэнэтийн exception» гэж үздэг ч зөв эсэхийг мэдэхгүй тул `@pytest.mark.xfail(strict=True)` тавьж «одоо ингэж унадаг» гэж тэмдэглэдэг. Энэ нь алдаа олсон гэсэн үг биш: спецификацид төрлийн шалгалт байхгүй, буруу төрлийн оролтод `TypeError` гарах нь хэвийн. Харин `ValueError`-ыг `pytest.raises(ValueError)` (дээрх `test_22`, `test_8`) гэж энгийн тест болгодог — энэ нь кодонд тодорхой `raise` байгаа тул «хүлээгдсэн» гэж үздэгтэй холбоотой.

**Pynguin нуугдсан алдааг олсон уу? — Үгүй.** Нуугдсан алдаа нь `total_score` лабыг спецификацийн 0–40 биш **0–50** гэж шалгадаг явдал (`if lab < 0 or lab > 50`). Pynguin-ий тестүүдэд лаб 41–50 утгатай дуудалт алга (`lab=435` — 50-аас дээш тул `ValueError` зөв), байсан ч `total_score(0, 45, 0, 0, 0) == 45` гэж одоогийн буруу зан төлөвийг «зөв» болгож түгжих байсан — Pynguin спецификаци уншдаггүй, «буруу» гэж хэлэх oracle-гүй. Хамралт 97% байгаа нь кодын бараг бүх мөр, салаа ажилласныг л хэлнэ; гаралт зөв эсэхийг шалгаагүй тул алдааг олох баталгаа биш.

## Хэсэг B — Hypothesis (шинж чанарт суурилсан)

[`tests_hypothesis/test_properties.py`](tests_hypothesis/test_properties.py) — **15 шинж чанар (13b-г B2-т нэмсэн), 6 өөр төрөл**:

| #   | Тест                                              | Функц        | Төрөл                       |
| --- | ------------------------------------------------- | ------------ | --------------------------- |
| 1   | `test_letter_grade_in_valid_set`                  | letter_grade | гаралтын олонлог            |
| 2   | `test_letter_grade_out_of_range_raises`           | letter_grade | алдааны гэрээ               |
| 3   | `test_letter_grade_monotonic`                     | letter_grade | монотон                     |
| 4   | `test_gpa_in_range`                               | gpa          | муж / инвариант             |
| 5   | `test_gpa_metamorphic_reverse_and_duplicate`      | gpa          | метаморф                    |
| 6   | `test_gpa_empty_raises`                           | gpa          | алдааны гэрээ               |
| 7   | `test_scholarship_in_valid_set`                   | scholarship  | гаралтын олонлог            |
| 8   | `test_scholarship_monotonic`                      | scholarship  | монотон                     |
| 9   | `test_scholarship_invalid_gpa_raises`             | scholarship  | алдааны гэрээ               |
| 10  | `test_scholarship_negative_credits_raises`        | scholarship  | алдааны гэрээ               |
| 11  | `test_total_score_valid_is_sum_within_0_100`      | total_score  | oracle (нийлбэр) + инвариант |
| 12  | `test_total_score_metamorphic_plus_one`           | total_score  | метаморф                    |
| 13  | `test_total_score_each_field_out_of_range_raises` | total_score  | алдааны гэрээ, талбар бүрд  |
| 13b | `test_total_score_non_lab_field_out_of_range_raises` | total_score | алдааны гэрээ, лабаас бусад |
| 14  | `test_total_score_never_exceeds_100`              | total_score  | муж / инвариант             |

**Талбар бүрийн алдааны гэрээ (тест 13).** `one_field_out_of_range()` стратеги эхлээд таван талбарыг бүгдийг спецификацийн мужид үүсгэнэ, дараа нь **нэг** талбарыг сонгож мужаас гадуурх утгаар солино: доод талд `−(хязгаар+20) … −1`, дээд талд `хязгаар+1 … хязгаар+20` (лабын хувьд 41…60). Ингэснээр «бусад нь хүчинтэй» нөхцөл үргэлж хангагдаж, 5 талбар × 2 тал = 10 зааг тус бүр жишээ бүрт ~1/10 магадлалтай шалгагдана. Тест 14 бол харьцуулалтад зориулж үлдээсэн «зөвхөн 0–100» гэсэн сул шинж.

```bash
pytest tests_hypothesis 2>&1 | tee results/hypothesis-bug.txt
```

[`results/hypothesis-bug.txt`](results/hypothesis-bug.txt): **1 failed, 13 passed** — сөрөг жишээ:

```
E       Failed: DID NOT RAISE <class 'ValueError'>
E       Failing test case: test_total_score_each_field_out_of_range_raises(
E           # The test always failed when commented parts were varied together.
E           args={
E               'att': 0,  # or any other generated value
E               'lab': 41,  # or any other generated value
E               'quiz1': 0,  # or any other generated value
E               'quiz2': 0,  # or any other generated value
E               'exam': 0,  # or any other generated value
E           },
E       )
E       Explanation:
E           These lines were always and only run by failing test cases:
E               .../lab13/calc.py:66
```

Hypothesis олсон жишээг **хамгийн жижиг** болгож хумисан (shrinking): бусад бүх оноо 0, лаб нь спецификацийн дээд хязгаараас (40) яг нэгээр илүү **41**. Спецификацид «лаб 0-40, гадуур бол ValueError» гэсэн боловч `total_score(0, 41, 0, 0, 0)` алдаа шидэлгүй 41 буцаадаг — код `lab > 40` биш `lab > 50` гэж шалгадаг (`calc.py:62`). Үүний дагуу `total_score(10, 50, 10, 10, 30) = 110` болж «буцаах утга ҮРГЭЛЖ 0-100» гэсэн заалтыг ч зөрчдөг. «Explanation» хэсэг `calc.py:66`-г (шалгалтын шалгалт) заасан: тест 13-т бүх оролт хүчингүй тул зөвхөн алдаатай жишээ л 66-р мөрийн шалгалтыг давж `return` (68) хүрдэг — өөрөөр хэлбэл хүчингүй лаб бүх шалгалтыг нэвтэрсэн. Сонирхолтой нь тест 14 (зөвхөн 0–100) мөн ижил алдаанаас болж зөрчигдөх ёстой ч ногоон гарсан: нийлбэр 100-г давахын тулд лаб 41–50 **ба** бусад дөрвөн оноо дээд хязгаартаа ойр байх ёстой — ийм хослол санамсаргүй үүсгэлтэд бараг гардаггүй. Шинж ногоон байгаа нь алдаагүйн баталгаа биш.

**Сөрөг жишээг тогтоох (B2).** Олдсон жишээ зөвхөн `.hypothesis/` (gitignore-д) хавтсанд хадгалагддаг тул багшийн clone дээр санамсаргүй үүсгэлт түүнийг дахин олохгүй байж болно. Тиймээс тест 13-т:

```python
@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception, reason="нуугдсан алдаа: ...")
@settings(max_examples=500)
@given(args=one_field_out_of_range())
@example(args={"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0})
def test_total_score_each_field_out_of_range_raises(args): ...
```

`@example` жишээг ажиллуулалт бүрд эхэлж шалгадаг тул тест детерминистээр унаж `xfailed` болно; `strict=True` нь алдаа засагдвал XPASS → улаан болгож анхааруулна. `raises=pytest.fail.Exception` нь зөвхөн «DID NOT RAISE» шалтгаантай уналтыг хүлээн зөвшөөрнө. Тест 13 бүхэлдээ xfail болсон ч ирц, сорил, шалгалтын 8 заагийн гэрээ хамгаалалтгүй үлдэхгүйн тулд лабаас бусад талбарт ижил шинжийг **13b** `test_total_score_non_lab_field_out_of_range_raises` болгож ногоон үлдээсэн. `calc.py`-г засаагүй.

```bash
pytest tests_hypothesis --cov=calc --cov-branch --cov-report=term-missing \
  --cov-report=json:results/cov-hypothesis.json 2>&1 | tee results/pytest-hypothesis.txt
python covpct.py results/cov-hypothesis.json
```

[`results/pytest-hypothesis.txt`](results/pytest-hypothesis.txt): **14 passed, 1 xfailed**.

```
results/cov-hypothesis.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

## Хэсэг C — LLM: хоёр AI-гийн уралдаан

|            | AI 1                                                      | AI 2                                                     |
| ---------- | --------------------------------------------------------- | -------------------------------------------------------- |
| Туслах     | Claude Sonnet 5.5 (Anthropic)                             | ChatGPT (OpenAI), үнэгүй түвшний анхдагч загвар          |
| Огноо      | 2026-12-10                                                | 2026-12-11                                               |
| Prompt     | [`prompts/ai1.md`](prompts/ai1.md) — жишээ prompt + «хүлээгдэх утгыг спецификациас ав» | [`prompts/ai2.md`](prompts/ai2.md) — жишээ prompt + бүтэн файлыг дахин хүссэн (1b) |
| Өгсөн зүйл | зөвхөн `calc.py`                                          | `calc.py`-ийн бүтэн код prompt дотор                     |

Хоёр өөр компанийн туслах. Аль аль нь тестийг ажиллуулалгүй бичсэн; ажиллуулж, хэмжиж, ангилсан нь би.

### Эхний ажиллуулалт ба засварын бүртгэл

|                 | Тест | Анхны үр дүн                                                                        |
| --------------- | ---- | ----------------------------------------------------------------------------------- |
| AI 1 (Sonnet)   | 90   | **3 failed, 87 passed** ([`results/ai1-first-run.txt`](results/ai1-first-run.txt))  |
| AI 2 (ChatGPT)  | 111  | **1 failed, 110 passed** ([`results/ai2-first-run.txt`](results/ai2-first-run.txt)) |

Улаан тест бүрийг `calc.py`-ийн толгойн спецификацитай тулгасан:

| Тест                                                                         | Алдааны мөр                                  | Аль нь буруу             | Юу хийсэн                                                              |
| ---------------------------------------------------------------------------- | -------------------------------------------- | ------------------------ | ---------------------------------------------------------------------- |
| AI 1 `test_total_score_out_of_range_raises[args4]` `(0, 40.01, 0, 0, 0)`     | `Failed: DID NOT RAISE <class 'ValueError'>` | **код** (спец: лаб 0–40) | устгаагүй — `pytest.param(..., marks=LAB_BUG)` = `xfail(strict=True)` |
| AI 1 `test_total_score_out_of_range_raises[args5]` `(0, 41, 0, 0, 0)`        | `Failed: DID NOT RAISE <class 'ValueError'>` | **код**                  | `xfail(strict=True)`                                                   |
| AI 1 `test_total_score_out_of_range_raises[args6]` `(0, 50, 0, 0, 0)`        | `Failed: DID NOT RAISE <class 'ValueError'>` | **код**                  | `xfail(strict=True)`                                                   |
| AI 2 `test_total_score_invalid_inputs[5-40.01-5-5-15]`                       | `Failed: DID NOT RAISE <class 'ValueError'>` | **код**                  | `xfail(strict=True)`                                                   |

Улаан болсон 4 тест бүгд **AI алдаа олсон** ангилалд орсон: спецификацийн дагуу лаб > 40 үед `ValueError` хүлээсэн нь зөв, код нь `lab > 50` гэж шалгадаг. Тиймээс устгалгүй xfail болгож (`tests_ai1/test_calc_ai1.py:139-141`, `tests_ai2/test_calc_ai2.py:209`) өөр засвар, хасалт хийгээгүй. **Hallucination** (байхгүй функц, спекийг зөрчсөн хүлээгдэх утга, буруу import) спецификацитай хоёр багцад олдсонгүй — ChatGPT-ийн `gpa`, `scholarship`-ийн 50 гаруй хүлээгдэх утга бүгд спецификацитай таарсан. Анзаарсан сул талууд:

- AI 1-ийн `test_total_score_always_within_0_100`, AI 2-ийн `test_total_score_each_field_boundaries`, `test_total_score_result_range` зөвхөн хүчинтэй оролт өгөөд `0 <= result <= 100`-г шалгадаг тул хэзээ ч унахгүй — юу ч барьдаггүй илүүц тест (Хэсэг B-ийн тест 14-тэй ижил сул тал).
- AI 2-ийн `test_scholarship_boundary_values`-д `(4, 0, 100 if False else 50)` гэсэн утгагүй илэрхийлэл (= 50) бий — үр дүн зөв ч AI «эргэлзсэн» ул мөр.
- AI 2 лабын дээд заагийг зөвхөн `40.01`-ээр шалгасан, 41–50 бүхэл утга ба 50-ийг шалгаагүй.

Xfail тавьсны дараах хамралт (давталтын өмнө):

```
results/cov-ai1-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%   (87 passed, 3 xfailed)
results/cov-ai2-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%   (110 passed, 1 xfailed)
```

([`results/pytest-ai1-before.txt`](results/pytest-ai1-before.txt), [`results/pytest-ai2-before.txt`](results/pytest-ai2-before.txt))

### Хэмжүүрээр давталт (давталт 1)

Хоёр багц эхний оролдлогоороо Line 100% / Branch 100% — `term-missing`-ийн **Missing багана хоосон**, AI-д хэлэх дутуу мөр байхгүй. Иймээс илүү хатуу хэмжүүр болох **mutmut**-ын амьд мутантуудыг AI тус бүрд өгч нэмэлт тест бичүүлсэн ([`prompts/ai1.md`](prompts/ai1.md), [`prompts/ai2.md`](prompts/ai2.md) — Prompt 2). Давталтын өмнөх амьд мутантууд:

- AI 1 [`results/mutmut-ai1-before.txt`](results/mutmut-ai1-before.txt): **81 killed, 26 survived / 107** — 25 нь алдааны мессежийн текстийн мутант (`ValueError("Лаб 0-40 хооронд")` → `ValueError(None)`, `"XX...XX"`, том/жижиг үсэг), 1 нь логикийн: `lab > 50` → `lab > 51`.
- AI 2 [`results/mutmut-ai2-before.txt`](results/mutmut-ai2-before.txt): **80 killed, 27 survived / 107** — ижил 25 мессежийн мутант + **хоёр** логикийн:

```diff
-    if lab < 0 or lab > 50:
+    if lab < 0 or lab >= 50:       # calc.x_total_score__mutmut_13
-    if lab < 0 or lab > 50:
+    if lab < 0 or lab > 51:        # calc.x_total_score__mutmut_14
```

Лабын заагийн мутантууд амьд үлдсэн нь сонирхолтой: AI-уудын лаб > 40 тестүүд **xfail** (кодын алдаанаас болж аль хэдийн унадаг) тул мутант тэдгээрийг «улам унагасан» ч xfail хэвээр. AI 1 лаб 50-ийг xfail-аар шалгадаг тул `>= 50` мутант түүнийг **XPASS** болгож (strict → улаан) алагдсан; AI 2 лаб 50-ийг огт шалгаагүй тул `>= 50` ч амьд үлдсэн.

**AI-уудын хариу.** Ижил агуулгатай prompt-д хоёр AI эсрэг шийдвэр гаргасан:

- **AI 1 (Sonnet)** `test_total_score_lab_far_above_max_raises` (лаб 51, 51.5, 60, 100) нэмж `lab > 51`-ийг алсан. Мессежийн 25 мутантыг «спецификаци зөвхөн `ValueError` гэж заадаг, мессежийн текстийг шалгах нь хэрэгжүүлэлтэд уях эмзэг тест» гэж **equivalent** гэж үзэж зориуд алаагүй.
- **AI 2 (ChatGPT)** 19 тест нэмсэн: `test_total_score_lab_50_is_rejected` (лаб 50, 3 мөр) ба функц бүрийн **алдааны мессежийг яг текстээр** нь шалгах 5 тест (`str(exc_info.value) == "Ирц 0-10 хооронд"` гэх мэт). Equivalent мутантын талаар юу ч хэлээгүй, бүгдийг алахыг сонгосон.

ChatGPT-ийн шинэ тестүүдийн эхний ажиллуулалт ([`results/ai2-iter1-first-run.txt`](results/ai2-iter1-first-run.txt)): **3 failed, 127 passed, 1 xfailed** — засварын бүртгэлийн үргэлжлэл:

| Тест                                                         | Алдааны мөр                                  | Аль нь буруу             | Юу хийсэн                                       |
| ------------------------------------------------------------ | -------------------------------------------- | ------------------------ | ----------------------------------------------- |
| AI 2 `test_total_score_lab_50_is_rejected[5-50-5-5-15]`      | `Failed: DID NOT RAISE <class 'ValueError'>` | **код** (спец: лаб 0–40) | функцэд `@LAB_BUG` = `xfail(strict=True)`        |
| AI 2 `test_total_score_lab_50_is_rejected[0-50-0-0-0]`       | `Failed: DID NOT RAISE <class 'ValueError'>` | **код**                  | `xfail(strict=True)`                            |
| AI 2 `test_total_score_lab_50_is_rejected[10-50-10-10-30]`   | `Failed: DID NOT RAISE <class 'ValueError'>` | **код**                  | `xfail(strict=True)`                            |

|                | Хамралт өмнө → дараа (covpct)     | mutmut killed өмнө → дараа | Үлдсэн мутант                 |
| -------------- | --------------------------------- | -------------------------- | ----------------------------- |
| AI 1 (Sonnet)  | Line 100 / Branch 100 → 100 / 100 | 81 → **82** / 107          | мессежийн 25 (equivalent гэж үзсэн) |
| AI 2 (ChatGPT) | Line 100 / Branch 100 → 100 / 100 | 80 → **106** / 107         | `lab > 51` (лаб 51-ийг шалгаагүй)  |

```
results/cov-ai1-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai1-after.json:  Line 39/39 = 100.0%  Branch 30/30 = 100.0%   (91 passed, 3 xfailed)
results/cov-ai2-before.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
results/cov-ai2-after.json:  Line 39/39 = 100.0%  Branch 30/30 = 100.0%   (127 passed, 4 xfailed)
```

([`results/mutmut-ai1-after.txt`](results/mutmut-ai1-after.txt), [`results/mutmut-ai2-after.txt`](results/mutmut-ai2-after.txt), [`results/pytest-ai1-after.txt`](results/pytest-ai1-after.txt), [`results/pytest-ai2-after.txt`](results/pytest-ai2-after.txt))

Хамралт хоёуланд нь өөрчлөгдөөгүй, mutation score-ын зөрүү (82 vs 106) нь бараг бүхэлдээ мессежийн тестүүдээс. Би AI 1-ийн шийдлийг илүү зөв гэж үзэж байна: спецификацид мессежийн текст заагаагүй тул ChatGPT-ийн мессежийн тестүүд нь **кодыг oracle болгосон** (Pynguin-тэй ижил regression маягийн) assertion — мессежийн үгийг засахад л унах эмзэг тест бөгөөд нэмэлт алдаа барихгүй. Гэвч тэдгээр нь спецификацийг зөрчөөгүй, одоогийн кодон дээр ногоон тул hallucination гэж ангилж хасаагүй, харин mutation score-ыг «хөөрөгдөх» нь ийм амархан гэдгийн жишээ болгон үлдээсэн. Харин ChatGPT-ийн лаб 50-ийн тест бол утга учиртай нэмэлт — нуугдсан алдааг дахин барьсан (xfail) бөгөөд `>= 50` мутантыг XPASS-аар алсан.

### AI нуугдсан алдааг олсон уу? — Тийм, хоёулаа (спецификацитай үед)

Хоёр AI хоёулаа тест бичихээсээ өмнө «docstring-д лаб 0-40 гэсэн боловч код `lab > 50` гэж шалгадаг» гэж нэрлэсэн: AI 1 лаб 40.01, 41, 50-ийн тест бичсэн; AI 2 (ChatGPT) хариундаа «Спецификацийн дагуу лабораторийн оноо 0–40 байх ёстой боловч код 50 хүртэл зөвшөөрч байна» гээд `total_score(5, 40.01, 5, 5, 15)`-ийг зааж, давталтад лаб 50-ийг нэмсэн ([`prompts/ai2.md`](prompts/ai2.md)). Энэ нь зөвхөн спецификаци өгсөн үед л боломжтой: алдаа бол **хүлээлт ба зан төлөвийн зөрүү** — AI кодыг уншаад «яг юу хийж байна» гэдгийг мэдэж болох ч «юу хийх ёстой» гэдгийг зөвхөн спецификациас мэднэ (доорх спецификацигүй туршилт үүнийг харуулна).

### Нэмэлт туршилт — спецификацигүй (Claude Haiku 5.5)

Спецификаци байхгүй үед AI юу хийхийг харахын тулд гурав дахь туслах Claude Haiku 5.5-д docstring-ийг хассан `calc.py` өгсөн (лабын алдааны мессеж дэх «0-40»-ыг ч «Лаб буруу» болгосон — мессеж өөрөө спецификацийн сэжүүр тул; [`prompts/nospec-haiku.md`](prompts/nospec-haiku.md)). Үр дүн [`tests_nospec_haiku/`](tests_nospec_haiku/test_calc_nospec.py), [`results/pytest-nospec-haiku.txt`](results/pytest-nospec-haiku.txt): **65 passed, 1 xfailed**,

```
results/cov-nospec-haiku.json: Line 39/39 = 100.0%  Branch 30/30 = 100.0%
```

— гэхдээ:

```python
(10, 50, 10, 10, 30, 110),   # maximum of every component
(0, 50, 0, 0, 0, 50),
```

AI кодыг oracle болгож, алдаатай зан төлөвийг (лаб 50 хүчинтэй, нийлбэр 110) **зөв гэж хүлээгдэх утгад бичсэн** — энэ бол hallucination-ы (спецификацийг зөрчсөн хүлээгдэх утга) бодит жишээ бөгөөд бүх тест ногоон, алдаа олдоогүй. Нэг xfail нь `letter_grade(nan)` → `"F"` (NaN хоёр харьцуулалтыг хоёуланг нь давж F болдог) — спецификацигүй тул AI өөрийн таамгаар «ValueError өгөх ёстой» гэж тэмдэглэсэн; энэ нь нуугдсан алдаа биш.

## Нэмэлт даалгавар 1 — mutmut

`pyproject.toml`-ын `[tool.mutmut]` хэсгийн `pytest_add_cli_args_test_selection` мөрийг багц бүрээр солиод `mutmut run`, `mutmut results` ажиллуулсан (ажиллуулсны дараа starter-ийн утгыг буцааж тавьсан):

| Багц                 | killed / 107 | survived | Файл                                                                   |
| -------------------- | ------------ | -------- | ---------------------------------------------------------------------- |
| Pynguin              | 56           | 51       | [`results/mutmut-pynguin.txt`](results/mutmut-pynguin.txt)             |
| Hypothesis           | 59           | 48       | [`results/mutmut-hypothesis.txt`](results/mutmut-hypothesis.txt)       |
| AI 1 (давталтын дараа) | **82**     | 25       | [`results/mutmut-ai1-after.txt`](results/mutmut-ai1-after.txt)         |
| AI 2 (давталтын дараа) | **106**    | 1        | [`results/mutmut-ai2-after.txt`](results/mutmut-ai2-after.txt)         |

Хамралтаар бол дөрвөн багц бараг ижил (97–100%) боловч mutation score 56–106 хооронд хэлбэлзэж байна — хамралтын хүснэгттэй **зөрж байна**. AI 2-ын 106 нь голдуу алдааны мессежийн текстийг шалгасан тестүүдээс (дээрх давталтын хэсэг) — спецификацийн хувьд утгагүй мутантуудыг алсан тул «хамгийн олон мутант ална» гэдэг нь «хамгийн сайн багц» гэсэн үг биш. Hypothesis-ийн оноо бага байгаа нь: (1) `letter_grade`, `scholarship`-ийн шинжүүд (олонлог, монотон) яг хүлээгдэх утгыг шалгадаггүй тул `>= 90` → `> 90` зэрэг зааг мутантыг барихгүй; (2) `total_score`-ийн гол тест 13 нь `xfail` тул мутант түүнийг «улам унагахад» xfail хэвээр — strict xfail мутацийн шинжилгээнд мутантыг нуудаг. Hypothesis санамсаргүй тул энэ тоо ажиллуулалт бүрд бага зэрэг өөрчлөгдөж болно. Pynguin-ийн regression assertion-ууд санамсаргүй цөөн цэгт л утгыг түгждэг тул зааг мутантуудын ихэнх нь амьд үлджээ.

## Харьцуулалт

Тоо бүр `results/`-ийн JSON-оос `python covpct.py` гаралт; AI-ууд давталтын дараах тоогоор.

| Арга                     | Line %              | Branch %            | Нуугдсан алдааг олсон уу?                                                       | mutmut killed / 107 |
| ------------------------ | ------------------- | ------------------- | ------------------------------------------------------------------------------- | ------------------- |
| Pynguin                  | 97.4 (38/39)        | 96.7 (29/30)        | **Үгүй** — regression assertion, oracle-гүй; лаб 41–50 дуудалт огт үүсгээгүй     | 56                  |
| Hypothesis               | 100.0 (39/39)       | 100.0 (30/30)       | **Тийм** — талбар бүрийн алдааны гэрээ; сөрөг жишээ `total_score(0, 41, 0, 0, 0)` | 59                  |
| AI 1 (Claude Sonnet 5.5) | 100.0 (39/39)       | 100.0 (30/30)       | **Тийм** — спецификациас лаб 40.01 / 41 / 50 тест бичсэн                        | 82                  |
| AI 2 (ChatGPT)           | 100.0 (39/39)       | 100.0 (30/30)       | **Тийм** — лаб 40.01 тест, давталтад лаб 50                                     | 106                 |
| Claude Haiku 5.5, спецификацигүй (нэмэлт) | 100.0 (39/39) | 100.0 (30/30) | **Үгүй** — алдаатай 110-г хүлээгдэх утга болгосон                 | —                   |

Эх файлууд: [`cov-pynguin.json`](results/cov-pynguin.json), [`cov-hypothesis.json`](results/cov-hypothesis.json), [`cov-ai1-after.json`](results/cov-ai1-after.json), [`cov-ai2-after.json`](results/cov-ai2-after.json), [`cov-nospec-haiku.json`](results/cov-nospec-haiku.json).

## Дүгнэлт

Таван багцын хамралт 97–100% хооронд бараг ижил байсан ч нуугдсан алдааг Pynguin болон спецификацигүй AI олоогүй, Hypothesis ба спецификацитай хоёр AI олсон нь Лекц 9, 11-ийн «хамралт өндөр нь алдаа олдоно гэсэн үг биш» гэдгийг дахин баталлаа. Алдааг олох эсэхийг хамралт биш **oracle** шийдсэн: Pynguin кодыг ажиллуулж гарсан утгыг л бичдэг тул буруу зан төлөвийг «зөв» гэж түгжих regression тест үүсгэдэг бөгөөд спецификацигүй AI мөн яг ийм байдлаар 110-г хүлээгдэх утга болгосон. Pynguin-ий давуу тал нь хүн оролцоогүйгээр нэг минутад 97% хамралттай багц гаргаж, хуучин, баримтжуулаагүй кодыг өөрчлөхөөс өмнө одоогийн зан төлөвийг хадгалах суурь (characterization) тест болдогт оршино; гэхдээ тестүүд нь уншихад хэцүү, давхардал ихтэй, mutation score хамгийн бага (56). Hypothesis нь спецификацийг шинж болгон бичихийг шаарддаг ч талбар бүрийн алдааны гэрээг өргөн мужаар шалгасан шинж алдааг олж, shrinking нь `(0, 41, 0, 0, 0)` гэх мэт хамгийн тод жишээг өгсөн; харин «зөвхөн 0–100» гэсэн сул шинж ижил алдаанд ногоон үлдсэн нь шинжийг хэрхэн бичих нь үүсгэгчээс илүү чухлыг харуулсан. Хоёр өөр компанийн LLM (Claude Sonnet, ChatGPT) хамгийн хурдан, нэр нь ойлгомжтой багц бичиж, спецификацийг уншин алдааг тест бичихээсээ өмнө нэрлэсэн; гэхдээ ижил prompt-д ChatGPT алдааны мессежийг яг текстээр нь шалгаж mutation score-ыг 106/107 болгосон бол Sonnet тэдгээрийг equivalent гэж алгассан — оноо өндөр нь заавал илүү сайн тест гэсэн үг биш. Гэвч спецификацийг хассан мөчид AI алдаатай утгыг «зөв» болгосон нь AI-ийн тест спецификацийн чанараас бүрэн хамаардаг, гаргасныг нь хүн заавал ажиллуулж, спецификацитай тулгаж шүүх ёстойг харуулсан. Хамралт 100%-д хүрсний дараа давталтыг чиглүүлэх хэмжүүр болж чадахгүй тул mutation testing хэрэгтэй болсон бөгөөд энэ нь мөн strict xfail мутантыг нууж, мессежийн текстийн equivalent мутантыг ялгах шаардлагатай гэх мэт өөрийн хязгаартай. Иймээс хуучин кодыг рефакторинг хийхээс өмнө Pynguin-ийг, тодорхой гэрээ ба инварианттай (тооцоолол, хувиргалт, парсер) модульд Hypothesis-ийг, спецификаци сайн бичигдсэн өдөр тутмын хөгжүүлэлтэд хурдан эхлэх цэг болгож LLM-ийг ашиглаж, гурвуулангийнх нь үр дүнг хамралтаар биш mutation score ба хүний хяналтаар шалгана.
