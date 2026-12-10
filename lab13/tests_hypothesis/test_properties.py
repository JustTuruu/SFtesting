"""Лаб 13 Хэсэг B — calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Ашигласан шинж чанарын төрлүүд (Лекц 13-ын каталог):
  [OUT]  гаралтын олонлог      [ERR]  алдааны гэрээ
  [INV]  муж / инвариант       [MET]  метаморф
  [MON]  монотон               [ORA]  энгийн oracle-той тулгах
"""

import pytest
from hypothesis import given, settings, strategies as st

import calc

GRADES = ["F", "D", "C", "B", "A"]          # муу -> сайн дараалал
SCHOLARSHIPS = {0, 50, 70, 100}

valid_scores = st.floats(min_value=0, max_value=100, allow_nan=False)
score_lists = st.lists(valid_scores, min_size=1, max_size=20)
valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)


# ---------------------------------------------------------------- letter_grade

# [OUT] 0-100 бүх оноо таван үсгийн нэг рүү буудаг
@given(score=valid_scores)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in set(GRADES)


# [ERR] 0-100-гийн гадна талын оноо ValueError
@given(score=st.one_of(
    st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100 + 1e-9, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# [MON] оноо өсөхөд үсэг муудахгүй
@given(a=valid_scores, b=valid_scores)
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert GRADES.index(calc.letter_grade(lo)) <= GRADES.index(calc.letter_grade(hi))


# ------------------------------------------------------------------------ gpa

# [INV] голч үргэлж 0-4 хооронд
@given(scores=score_lists)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# [MET] дарааллыг солих эсвэл жагсаалтыг давхарлахад голч өөрчлөгдөхгүй
@given(scores=score_lists)
def test_gpa_metamorphic_reverse_and_duplicate(scores):
    g = calc.gpa(scores)
    assert calc.gpa(list(reversed(scores))) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# [ERR] хоосон жагсаалт ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------------------------------------------------------- scholarship

# [OUT] үр дүн зөвхөн {0, 50, 70, 100}; зөрчилтэй бол үргэлж 0
@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):
    result = calc.scholarship(g, c, v)
    assert result in SCHOLARSHIPS
    if v:
        assert result == 0


# [MON] голч эсвэл кредит өсөхөд тэтгэлэг буурахгүй
@given(g1=valid_gpa, g2=valid_gpa, c1=valid_credits, c2=valid_credits)
def test_scholarship_monotonic(g1, g2, c1, c2):
    lo = calc.scholarship(min(g1, g2), min(c1, c2), False)
    hi = calc.scholarship(max(g1, g2), max(c1, c2), False)
    assert lo <= hi


# [ERR] голч 0-4, кредит 0+-ийн гадна бол ValueError
@given(g=st.one_of(st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
                   st.floats(min_value=4 + 1e-9, allow_nan=False, allow_infinity=False)),
       c=valid_credits)
def test_scholarship_invalid_gpa_raises(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# ---------------------------------------------------------------- total_score
# Оролтын мужийг спецификациас ӨРГӨН авч үүсгэнэ — заагийн гадна талыг ч хамарна.

TS_LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}   # спецификаци


# [INV] + [ERR] + [ORA] хүчинтэй бол яг нийлбэр, 0-100 дотор; хүчингүй бол ValueError
# Hypothesis-ийн олсон хамгийн жижиг сөрөг жишээ: total_score(0, 41, 0, 0, 0) ValueError өгөхгүй
# (results/hypothesis-fail.txt). calc.py-г засахгүй тул strict xfail — алдаа засагдвал XPASS болж анхааруулна.
# 100 жишээтэй (default) үед 40 ажиллуулалтаас 24-т л олдсон тул 1000 болгож, derandomize-оор тогтвортой болгосон.
@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="нуугдсан алдаа: calc.total_score лабыг 0-40 биш 0-50 гэж шалгадаг")
@settings(max_examples=1000, derandomize=True)
@given(att=st.integers(-5, 15), lab=st.integers(-5, 60),
       quiz1=st.integers(-5, 15), quiz2=st.integers(-5, 15), exam=st.integers(-5, 40))
def test_total_score_contract_wide_range(att, lab, quiz1, quiz2, exam):
    args = {"att": att, "lab": lab, "quiz1": quiz1, "quiz2": quiz2, "exam": exam}
    valid = all(0 <= v <= TS_LIMITS[k] for k, v in args.items())
    if valid:
        result = calc.total_score(**args)
        assert result == sum(args.values())
        assert 0 <= result <= 100
    else:
        with pytest.raises(ValueError):
            calc.total_score(**args)


# [INV] хүчинтэй оролт бүхэнд үр дүн ҮРГЭЛЖ 0-100 (зөвхөн хариу утгыг шалгана).
# Энэ шинж чанар алдааг бараг хэзээ ч барьдаггүй: нийлбэр 100-г давахын тулд lab 41-50 БА бусад бүх
# оноо дээд хязгаартаа ойр байх ёстой (1000 жишээнд 40 ажиллуулалтаас 1-д л олдсон). derandomize-оор
# тогтвортой ногоон — "муж л шалгах" шинж чанар сул гэдгийн жишээ болгож үлдээв.
@settings(derandomize=True)
@given(att=st.integers(-5, 15), lab=st.integers(-5, 60),
       quiz1=st.integers(-5, 15), quiz2=st.integers(-5, 15), exam=st.integers(-5, 40))
def test_total_score_never_exceeds_100(att, lab, quiz1, quiz2, exam):
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100
