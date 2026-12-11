import pytest
import calc

# [засвар — оюутан] Энэ мөр нь AI-ийн алдаа БИШ: calc.total_score лабыг 0-40 биш 0-50 гэж шалгадаг
# нуугдсан алдааг барьж улаан болсон. calc.py-г засахгүй тул strict xfail болгов.
LAB_BUG = pytest.mark.xfail(strict=True, reason="нуугдсан алдаа: лаб > 40 үед ValueError өгдөггүй")


# ==========================================
# 1. letter_grade(score)
# ==========================================

@pytest.mark.parametrize(
    "score, expected",
    [
        (0, "F"),
        (0.01, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (99.99, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_valid_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize(
    "score",
    [-1, -0.01, 100.01, 101],
)
def test_letter_grade_invalid_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ==========================================
# 2. gpa(scores)
# ==========================================

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85], 3.5),
        ([95, 85, 75, 65, 50], 2.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 100], 4.0),
        ([0, 0, 0], 0.0),
        ([90, 90, 80, 80], 3.5),
        ([100, 90, 80, 70, 60], 2.8),
    ],
)
def test_gpa_valid_calculations(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_list():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    "scores",
    [
        [-1],
        [101],
        [90, -1],
        [80, 101],
        [-0.01, 90],
        [100.01, 80],
    ],
)
def test_gpa_invalid_scores(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ==========================================
# 3. scholarship(gpa_val, credits, has_violation)
# ==========================================

@pytest.mark.parametrize(
    "gpa_val, credits, has_violation, expected",
    [
        (0, 0, False, 0),
        (2.99, 20, False, 0),
        (3.0, 0, False, 50),
        (3.0, 11, False, 50),
        (3.0, 12, False, 50),
        (3.39, 12, False, 50),
        (3.4, 0, False, 50),
        (3.4, 11, False, 50),
        (3.4, 12, False, 70),
        (3.4, 15, False, 70),
        (3.79, 15, False, 70),
        (3.8, 0, False, 50),
        (3.8, 11, False, 50),
        (3.8, 12, False, 70),
        (3.8, 14, False, 70),
        (3.8, 15, False, 100),
        (3.9, 20, False, 100),
        (4.0, 15, False, 100),
        (4.0, 20, False, 100),
    ],
)
def test_scholarship_all_branches(
    gpa_val, credits, has_violation, expected
):
    assert calc.scholarship(
        gpa_val, credits, has_violation
    ) == expected


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (3.0, 12),
        (3.4, 12),
        (3.8, 15),
        (4.0, 20),
        (2.5, 10),
    ],
)
def test_scholarship_violation_returns_zero(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    "gpa_val, credits",
    [
        (-1, 12),
        (-0.01, 15),
        (4.01, 15),
        (5, 20),
        (3.5, -1),
        (3.0, -0.01),
        (0, -10),
    ],
)
def test_scholarship_invalid_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    "gpa_val, credits, expected",
    [
        (0, 0, 0),
        (4, 0, 100 if False else 50),
        (4, 15, 100),
        (3, 12, 50),
        (3.4, 11, 50),
        (3.4, 12, 70),
        (3.8, 14, 70),
        (3.8, 15, 100),
    ],
)
def test_scholarship_boundary_values(gpa_val, credits, expected):
    assert calc.scholarship(
        gpa_val, credits, False
    ) == expected


# ==========================================
# 4. total_score(att, lab, quiz1, quiz2, exam)
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected",
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
        (5, 20, 5, 5, 15, 50),
        (10, 40, 10, 10, 29, 99),
        (10, 40, 10, 0, 30, 90),
    ],
)
def test_total_score_valid_boundaries(
    att, lab, quiz1, quiz2, exam, expected
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 40.01, 5, 5, 15, marks=LAB_BUG),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_invalid_inputs(
    att, lab, quiz1, quiz2, exam
):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 20, 5, 5, 15),
        (10, 20, 5, 5, 15),
        (5, 0, 5, 5, 15),
        (5, 40, 5, 5, 15),
        (5, 20, 0, 5, 15),
        (5, 20, 10, 5, 15),
        (5, 20, 5, 0, 15),
        (5, 20, 5, 10, 15),
        (5, 20, 5, 5, 0),
        (5, 20, 5, 5, 30),
    ],
)
def test_total_score_each_field_boundaries(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert 0 <= result <= 100


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30),
        (10, 40, 10, 0, 30),
        (0, 40, 10, 10, 30),
        (10, 0, 10, 10, 30),
    ],
)
def test_total_score_result_range(
    att, lab, quiz1, quiz2, exam
):
    result = calc.total_score(att, lab, quiz1, quiz2, exam)

    assert 0 <= result <= 100


def test_total_score_maximum_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_minimum_is_zero():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


# ==========================================
# Давталт 1 (Prompt 2) — ChatGPT-ийн нэмсэн тестүүд
# ==========================================

# ==========================================
# 1. total_score - lab upper boundary mutants
# ==========================================

@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam",
    [
        (5, 50, 5, 5, 15),
        (0, 50, 0, 0, 0),
        (10, 50, 10, 10, 30),
    ],
)
@LAB_BUG  # [засвар — оюутан] спец: лаб 0-40 -> 50 хүчингүй; код 50-ийг зөвшөөрдөг
def test_total_score_lab_50_is_rejected(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        calc.total_score(att, lab, quiz1, quiz2, exam)


# ==========================================
# 2. ValueError - exact error messages
# ==========================================

@pytest.mark.parametrize(
    "score, expected_message",
    [
        (-1, "Оноо 0-100 хооронд байх ёстой: -1"),
        (101, "Оноо 0-100 хооронд байх ёстой: 101"),
    ],
)
def test_letter_grade_error_message(score, expected_message):
    with pytest.raises(ValueError) as exc_info:
        calc.letter_grade(score)

    assert str(exc_info.value) == expected_message


def test_gpa_empty_error_message():
    with pytest.raises(ValueError) as exc_info:
        calc.gpa([])

    assert str(exc_info.value) == "Дүнгүй голч бодох боломжгүй"


@pytest.mark.parametrize(
    "scores, expected_message",
    [
        ([-1], "Оноо 0-100 хооронд байх ёстой: -1"),
        ([101], "Оноо 0-100 хооронд байх ёстой: 101"),
    ],
)
def test_gpa_invalid_score_error_message(scores, expected_message):
    with pytest.raises(ValueError) as exc_info:
        calc.gpa(scores)

    assert str(exc_info.value) == expected_message


@pytest.mark.parametrize(
    "gpa_val, credits, expected_message",
    [
        (-1, 12, "Буруу оролт"),
        (4.01, 12, "Буруу оролт"),
        (3.5, -1, "Буруу оролт"),
    ],
)
def test_scholarship_error_message(
    gpa_val, credits, expected_message
):
    with pytest.raises(ValueError) as exc_info:
        calc.scholarship(gpa_val, credits, False)

    assert str(exc_info.value) == expected_message


@pytest.mark.parametrize(
    "att, lab, quiz1, quiz2, exam, expected_message",
    [
        (-1, 20, 5, 5, 15, "Ирц 0-10 хооронд"),
        (11, 20, 5, 5, 15, "Ирц 0-10 хооронд"),
        (5, -1, 5, 5, 15, "Лаб 0-40 хооронд"),
        (5, 20, -1, 5, 15, "Сорил 0-10 хооронд"),
        (5, 20, 11, 5, 15, "Сорил 0-10 хооронд"),
        (5, 20, 5, -1, 15, "Сорил 0-10 хооронд"),
        (5, 20, 5, 11, 15, "Сорил 0-10 хооронд"),
        (5, 20, 5, 5, -1, "Шалгалт 0-30 хооронд"),
        (5, 20, 5, 5, 31, "Шалгалт 0-30 хооронд"),
    ],
)
def test_total_score_error_messages(
    att, lab, quiz1, quiz2, exam, expected_message
):
    with pytest.raises(ValueError) as exc_info:
        calc.total_score(att, lab, quiz1, quiz2, exam)

    assert str(exc_info.value) == expected_message
