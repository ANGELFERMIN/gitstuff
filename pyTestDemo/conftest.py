import pytest


@pytest.fixture(scope="class")
def setup():
    print("I will be executing first")
    yield
    print("I will execute last")



@pytest.fixture()
def dataLoad():
    print("User profile data is being create")
    return ["Angel","fermin","angelfermin14@gmail.com"]

@pytest.fixture(params=[("chrome", "Angel"),("FireFox", "Fermin"),("IE","yapa")])
def crossBrowser(request):

    return request.param