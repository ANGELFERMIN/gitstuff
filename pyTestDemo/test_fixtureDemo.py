import pytest

@pytest.mark.usefixtures("setup")
class Test_Example:

    def test_fitureDemo(self):
        print("I will ececute steps in fxtureDemo method")

    def test_fitureDemo1(self):
        print("I will ececute steps in fxtureDemo1 method")

    def test_fitureDemo2(self):
        print("I will ececute steps in fxtureDemo2 method")

    def test_fitureDemo3(self):
        print("I will ececute steps in fxtureDemo3 method")