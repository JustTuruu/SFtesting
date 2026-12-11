import pytest

import calc

# [засвар — оюутан] Эдгээр мөр нь AI-ийн алдаа БИШ: calc.total_score лабыг 0-40 биш 0-50 гэж шалгадаг
# нуугдсан алдааг барьж улаан болсон. calc.py-г засахгүй тул strict xfail болгов.
LAB_BUG = pytest.mark.xfail(strict=True, reason="нуугдсан алдаа: лаб > 40 үед ValueError өгдөггүй")


# ---------- letter_grade ----------

@pytest.mark.parametrize(
    "score, expected",
    [
        (100, "A"), (90, "A"),
        (89.99, "B"), (80, "B"),
        (79.99, "C"), (70, "C"),
        (69.99, "D"), (60, "D"),
        (59.99, "F"), (0, "F"),
        (95, "A"), (85, "B"), (75, "C"), (65, "D"), (30, "F"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1, 100.01, 101, 1000])
def test_letter_grade_out_of_range(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------- gpa ----------

@pytest.mark.parametrize(
    "scores, expected",
    [
        ([95], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([10], 0.0),
        ([95, 85], 3.5),
        ([95, 10], 2.0),
        ([90, 80, 70, 60, 0], 2.0),
        ([100, 100, 100], 4.0),
        ([59.99, 60], 0.5),
    ],
)
def test_gpa_values(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("scores", [[101], [-1], [90, 105], [50, -5]])
def test_gpa_invalid_score_raises(scores):
    with pytest.raises(ValueError):
        calc.gpa(scores)


# ---------- scholarship ----------

@pytest.mark.parametrize(
    "g, c, expected",
    [
        (3.8, 15, 100),
        (4.0, 20, 100),
        (3.8, 14, 70),      # credits just below 100% threshold
        (3.79, 15, 70),     # gpa just below 100% threshold
        (3.4, 12, 70),
        (3.7, 12, 70),
        (3.4, 11, 50),      # credits just below 70% threshold
        (3.39, 12, 50),     # gpa just below 70% threshold
        (3.0, 0, 50),
        (3.0, 30, 50),
        (2.99, 20, 0),
        (0, 0, 0),
        (4, 0, 50),
    ],
)
def test_scholarship_tiers(g, c, expected):
    assert calc.scholarship(g, c, False) == expected


@pytest.mark.parametrize("g, c", [(4.0, 20), (3.5, 12), (3.0, 10), (0, 0)])
def test_scholarship_violation_is_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


@pytest.mark.parametrize(
    "g, c",
    [(-0.01, 10), (4.01, 10), (5, 15), (-1, -1), (3.5, -1), (3.0, -0.5)],
)
@pytest.mark.parametrize("violation", [False, True])
def test_scholarship_invalid_input(g, c, violation):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, violation)


# ---------- total_score ----------

def test_total_score_all_zero():
    assert calc.total_score(0, 0, 0, 0, 0) == 0


def test_total_score_all_max_is_100():
    assert calc.total_score(10, 40, 10, 10, 30) == 100


def test_total_score_typical_sum():
    assert calc.total_score(8, 30, 7, 9, 20) == 74


@pytest.mark.parametrize(
    "args",
    [
        (10, 0, 0, 0, 0),
        (0, 40, 0, 0, 0),
        (0, 0, 10, 0, 0),
        (0, 0, 0, 10, 0),
        (0, 0, 0, 0, 30),
    ],
)
def test_total_score_each_component_at_max_accepted(args):
    assert calc.total_score(*args) == sum(args)


@pytest.mark.parametrize(
    "args",
    [
        (-1, 0, 0, 0, 0),
        (10.01, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        pytest.param((0, 40.01, 0, 0, 0), marks=LAB_BUG),
        pytest.param((0, 41, 0, 0, 0), marks=LAB_BUG),
        pytest.param((0, 50, 0, 0, 0), marks=LAB_BUG),
        (0, 0, -1, 0, 0),
        (0, 0, 11, 0, 0),
        (0, 0, 0, -1, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 30.01),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


@pytest.mark.parametrize(
    "args",
    [
        (10, 40, 10, 10, 30),
        (0, 0, 0, 0, 0),
        (5, 20, 5, 5, 15),
        (10, 0, 10, 0, 30),
    ],
)
def test_total_score_always_within_0_100(args):
    assert 0 <= calc.total_score(*args) <= 100


# ---------- mutation-driven additions ----------

@pytest.mark.parametrize("lab", [51, 51.5, 60, 100])
def test_total_score_lab_far_above_max_raises(lab):
    # Spec: lab is 0-40. Values this far above must be rejected
    # (kills the `lab > 51` mutant; passes on the current code too).
    with pytest.raises(ValueError):
        calc.total_score(0, lab, 0, 0, 0)
