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

def test_note_14():
    assert  remarque(14)=="جيد جيدا"

def test_note_15():
    assert  remarque(15)=="جيد جيدا"