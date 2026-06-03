
import pytest


#pytest .\test_markers.py -s -v -k login  (((( -k is used to execute specific test function)))
#pytest .\test_markers.py -s -v -k "not login"


#### pytest .\test_markers.py -s -v -m smoketest

"""
@pytest.mark.functional
def test_login():
    print("test_login")

@pytest.mark.smoketest
def test_homepage():
    print("test_homepage")

@pytest.mark.functional
def test_compose_email():
    print("test_compose_email")

@pytest.mark.smoketest
def test_sent_mail():
    print("test_sent_mail")


@pytest.mark.skip
def test_skiptest():
    print("test_skiptest")

@pytest.mark.xfail
def test_fail():
    print("test_fail")

@pytest.mark.skipif(False, reason="skip test")
def test_conditional():
    print("test_conditional")
    assert True == False


"""

#### Parameterize maker
#
# def get_data():
#     return [
#         ("abcd@gmail.com","67jgdfj"),
#         ("abc343d@gmail.com", "67jdxasgdfj"),
#         ("abfscd@gmail.com", "67jewdsgdfj"),
#         ("abf452escd@gmail.com", "67jewevfytdsgdfj"),
#         ("ab54fscd@gmail.com", "67jewddasasasgdfj"),
#         ("abcddws@gmail.com", "6swefer7jgdfj")
#     ]

#@pytest.mark.parametrize("usrname,pwd", get_data())
@pytest.mark.parametrize("usrname,pwd", [("awrbcd","abcdscsdd"),("absdcd","abcddssd"),("abscscd","abcdfdds")])
def test_login(usrname,pwd):
    print("test_login")