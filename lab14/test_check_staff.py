"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
import pytest

from check_staff import (check_accuracy, check_completeness, check_consistency, check_timeliness,
                         check_uniqueness, check_validity, k_anonymity)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []



def codes(found):
    return [(n, why.split()[0]) for n, why in found]


# ------------------------------------------------------------------ Uniqueness (U2)
def test_u2_same_id_for_different_person_flags_lower_row():
    rows = rows_of(row(), row(lastname="Дорж", firstname="Сүх", email="sukh.d@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_same_person_with_same_id_is_not_u2():
    # Нэг хүний хоёр мөр (жишээ нь өрөө өөр) — U2 биш; яг ижил биш тул U1 ч биш
    rows = rows_of(row(), row(room="305"))
    assert check_uniqueness(rows) == []


# ------------------------------------------------------------------ Completeness
@pytest.mark.parametrize("value", ["", "   ", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"])
def test_c1_required_placeholder_is_found(value):
    assert codes(check_completeness(rows_of(row(email=value)))) == [(2, "C1")]


@pytest.mark.parametrize("value", ["0", "-", " ", "мэдээлэл байхгvй"])
def test_c2_optional_placeholder_is_found(value):
    assert codes(check_completeness(rows_of(row(room=value)))) == [(2, "C2")]


def test_completeness_clean_row_and_empty_optional_are_not_flagged():
    # Сонголттой талбар хоосон байж болно (толь: ext_phone, room — заавал биш)
    rows = rows_of(row(), row(staff_id="S10002", ext_phone="", room=""))
    assert check_completeness(rows) == []


# ------------------------------------------------------------------ Validity
@pytest.mark.parametrize("kw, code", [
    ({"staff_id": "S1001"}, "V1"),
    ({"email": "a@b.edu; c@d.edu"}, "V2"),
    ({"email": "a@b.edu c@d.edu"}, "V2"),
    ({"email": "bold.b@example"}, "V3"),
    ({"email": "bold.b@@example.edu"}, "V3"),
    ({"ext_phone": "123"}, "V4"),
    ({"room": "30"}, "V5"),
    ({"hire_date": "2019/03/15"}, "V6"),
    ({"hire_date": "2026-13-01"}, "V6"),
    ({"hire_date": "2026-09-02"}, "V7"),
    ({"updated_at": "15.03.2026"}, "V8"),
])
def test_validity_violation_is_found(kw, code):
    assert codes(check_validity(rows_of(row(**kw)))) == [(2, code)]


@pytest.mark.parametrize("kw", [{}, {"room": "321а"}, {"hire_date": "2026-09-01"}, {"email": ""}])
def test_validity_clean_or_missing_value_is_not_flagged(kw):
    # hire_date = as-of өдөр зөвшөөрөгдөнө; хоосон email нь Completeness — Validity-д давхар тоолохгүй
    assert check_validity(rows_of(row(**kw))) == []


# ------------------------------------------------------------------ Consistency
@pytest.mark.parametrize("kw, code", [
    ({"firstname": "Бoлд"}, "K2"),          # латин 'o'
    ({"lastname": "Бaт"}, "K2"),            # латин 'a'
    ({"firstname": " Болд"}, "K1"),
    ({"lastname": "Бат  "}, "K1"),
    ({"job_title": "Багш нар"}, "K3"),
    ({"education": "магистр"}, "K4"),
    ({"education": "Master"}, "K4"),
    ({"education": "Магистр "}, "K4"),
])
def test_consistency_violation_is_found(kw, code):
    assert codes(check_consistency(rows_of(row(**kw)))) == [(2, code)]


@pytest.mark.parametrize("kw", [{}, {"lastname": "Бат-Эрдэнэ"}, {"firstname": "Өлзийбүрэн"}])
def test_consistency_clean_cyrillic_names_are_not_flagged(kw):
    assert check_consistency(rows_of(row(**kw))) == []


# ------------------------------------------------------------------ Accuracy
def test_a1_unknown_unit_id_is_found():
    assert codes(check_accuracy(rows_of(row(unit_id="U99")), UNITS)) == [(2, "A1")]


def test_a2_unit_name_mismatch_is_found():
    rows = rows_of(row(unit_name="Программ хангамжийн тэнхим"))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A2")]


def test_accuracy_matching_unit_is_not_flagged():
    rows = rows_of(row(), row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# ------------------------------------------------------------------ Timeliness
def test_t1_updated_before_2024_09_01_is_stale():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


@pytest.mark.parametrize("value", ["2024-09-01", "2026-03-01", "2019/03/15", ""])
def test_timeliness_boundary_and_bad_format_are_not_flagged(value):
    # 2024-09-01 яг зааг — хуучираагүй; формат буруу/хоосон бол Validity/Completeness-ийн асуудал
    assert check_timeliness(rows_of(row(updated_at=value))) == []


# ------------------------------------------------------------------ k-anonymity
def test_k_anonymity_returns_only_unique_combinations():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", job_title="Профессор"))
    assert k_anonymity(rows) == [4]
