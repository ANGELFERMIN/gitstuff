import pytest


@pytest.mark.smoke
def test_firstProgram():
    print("Hello Angel !!!!")
@pytest.mark.xfail
def test_secondProgramCredictCard():
    print("Good morning !!!!")

def test_crossBrowser(crossBrowser):
    print(crossBrowser[0])