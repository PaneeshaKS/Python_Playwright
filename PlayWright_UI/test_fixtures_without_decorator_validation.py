import pytest

### Fixture with Scope = Function (setup_function)
def setup_function(function):
    print("setpu_function_ Launching browser")
### Fixture with Scope = Function (teardownfg_function)
def teardown_function(function):
    print("teardown_function_ closing browser")


def test_logintest():
    print("Login Test")

def test_registrationtest():
    print("Registration Test")