import pytest
#(scope="session")
@pytest.fixture
def pre_install():
    print("Pre-Install")
    yield
    print("exiting from browser")
