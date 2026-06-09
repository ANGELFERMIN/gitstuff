import pytest


@pytest.mark.smoke
@pytest.mark.skip
def test_firstProgram():
    mgs="Hello"
    assert mgs == "Hi",  "Test failed because are no the same"




def test_secondProgramCredictCard():
    a=4
    b=2
    assert a+1 == 6,  "Addition not match"
