import pytest

from validators import is_valid_email, password_strength


# ---------- is_valid_email ----------

@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b",
        "user@test.org",
        "user@mail.test.com",
    ],
)
def test_is_valid_email_returns_true_for_address_with_at_sign_and_allowed_domain(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize("email", ["userexample.com", "", "plainstring"])
def test_is_valid_email_returns_false_when_at_sign_is_missing(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", ["user@test.com", "@test.com"])
def test_is_valid_email_returns_false_for_blocked_test_com_domain(email):
    assert is_valid_email(email) is False


# ---------- password_strength ----------

@pytest.mark.parametrize(
    "pw", ["", "a", "abc1234", "1234567", "Abc123!", "!@#$%^&"]
)
def test_password_strength_is_weak_when_shorter_than_8_characters(pw):
    assert password_strength(pw) == "weak"


@pytest.mark.parametrize("pw", ["abcdefgh", "12345678", "ABCDEFGH", "!!!!!!!!"])
def test_password_strength_is_medium_when_8_chars_without_both_letters_and_digits(pw):
    assert password_strength(pw) == "medium"


@pytest.mark.parametrize("pw", ["abcdefg1", "1abcdefg", "Passw0rd", "a1" * 20])
def test_password_strength_is_strong_when_8_plus_chars_with_letter_and_digit(pw):
    assert password_strength(pw) == "strong"


def test_password_strength_boundary_7_chars_with_letter_and_digit_is_still_weak():
    assert password_strength("abcdef1") == "weak"


def test_password_strength_boundary_8_chars_with_letter_and_digit_is_not_weak():
    assert password_strength("abcdefg1") == "strong"


@pytest.mark.parametrize("pw", ["", "abcdefgh", "abcdefg1"])
def test_password_strength_returns_only_one_of_the_three_known_labels(pw):
    assert password_strength(pw) in {"weak", "medium", "strong"}
