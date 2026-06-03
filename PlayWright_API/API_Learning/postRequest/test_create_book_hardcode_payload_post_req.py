# from http.client import responses
# from urllib import response
from playwright.sync_api import Playwright, expect


def test_create_book(playwright: Playwright):
    base_url = "https://restful-booker.herokuapp.com"
    request_context = playwright.request.new_context(
        base_url=base_url,
        ignore_https_errors=True,
)
    post_body = {
    "firstname" : "Jim",
    "lastname" : "Brown",
    "totalprice" : 111,
    "depositpaid" : True,
    "bookingdates" : {
        "checkin" : "2018-01-01",
        "checkout" : "2019-01-01"
    },
    "additionalneeds" : "Breakfast"
}


    response = request_context.post(base_url + "/booking", data= post_body )



    ### validation
    assert response.ok
    assert response.status == 200

    ### to get the response body
    response_body = response.json()
    print(response_body)

    assert "bookingid" in response_body
    assert "booking" in response_body


    ### Data validatation
    booking =  response_body["booking"]
    assert booking["firstname"] == "Jim"
    assert booking["lastname"] == "Brown"
    assert booking["totalprice"] == 111
    assert booking["depositpaid"] == True

    ## Nested data validation
    assert booking["bookingdates"]["checkin"] == "2018-01-01"
    assert booking["bookingdates"]["checkout"] == "2019-01-01"

    ### Close the API Context
    request_context.dispose()

