import pytest


# Fixtures
@pytest.fixture
def pre_Work():
    print("Browser Setup")


def test_health_check(pre_install):
    print("Test Health Check")

def test_second_check(pre_Work):
    print("Test Second Check")

def test_third_check(pre_install):
    print("Test Third Check")

