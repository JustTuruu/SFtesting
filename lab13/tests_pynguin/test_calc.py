#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_7 = calc_.gpa(scores=[3, 0, 3.0])
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_1():
    var_58 = calc_.scholarship(gpa_val=True, credits=True, has_violation=False)
    assert var_58 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=var_58)


def test_2():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=1778.06)


def test_3():
    var_7 = calc_.letter_grade(score=80)
    assert var_7 == "B"


def test_4():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-132.88)


def test_5():
    var_7 = calc_.gpa(scores=[3, 0, 3.0])
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1476.47, credits=var_7, has_violation={771.61})


def test_6():
    var_7 = calc_.gpa(scores=[3, 0, 3.0])
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_15 = calc_.total_score(
        att=var_7, lab=False, quiz1=var_7, quiz2=var_7, exam=var_7
    )
    assert var_15 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_7():
    var_58 = calc_.scholarship(gpa_val=True, credits=True, has_violation=False)
    assert var_58 == 0


def test_8():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_58,
            credits=[],
            has_violation=b"\x01\xaf\x96\x05\xf4\x84\xb5s\xe2{\xff\xe0oG\t\x8dl",
        )


def test_9():
    with pytest.raises(ValueError):
        calc_.total_score(att=-569, lab=-1760.15, quiz1=-2586.15, quiz2=(), exam=True)


def test_10():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1136.11,
            lab=b"0\x1eLhIS'#\x8d\xe8\x82\xdb\x185",
            quiz1=var_58,
            quiz2=var_58,
            exam=complex(1699.9611, 1262.01333),
        )


def test_11():
    var_58 = calc_.scholarship(gpa_val=2, credits=2961.72, has_violation=[])
    assert var_58 == 0
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"d\xe0~\x03\x0e\\\xfeS\x19\t>")


def test_12():
    var_58 = calc_.scholarship(gpa_val=2, credits=2961.72, has_violation=[])
    assert var_58 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_58, lab=-2204.97, quiz1=True, quiz2=(), exam=var_58)


def test_13():
    var_58 = calc_.scholarship(gpa_val=2, credits=2961.72, has_violation=[])
    assert var_58 == 0
    var_70 = calc_.scholarship(gpa_val=var_58, credits=var_58, has_violation=698)
    assert var_70 == 0


def test_14():
    var_7 = calc_.gpa(scores={True})
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)
    var_32 = calc_.scholarship(gpa_val=True, credits=var_7, has_violation=var_7)
    assert var_32 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_32, lab=435, quiz1=var_7, quiz2=var_7, exam=())


def test_15():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"@\x9a\xe90f\x83\x99\xfe\x0c\x8aI(\x86#\xf59")


def test_16():
    var_58 = calc_.scholarship(gpa_val=2, credits=2961.72, has_violation=[])
    assert var_58 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_58, credits=-424, has_violation=var_58)


def test_17():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70
    var_68 = calc_.letter_grade(score=var_58)
    assert var_68 == "C"


def test_18():
    var_7 = calc_.gpa(scores=[3, 0, 3.0])
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_7, lab=var_7, quiz1=var_7, quiz2=1609.79, exam=var_7)


def test_19():
    var_58 = calc_.scholarship(gpa_val=2, credits=2961.72, has_violation=[])
    assert var_58 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_58, lab=True, quiz1=2640, quiz2=var_58, exam=None)


def test_20():
    var_7 = calc_.gpa(scores={0, False, 50})
    assert var_7 == pytest.approx(0.0, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(att=var_7, lab=var_7, quiz1=var_7, quiz2=False, exam=-451.53)


def test_21():
    var_7 = True
    var_47 = lambda *args, **kwargs: [-1575.75]
    with pytest.raises(ValueError):
        calc_.total_score(att=var_7, lab=var_7, quiz1=-2968, quiz2=var_47, exam=[3.4])


def test_22():
    var_7 = True
    var_49 = calc_.total_score(
        att=var_7, lab=var_7, quiz1=var_7, quiz2=var_7, exam=var_7
    )
    assert var_49 == 5
    with pytest.raises(ValueError):
        calc_.total_score(att=3.8, lab=var_7, quiz1=var_49, quiz2=3.0, exam=225)


def test_23():
    var_7 = False
    with pytest.raises(ValueError):
        calc_.total_score(att=var_7, lab=var_7, quiz1=var_7, quiz2=-1413.73, exam=[])


def test_24():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=4984.13, has_violation=None)
    assert var_58 == 70


def test_25():
    var_58 = calc_.scholarship(gpa_val=3.0, credits=False, has_violation=set())
    assert var_58 == 50


def test_26():
    var_58 = calc_.scholarship(gpa_val=3.4, credits=True, has_violation="")
    assert var_58 == 50


def test_27():
    var_58 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=None)
    assert var_58 == 50
