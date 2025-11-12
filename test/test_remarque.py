from pickletools import pyset

import pytest

from Remarque import remarque

@pytest.mark.parametrize("note", [7, 8, 9])
def test_rate_note_moins_10(note):
    assert remarque(note) == "غير ناجح"



def test_note_10():
    assert  remarque(10)=="مقبول"


@pytest.mark.parametrize("note", [12, 13])
def test_rate_note_12_OR_13(note):
    assert remarque(note) == "جيد"

@pytest.mark.parametrize("note", [14, 15])
def test_rate_note_14_OR_15(note):
    assert remarque(note) =="جيد جيدا"


def test_note_16():
    assert  remarque(16)=="ممتاز"

def test_note_17():
    assert  remarque(17)=="ممتاز"

def test_note_18():
    assert  remarque(18)=="ممتاز"
