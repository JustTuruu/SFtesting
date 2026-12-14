import pytest

from validators import is_valid_email, password_strength


# ---------- is_valid_email: зөв хэлбэр ----------
@pytest.mark.parametrize("email", [
    "user@example.com",
    "a@b.co",
    "a@b.c",
    "first.last@mail.example.org",
    "x@sub.domain.mn",
])
def test_email_valid_returns_true(email):
    assert is_valid_email(email) is True


# ---------- 1. '@' яг нэг ----------
@pytest.mark.parametrize("email", ["userexample.com", "plainstring", ""])
def test_email_without_at_is_invalid(email):
    assert is_valid_email(email) is False


@pytest.mark.parametrize("email", [
    "a@@b.co",
    "a@b@c.co",
    "a@b.co@",
    "@@b.co",
])
def test_email_with_more_than_one_at_is_invalid(email):
    assert is_valid_email(email) is False


# ---------- 2. '@'-ийн дараа '.' ----------
@pytest.mark.parametrize("email", [
    "user@localhost",
    "a@b",
    "a.b@c",          # '.' зөвхөн '@'-ийн өмнө байна
    "user@",
])
def test_email_domain_without_dot_is_invalid(email):
    assert is_valid_email(email) is False


# ---------- 3. '@'-ийн өмнөх хэсэг хоосон биш ----------
@pytest.mark.parametrize("email", ["@b.co", "@example.com"])
def test_email_empty_local_part_is_invalid(email):
    assert is_valid_email(email) is False


# ---------- 4. test.com домэйн ----------
@pytest.mark.parametrize("email", ["user@test.com", "a@test.com", "john.doe@test.com"])
def test_email_test_com_domain_is_rejected(email):
    assert is_valid_email(email) is False


def test_email_similar_domain_not_test_com_is_accepted():
    # test.com-той төстэй боловч өөр домэйн
    assert is_valid_email("user@mytest.com") is True
    assert is_valid_email("user@test.com.mn") is True


# ---------- password_strength: weak (урт < 8) ----------
@pytest.mark.parametrize("pw", ["", "a", "1", "a1", "abc123", "abcd123", "1234567", "abcdefg"])
def test_password_shorter_than_8_is_weak(pw):
    assert password_strength(pw) == "weak"


def test_password_length_7_with_digit_and_letter_is_still_weak():
    assert len("abcde12") == 7
    assert password_strength("abcde12") == "weak"


# ---------- зааг: урт яг 8 ----------
def test_password_length_exactly_8_letters_and_digits_is_strong():
    assert len("abcdef12") == 8
    assert password_strength("abcdef12") == "strong"


# ---------- medium ----------
@pytest.mark.parametrize("pw", [
    "abcdefgh",      # зөвхөн үсэг
    "ABCDEFGH",
    "abcdefghijkl",
    "12345678",      # зөвхөн тоо
    "1234567890123",
])
def test_password_8plus_only_letters_or_only_digits_is_medium(pw):
    assert password_strength(pw) == "medium"


# ---------- strong ----------
@pytest.mark.parametrize("pw", [
    "Passw0rd",
    "abcd1234",
    "1234abcd",
    "a1234567",
    "1bcdefgh",
    "LongPassword123456",
])
def test_password_8plus_with_digit_and_letter_is_strong(pw):
    assert password_strength(pw) == "strong"


# ---------- Оюутны нэмсэн: спецификаци тодорхойгүй тохиолдлууд (README-ийн шийдвэрийн хүснэгт) ----------
@pytest.mark.parametrize("email", ["A@TEST.COM", "user@Test.Com"])
def test_email_test_com_domain_is_rejected_case_insensitively(email):
    # Домэйн нэр том/жижиг үсэг ялгадаггүй (RFC 4343) тул TEST.COM = test.com
    assert is_valid_email(email) is False


def test_email_dot_right_after_at_satisfies_spec_rule_2():
    # Дүрэм 2 нь зөвхөн '@'-ийн дараа '.' байхыг шаарддаг — "a@.com" үүнийг хангана.
    # Домэйн '.'-ээр эхэлж болох эсэхийг спецификаци хэлээгүй тул шинэ дүрэм зохиохгүй.
    assert is_valid_email("a@.com") is True
