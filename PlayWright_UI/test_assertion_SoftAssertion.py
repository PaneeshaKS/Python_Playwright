import pytest


def test_validate_title():
    expected = "abcd.com"
    actual = "abcd.com"

    ## approach 1
    # if actual == expected:
    #     print("Passed")
    # else:
    #     print("Failed")

    ## Approach 2
    assert actual == expected
    assert actual != expected
    assert expected != actual