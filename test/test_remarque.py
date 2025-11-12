from pickletools import pyset

import pytest

from Remarque import remarque

@pytest.mark.parametrize("note", [7, 8, 9])
def test_rate_note_moins_10(note):
    assert remarque(note) == "غير ناجح"



def test_note_10():
    assert  remarque(10)=="مقبول"

def test_note_12():
    assert  remarque(12)=="جيد"

def test_note_13():
    assert  remarque(13)=="جيد"

