"""Лаб 13 Хэсэг B — calc.py-гийн шинж чанарт суурилсан тестүүд (Hypothesis).

Шинж чанарын төрлүүд (Лекц 13-ын каталог):
  [OUT] гаралтын олонлог   [ERR] алдааны гэрээ   [INV] муж / инвариант
  [MET] метаморф           [MON] монотон          [ORA] энгийн oracle-той тулгах
"""

import pytest
from hypothesis import example, given, settings, strategies as st

import calc

GRADES = ["F", "D", "C", "B", "A"]          # муу -> сайн
SCHOLARSHIPS = {0, 50, 70, 100}

valid_scores = st.floats(min_value=0, max_value=100, allow_nan=False)
score_lists = st.lists(valid_scores, min_size=1, max_size=20)
valid_gpa = st.floats(min_value=0, max_value=4, allow_nan=False)
valid_credits = st.integers(min_value=0, max_value=40)


# ---------------------------------------------------------------- letter_grade

# 1 [OUT] 0-100 бүх оноо таван үсгийн нэг
@given(score=valid_scores)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in set(GRADES)


# 2 [ERR] 0-ээс доош, 100-аас дээш оноо ValueError
@given(score=st.one_of(
    st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
    st.floats(min_value=100 + 1e-9, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3 [MON] оноо өсөхөд үсэг муудахгүй
@given(a=valid_scores, b=valid_scores)
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert GRADES.index(calc.letter_grade(lo)) <= GRADES.index(calc.letter_grade(hi))


# ------------------------------------------------------------------------ gpa

# 4 [INV] голч үргэлж 0-4
@given(scores=score_lists)
def test_gpa_in_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


# 5 [MET] дарааллыг эргүүлэх, жагсаалтыг давхарлахад голч өөрчлөгдөхгүй
@given(scores=score_lists)
def test_gpa_metamorphic_reverse_and_duplicate(scores):
    g = calc.gpa(scores)
    assert calc.gpa(list(reversed(scores))) == pytest.approx(g)
    assert calc.gpa(scores + scores) == pytest.approx(g)


# 6 [ERR] хоосон жагсаалт ValueError
def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# ---------------------------------------------------------------- scholarship

# 7 [OUT] үр дүн зөвхөн {0, 50, 70, 100}; зөрчилтэй бол 0
@given(g=valid_gpa, c=valid_credits, v=st.booleans())
def test_scholarship_in_valid_set(g, c, v):
    result = calc.scholarship(g, c, v)
    assert result in SCHOLARSHIPS
    if v:
        assert result == 0


# 8 [MON] голч, кредит өсөхөд тэтгэлэг буурахгүй
@given(g1=valid_gpa, g2=valid_gpa, c1=valid_credits, c2=valid_credits)
def test_scholarship_monotonic(g1, g2, c1, c2):
    lo = calc.scholarship(min(g1, g2), min(c1, c2), False)
    hi = calc.scholarship(max(g1, g2), max(c1, c2), False)
    assert lo <= hi


# 9 [ERR] голч 0-4-ийн гадна эсвэл кредит < 0 бол ValueError
@given(g=st.one_of(st.floats(max_value=-1e-9, allow_nan=False, allow_infinity=False),
                   st.floats(min_value=4 + 1e-9, allow_nan=False, allow_infinity=False)),
       c=valid_credits)
def test_scholarship_invalid_gpa_raises(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# 10 [ERR] кредит сөрөг бол ValueError
@given(g=valid_gpa, c=st.integers(max_value=-1))
def test_scholarship_negative_credits_raises(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# ---------------------------------------------------------------- total_score
# Спецификаци: ирц 0-10, лаб 0-40, сорил тус бүр 0-10, шалгалт 0-30.
LIMITS = {"att": 10, "lab": 40, "quiz1": 10, "quiz2": 10, "exam": 30}
FIELDS = list(LIMITS)


def valid_args():
    """Бүх талбар спецификацийн мужид."""
    return st.fixed_dictionaries({f: st.integers(0, hi) for f, hi in LIMITS.items()})


@st.composite
def one_field_out_of_range(draw, fields=tuple(FIELDS)):
    """НЭГ талбар мужаасаа гадуур (доод ЭСВЭЛ дээд талд), бусад нь мужид."""
    args = draw(valid_args())
    field = draw(st.sampled_from(fields))
    hi = LIMITS[field]
    args[field] = draw(st.one_of(
        st.integers(min_value=-hi - 20, max_value=-1),       # доод талд
        st.integers(min_value=hi + 1, max_value=hi + 20),    # дээд талд
    ))
    return args


# 11 [ORA] + [INV] хүчинтэй оролтод яг нийлбэр, 0-100 дотор
@given(args=valid_args())
def test_total_score_valid_is_sum_within_0_100(args):
    result = calc.total_score(**args)
    assert result == sum(args.values())
    assert 0 <= result <= 100


# 12 [MET] хүчинтэй нэг оноог 1-ээр нэмэхэд нийлбэр яг 1-ээр өснө
@given(args=valid_args(), field=st.sampled_from(FIELDS))
def test_total_score_metamorphic_plus_one(args, field):
    if args[field] == LIMITS[field]:
        args[field] -= 1
    before = calc.total_score(**args)
    args[field] += 1
    assert calc.total_score(**args) == before + 1


# 13 [ERR] ТАЛБАР БҮРИЙН алдааны гэрээ: нэг талбар мужаас гадуур -> ValueError
# Hypothesis-ийн хумисан сөрөг жишээг (results/hypothesis-bug.txt) @example-ээр тогтоов:
# .hypothesis/ gitignore-д байгаа тул шинэ clone дээр санамсаргүй үүсгэлтээс үл хамааран
# энэ жишээ ҮРГЭЛЖ эхэлж ажиллана. calc.py-г засахгүй; алдаа засагдвал strict=True -> XPASS -> улаан.
@pytest.mark.xfail(strict=True, raises=pytest.fail.Exception,
                   reason="нуугдсан алдаа: total_score лабыг 0-40 биш 0-50 гэж шалгадаг "
                          "(total_score(0, 41, 0, 0, 0) ValueError өгөхгүй)")
@settings(max_examples=500)
@given(args=one_field_out_of_range())
@example(args={"att": 0, "lab": 41, "quiz1": 0, "quiz2": 0, "exam": 0})
def test_total_score_each_field_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(**args)


# 13b [ERR] ижил гэрээ лабаас бусад 4 талбарт — тест 13 xfail болсон ч
# ирц, сорил, шалгалтын 8 заагийг ногоон тестээр үргэлжлүүлэн хамгаална.
@settings(max_examples=500)
@given(args=one_field_out_of_range(fields=("att", "quiz1", "quiz2", "exam")))
def test_total_score_non_lab_field_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(**args)


# 14 [INV] зөвхөн «буцаах утга 0-100» — оролт өргөн мужаас, хүчингүйг алгасна.
# Сул шинж: нийлбэр 100-г давахын тулд лаб 41-50 БА бусад бүгд дээд хязгаартаа ойр байх ёстой.
@settings(derandomize=True)
@given(att=st.integers(-5, 15), lab=st.integers(-5, 60),
       quiz1=st.integers(-5, 15), quiz2=st.integers(-5, 15), exam=st.integers(-5, 40))
def test_total_score_never_exceeds_100(att, lab, quiz1, quiz2, exam):
    try:
        result = calc.total_score(att, lab, quiz1, quiz2, exam)
    except ValueError:
        return
    assert 0 <= result <= 100
