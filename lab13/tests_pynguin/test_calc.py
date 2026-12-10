#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_77 = calc_.scholarship(gpa_val=3.4, credits=2003, has_violation=set())
    assert var_77 == 70
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_1():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b'"\xf0{\x94T5H!<\x0f\x9aQ\x97/l')


def test_2():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0


def test_3():
    var_62 = calc_.letter_grade(score=3.8)
    assert var_62 == "F"


def test_4():
    var_34 = calc_.gpa(scores=b"aK\x13")
    assert var_34 == pytest.approx(2.0, abs=0.01, rel=0.01)


def test_5():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    var_81 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=True, exam=var_77
    )
    assert var_81 == 1


def test_6():
    var_77 = calc_.scholarship(gpa_val=4, credits=2861, has_violation=None)
    assert var_77 == 100
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=False
        )


def test_7():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    var_91 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_91 == 0
    var_93 = abs
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1511.2,
            lab=b"\x99:}\xc5\xbb.\x8b\xab{.",
            quiz1=(),
            quiz2=set(),
            exam=var_93,
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"U\xd3EG\xd1)\xfd\x17P\x1f\xd2\x96$\x01\x1a~\x11m")


def test_9():
    var_77 = 9
    var_100 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_100 == 45
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=var_77, credits=var_100, has_violation=complex(3731.2, -2602.139)
        )


def test_10():
    var_77 = calc_.scholarship(gpa_val=3.4, credits=2003, has_violation=set())
    assert var_77 == 70
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-1482.5)


def test_11():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    var_91 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_91 == 0
    var_92 = calc_.letter_grade(score=var_77)
    assert var_92 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-27.19, credits=var_91, has_violation=(2486, 430.56, 1622.46)
        )


def test_12():
    var_77 = calc_.scholarship(gpa_val=True, credits=False, has_violation=1894)
    assert var_77 == 0


def test_13():
    var_0 = False
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_0, lab=-326.56, quiz1="ve#z`w+p'i;-=fr9+cA", quiz2=var_0, exam=(0,)
        )


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"FD\x17\x8d\xfe^\xc6R")


def test_15():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True, lab=var_77, quiz1=var_77, quiz2=3512, exam=b"B\x0b\xd6cY"
        )


def test_16():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    var_91 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_91 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_91,
            lab=1492.68,
            quiz1=var_77,
            quiz2=complex(3559.07, 2571.347),
            exam=complex(1618.0, 3894.238),
        )


def test_17():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_77, lab=var_77, quiz1=-1011, quiz2=var_77, exam=hash)


def test_18():
    var_77 = calc_.scholarship(gpa_val=1, credits=False, has_violation=None)
    assert var_77 == 0
    var_91 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_91 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=var_77, credits=-304, has_violation=var_91)


def test_19():
    var_77 = 10
    var_119 = calc_.total_score(
        att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=var_77
    )
    assert var_119 == 50
    var_120 = calc_.scholarship(gpa_val=True, credits=var_77, has_violation={})
    assert var_120 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_120, lab=var_120, quiz1=762.04, quiz2=True, exam=set()
        )


def test_20():
    var_77 = 9
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_77, lab=var_77, quiz1=var_77, quiz2=-5497.08, exam={False}
        )


def test_21():
    var_77 = 2
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=-486.88
        )


def test_22():
    var_77 = 10
    with pytest.raises(ValueError):
        calc_.total_score(att=var_77, lab=var_77, quiz1=var_77, quiz2=var_77, exam=2903)


def test_23():
    var_77 = calc_.scholarship(gpa_val=3, credits=2243.16, has_violation={})
    assert var_77 == 50


def test_24():
    var_77 = calc_.scholarship(gpa_val=3.4, credits=2003, has_violation=set())
    assert var_77 == 70


def test_25():
    var_77 = calc_.scholarship(gpa_val=4, credits=2861, has_violation=None)
    assert var_77 == 100


@pytest.mark.xfail(strict=True)
def test_26():
    var_77 = calc_.scholarship(gpa_val=3.8, credits=False, has_violation=0)
    assert var_77 == 50
    var_105 = float
    calc_.letter_grade(score=var_105)
