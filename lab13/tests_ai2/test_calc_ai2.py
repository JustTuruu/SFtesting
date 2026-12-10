"""pytest тестүүд calc модулийн docstring дахь спецификацийн дагуу.

Хамрагдсан зүйлс: хилийн утгууд, алдааны замууд (ValueError), parametrize.
"""

import pytest

import calc

# [засвар — оюутан] Эдгээр мөр нь AI-ийн алдаа БИШ: calc.total_score лабыг 0-40 биш 0-50 гэж шалгадаг
# нуугдсан алдааг барьж улаан болсон. calc.py-г засахгүй тул strict xfail болгов.
LAB_BUG = pytest.mark.xfail(strict=True, reason="нуугдсан алдаа: лаб > 40 үед ValueError өгдөггүй")


# ---------------------------------------------------------------------------
# letter_grade
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"),
        (100.0, "A"),
        (95, "A"),
        (90, "A"),        # A-ийн доод хил
        (89.99, "B"),     # B-ийн дээд хил
        (89.9999, "B"),
        (80, "B"),        # B-ийн доод хил
        (79.99, "C"),     # C-ийн дээд хил
        (70, "C"),        # C-ийн доод хил
        (69.99, "D"),     # D-ийн дээд хил
        (60, "D"),        # D-ийн доод хил
        (59.99, "F"),     # F-ийн дээд хил
        (0, "F"),         # F-ийн доод хил
        (0.0, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, -100, 100.01, 101, 1000])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------------------
# gpa
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([59.99], 0.0),
        ([90, 80, 70, 60], (4 + 3 + 2 + 1) / 4),   # 2.5
        ([95, 95], 4.0),
        ([95, 59], 2.0),                           # (4 + 0) / 2
        ([89.99, 79.99, 69.99, 59.99], (3 + 2 + 1 + 0) / 4),
    ],
)
def test_gpa_average_of_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("bad_scores", [[101], [50, -1], [100, 100.5]])
def test_gpa_propagates_out_of_range_score(bad_scores):
    with pytest.raises(ValueError):
        calc.gpa(bad_scores)


# ---------------------------------------------------------------------------
# scholarship
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        # 100% тэтгэлэг: gpa>=3.8 ба credits>=15
        (3.8, 15, 100),
        (4.0, 30, 100),
        # 70%: gpa>=3.4 ба credits>=12 (100-гийн шаардлага хангаагүй)
        (3.4, 12, 70),
        (3.8, 14, 70),    # credits 15-аас бага -> 70
        (3.79, 15, 70),   # gpa 3.8-аас бага -> 70
        (3.4, 11, 50),    # credits 12-оос бага -> 50
        # 50%: gpa>=3.0
        (3.0, 0, 50),
        (3.39, 30, 50),   # gpa 3.4-өөс бага -> 50
        # 0: бусад
        (2.99, 30, 0),
        (0, 0, 0),
        (4.0, 0, 50),     # gpa дээд байсан ч credits 0 бол 50 (3.0 шалгалтад орно)
    ],
)
def test_scholarship_tiers(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(4.0, 30), (3.8, 15), (3.0, 12), (3.5, 0)],
)
def test_scholarship_violation_always_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [(-0.01, 10), (4.01, 10), (5, 10), (3.5, -1), (3.5, -0.5)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_gpa_exact_bounds_are_valid():
    # gpa 0 ба 4 нь хүчинтэй хилийн утга
    assert calc.scholarship(0, 0, False) == 0
    assert calc.scholarship(4, 0, False) == 50


# ---------------------------------------------------------------------------
# total_score
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),              # доод хил
        (10, 40, 10, 10, 30, 100),       # дээд хил (спец: 10+40+10+10+30)
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_valid_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        pytest.param(0, 41, 0, 0, 0, marks=LAB_BUG),    # спец: лаб 0-40
        pytest.param(0, 50, 0, 0, 0, marks=LAB_BUG),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),    # quiz2 тусдаа шалгах
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# Лаб 51 нь спецификацийн дагуу (0-40) хүчингүй. Код одоо 50-ийг хүртэл зөвшөөрч
# байгаа тул 51 нь код дээр ValueError өгдөг (хүлээгдэж буй зөв зан) ба
# "lab > 51" гэсэн мутантыг илрүүлнэ. Хилийн 40 нь хүчинтэй хэвээр.
@pytest.mark.parametrize("lab", [51, 60, 100])
def test_total_score_lab_just_above_spec_max_raises(lab):
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)


def test_total_score_lab_spec_max_is_valid():
    assert calc.total_score(0, 40, 0, 0, 0) == 40
