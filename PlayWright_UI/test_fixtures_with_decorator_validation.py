import pytest

@pytest.fixture(scope="module")
def setup():
    print("Establising DB connection")
    yield
    print("Closing DB connection")

@pytest.fixture(scope="function")
def beforetest():
    print("Launching browser connection")
    yield
    print("Closing browser connection")


## First Approach ###
"""         
def test_login(beforetest,setup):
    print("Login test")


def test_homepage(beforetest,setup):
    print("Homepage test")
"""

## Second Approach
@pytest.mark.usefixtures("setup","beforetest")
def test_login():
    print("Login test")
@pytest.mark.usefixtures("setup","beforetest")
def test_login():
    print("Login test")


def test_homepage():
    print("Homepage test")
