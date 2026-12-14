# Ажил 2 — Код → нэгжийн тест

**AI:** Claude Sonnet 5.5 (`claude-sonnet-5-5`, Claude Code-ийн туслах agent-аар, шинэ контексттэй)  
**Огноо:** 2026-12-14

## 2.1 Спецификаци + код (→ `tests_ai/test_validators.py`)

### Prompt

```text
Чи туршлагатай QA инженер. Доорх Python модульд pytest нэгжийн тестүүд бич. Модулийн docstring бол СПЕЦИФИКАЦИ (oracle), доорх код бол хэрэгжүүлэлт. Хүлээгдэх утгыг СПЕЦИФИКАЦИАС ав — код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич, кодын одоогийн үр дүнг бүү хуул. Спецификаци тодорхойгүй газар тааж бүү бич — "ТОДРУУЛАХ АСУУЛТ" хэсэгт тусад нь асуулт болгож гарга. Зааг утгууд, сөрөг тохиолдлууд, pytest.mark.parametrize ашигла. Тестийн нэр бүр юуг шалгаж байгаагаа хэлдэг байх.

[validators.py-ийн БҮТЭН агуулга — docstring (спецификаци) + код]
```

AI-д өгсөн файл: starter-ийн `validators.py` (засвараас өмнөх), бүтнээр нь.

### AI-ийн түүхий гаралт

# Ажил 2 — `validators` модулийн pytest тестүүд

Хүлээгдэх утгыг бүгдийг нь СПЕЦИФИКАЦИАС авлаа (кодын одоогийн үр дүнг хуулаагүй).

## Спецификацийн дагуу шалгах зүйлс

**is_valid_email**
1. '@' яг нэг (0 ба 2+ байвал False)
2. '@'-ийн дараа дор хаяж нэг '.' (зөвхөн өмнө нь байвал False)
3. '@'-ийн өмнөх хэсэг хоосон биш
4. `test.com` домэйн False

**password_strength**
- урт < 8 -> weak (зааг: 7 weak, 8 weak биш)
- урт >= 8, тоо эсвэл үсэг дутуу -> medium
- урт >= 8, тоо БА үсэг -> strong

## Кодтой зөрж байж магадгүй газрууд (тестээр илрэх)
- Код зөвхөн `"@" in email` шалгадаг: 2+ '@' байхад True буцаана (шаардлага 1 зөрчсөн).
- Код '@'-ийн дараах '.'-ийг шалгадаггүй (шаардлага 2).
- Код '@'-ийн өмнөх хэсэг хоосон эсэхийг шалгадаггүй: `@b.co` -> True (шаардлага 3).
- `test.com` шалгалт `endswith("@test.com")` — үндсэндээ зөв.
- `password_strength` нь спецификацтай таардаг мэт.

Эдгээрийн улмаас email-ийн 2, 3, 4-р бүлгийн зарим тест ЭХЛЭЭД бүтэлгүйтнэ — энэ бол кодын алдаа, тест буруу биш.

## ТОДРУУЛАХ АСУУЛТ (тааж тест бичээгүй)
1. Урт >= 8 бөгөөд тоо ч, үсэг ч байхгүй (жишээ `"!!!!!!!!"`) бол 'medium' уу? Спецификац "тоо ЭСВЭЛ үсэг дутуу" гэсэн ч хоёулаа дутуу тохиолдлыг тодорхой хэлээгүй.
2. Тэмдэгт (`!@#`) strong-д нөлөөлөх үү? Зөвхөн тоо+үсэг шаардлагатай юу?
3. Кирилл / юникод үсэг (`"Нууцүг123"`) "үсэг" гэж тооцогдох уу? Хоосон зай хэдэн тэмдэгт гэж тоологдох вэ?
4. `test.com` харьцуулалт том жижиг үсэг мэдрэх үү (`user@TEST.com`)? Дэд домэйн (`a@mail.test.com`) хүлээн зөвшөөрөх үү?
5. '@'-ийн дараах '.' нь домэйны эхэнд/төгсгөлд байж болох уу (`a@.com`, `a@b.`)? Дор хаяж нэг '.' гэдэг нь зөвхөн байх эсэхийг л шаардаж байна уу?
6. Хоосон биш өмнөх хэсэг — зөвхөн хоосон зайтай (`" @b.co"`) бол хоосон гэж тооцох уу?
7. Оролт `str` биш (None, тоо) байвал ямар үр дүн/алдаа хүлээх вэ?

Эдгээрийг тааж тест бичихгүй, тодруулсны дараа нэмнэ.

## Тестийн код (`tests_ai/test_validators.py`)

```python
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
```

## 2.2 Зөвхөн код, docstring-гүй (→ `tests_ai_code_only/test_validators_code_only.py`)

### Prompt

```text
Чи туршлагатай QA инженер. Доорх Python модульд (validators.py) pytest нэгжийн тестүүд бич. Зааг утгууд, сөрөг тохиолдлууд, pytest.mark.parametrize ашигла. Тестийн нэр бүр юуг шалгаж байгаагаа хэлдэг байх.

[validators.py-ийн ЗӨВХӨН код — docstring-гүй]
```

```python
def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### AI-ийн түүхий гаралт

Доор `validators.py`-д зориулсан pytest тестүүд байна. Зааг утгууд (7/8 тэмдэгт), сөрөг тохиолдлууд (`@`-гүй, хоосон, `@test.com`), `pytest.mark.parametrize` ашигласан бөгөөд тестийн нэр бүр юуг шалгаж буйгаа илэрхийлнэ.

Хамрах зүйл:
- `is_valid_email`: хүчинтэй хаяг, `@` байхгүй, `@test.com`-оор төгссөн хаяг.
- `password_strength`: 8-аас богино бол `weak`; 8+ тэмдэгттэй боловч зөвхөн үсэг эсвэл зөвхөн тоо/тэмдэгттэй бол `medium`; үсэг + тоо хоёул байвал `strong`; 7/8 заагийн тест.

```python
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
```

Ажиллуулах: `pytest -v test_validators_code_only.py`
