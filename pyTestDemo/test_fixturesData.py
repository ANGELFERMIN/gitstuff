import pytest


@pytest.mark.usefixtures("dataLoad")
class Test_Example2:

    def test_editProfile(self, dataLoad):
        print(dataLoad[0])
        print(dataLoad[1])
        print(dataLoad[2])
