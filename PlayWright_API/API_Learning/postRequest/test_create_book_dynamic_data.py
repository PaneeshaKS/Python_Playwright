from datetime import datetime, timedelta

from faker import Faker
from playwright.sync_api import Playwright


def test_create_book(playwright:Playwright):

    base_url = "https://restful-booker.herokuapp.com"
    request_context = playwright.request.new_context(base_url=base_url, ignore_https_errors=True)

    ## creating on object called faker

    faker = Faker()


    firstname = faker.first_name()
    lastname= faker.last_name()
    totalprice = faker.random_int(min=5000, max=10000)
    depositpaid = faker.boolean()
    checkin = datetime.now().strftime("%Y-%m-%d")
    checkout = (datetime.now() + timedelta(days=5)).strftime("%Y-%m-%d")
    additionalneeds = faker.word()

    request_body = {

            "firstname": firstname,
            "lastname": lastname,
            "totalprice": totalprice,
            "depositpaid": depositpaid,
            "bookingdates": {
                "checkin": checkin,
                "checkout": checkout
            },
            "additionalneeds": additionalneeds
        }

    response = request_context.post(base_url + "/booking", data=request_body)

    assert response.ok
    assert response.status == 200

    response_body = response.json()
    print(response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body

    booking = response_body["booking"]

    assert booking["firstname"] == firstname
    assert booking["lastname"] == lastname
    assert booking["additionalneeds"] == additionalneeds
    assert booking["depositpaid"] == depositpaid
    assert booking["bookingdates"]["checkin"] == checkin
    assert booking["bookingdates"]["checkout"] == checkout




    request_context.dispose()
