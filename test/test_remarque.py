from pickletools import pyset

import pytest

from Remarque import remarque

@pytest.mark.parametrize("note", [7, 8, 9])
def test_rate_note_moins_10(note):
    assert remarque(note) == "غير ناجح"



@pytest.mark.parametrize("note", [10, 11])
def test_rate_note_11_OR_10(note):
    assert remarque(note) == "مقبول"


@pytest.mark.parametrize("note", [12, 13])
def test_rate_note_12_OR_13(note):
    assert remarque(note) == "جيد"

@pytest.mark.parametrize("note", [14, 15])
def test_rate_note_14_OR_15(note):
    assert remarque(note) =="جيد جيدا"

@pytest.mark.parametrize("note", [16, 17,18])
def test_rate_note_plus_16(note):
    assert remarque(note) =="ممتاز"

