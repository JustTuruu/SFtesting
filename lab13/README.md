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
