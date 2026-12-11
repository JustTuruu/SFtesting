import math

import pytest

import calc


# ---------- letter_grade ----------

@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.999, "F"),
        (60, "D"),
        (69.999, "D"),
        (70, "C"),
        (79.999, "C"),
        (80, "B"),
        (89.999, "B"),
        (90, "A"),
        (99.999, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.001, -1, -1000, 100.001, 101, 1e9])
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError, match="0-100"):
        calc.letter_grade(score)


@pytest.mark.parametrize("score", [None, "90"])
def test_letter_grade_non_numeric_raises_type_error(score):
    with pytest.raises(TypeError):
        calc.letter_grade(score)


@pytest.mark.xfail(
    strict=True,
    reason="NaN fails both range checks, so it silently falls through to 'F'",
)
def test_letter_grade_nan_should_raise():
    with pytest.raises(ValueError):
        calc.letter_grade(math.nan)


# ---------- gpa ----------

@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([0], 0.0),
        ([90, 90], 4.0),
        ([90, 80, 70, 60, 0], 2.0),   # 4+3+2+1+0 / 5
        ([59, 60], 0.5),              # F=0, D=1
        ([89.999, 90], 3.5),          # B=3, A=4
    ],
)
def test_gpa_averages_grade_points(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("scores", [[], ()])
def test_gpa_empty_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


@pytest.mark.parametrize("scores", [[50, 101], [-1, 90], [90, None]])
def test_gpa_propagates_invalid_score(scores):
    with pytest.raises((ValueError, TypeError)):
        calc.gpa(scores)


# ---------- scholarship ----------

@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (4.0, 15, 100),
        (3.8, 15, 100),
        (3.8, 14, 70),   # credits one short of the 100 tier
        (3.79, 15, 70),  # gpa one step under the 100 tier
        (3.4, 12, 70),
        (3.4, 11, 50),   # credits one short of the 70 tier
        (3.39, 12, 50),  # gpa one step under the 70 tier
        (3.0, 0, 50),
        (2.99, 30, 0),
        (0, 0, 0),
    ],
)
def test_scholarship_tiers_and_boundaries(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(("gpa_val", "credits"), [(4.0, 30), (3.8, 15), (0, 0)])
def test_scholarship_violation_forfeits_any_award(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@pytest.mark.parametrize(
    ("gpa_val", "credits"),
    [(-0.01, 10), (4.01, 10), (5, 10), (3.5, -1), (-1, -1)],
)
def test_scholarship_invalid_input_raises(gpa_val, credits):
    with pytest.raises(ValueError, match="Буруу оролт"):
        calc.scholarship(gpa_val, credits, False)


def test_scholarship_validates_before_violation_check():
    with pytest.raises(ValueError):
        calc.scholarship(5, 10, True)


# ---------- total_score ----------

@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 50, 10, 10, 30, 110),   # maximum of every component
        (5, 25, 5, 5, 15, 55),
        (0, 50, 0, 0, 0, 50),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_sums_components_at_bounds(att, lab, quiz1, quiz2, exam, expected):
    assert calc.total_score(att, lab, quiz1, quiz2, exam) == expected


@pytest.mark.parametrize(
    ("args", "message"),
    [
        ((-1, 0, 0, 0, 0), "Ирц"),
        ((10.5, 0, 0, 0, 0), "Ирц"),
        ((11, 0, 0, 0, 0), "Ирц"),
        ((0, -1, 0, 0, 0), "Лаб"),
        ((0, 51, 0, 0, 0), "Лаб"),
        ((0, 0, -1, 0, 0), "Сорил"),
        ((0, 0, 11, 0, 0), "Сорил"),
        ((0, 0, 0, -1, 0), "Сорил"),
        ((0, 0, 0, 11, 0), "Сорил"),
        ((0, 0, 0, 0, -1), "Шалгалт"),
        ((0, 0, 0, 0, 31), "Шалгалт"),
    ],
)
def test_total_score_each_component_out_of_range_raises(args, message):
    with pytest.raises(ValueError, match=message):
        calc.total_score(*args)
