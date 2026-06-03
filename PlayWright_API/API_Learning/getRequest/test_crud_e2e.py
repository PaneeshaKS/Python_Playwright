""""
Post = https://restful-booker.herokuapp.com/booking
Getfields = https://restful-booker.herokuapp.com/booking
GetbyID = https://restful-booker.herokuapp.com/booking/:id
Put = https://restful-booker.herokuapp.com/booking/:id
Patch = https://restful-booker.herokuapp.com/booking/:id
Delete = https://restful-booker.herokuapp.com/booking/:id
"""
import json
from idlelib.rpc import response_queue

import pytest
from playwright.sync_api import Playwright


## Base url
base_url = "https://restful-booker.herokuapp.com"

## Utility function
def read_json(file_path):
    file = open(file_path,"r")
    return json.load(file)

### Request context
@pytest.fixture(scope="session")
def request_context(playwright: Playwright):
    request_context = playwright.request.new_context(base_url=base_url, ignore_https_errors=True)
    yield request_context
    request_context.dispose()

## creating book
def test_create_book(request_context):
    data = read_json("C:\\Users\\paneek\\Desktop\\Python_Playwright\\PlayWright_API\\API_Learning\\testdata\\post_request_body.json")
    response = request_context.post(f"{base_url}/booking", data=data)
    assert response.status == 200, "Different response code printed"
    assert response.ok, "Post request failed"

    response_body = response.json()
    print(response_body)
    assert "bookingid" in response_body
    assert "booking" in response_body

    booking = response_body["booking"]
    assert booking["firstname"] == data["firstname"]
    assert booking["lastname"] == data["lastname"]
    assert booking["totalprice"] == data["totalprice"]
    assert booking["depositpaid"] == data["depositpaid"]
    assert booking["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]

    #Making the booking Id as a global variable so we can access in any other test method
    global booking_id
    booking_id = response_body["bookingid"]






### Get Booking details :- By ID, By name, By dates
def test_get_get_bookingBy_ID(request_context):
    response = request_context.get(f"{base_url}/booking/{booking_id}")

    assert response.status == 200, "Different response code printed"
    assert response.ok, "Get request failed"
    response_body = response.json()
    print(f"Booking details by {base_url}", response_body)

    assert "firstname" in response_body
    assert "lastname" in response_body

def test_get_get_bookingBy_name(request_context):

    name_params = {"firstname": "Jim", "lastname": "Brown"}
    #### Passing the query parameter
    response = request_context.get(f"{base_url}/booking", params=name_params)
    assert response.status == 200, "Different response code printed"
    assert response.ok, "Get request failed"
    response_body = response.json()
    print(f"Booking details by Firstname and lastname {name_params}", response_body)
    assert len(response_body) > 0
    for bid in response_body:
        assert "bookingid" in bid
        print(bid)


### Booking by dates
def test_get_get_booking_by_ID(request_context):

    date_params = {"checkin": "2014-03-13", "checkout": "2014-05-21"}
    #### Passing the query parameter
    response = request_context.get(f"{base_url}/booking", params=date_params)
    assert response.status == 200, "Different response code printed"
    assert response.ok, "Get request failed"
    response_body = response.json()
    print(f"Booking details by Firstname and lastname {date_params}", response_body)
    assert len(response_body) >= 0


### Generating the token
def test_create_token(request_context):
    data = read_json("C:\\Users\\paneek\\Desktop\\Python_Playwright\\PlayWright_API\\API_Learning\\testdata\\token_request_body.json")
    response = request_context.post(f"{base_url}/auth", data=data)

    response_body = response.json()
    print(response_body)
    assert response.status == 200, "Different response code printed"
    assert response.ok, "Create request failed"
    assert "token" in response_body
    global token
    token = response_body["token"]
    assert len(token) > 4


## Partial update using the Patch request
def test_partial_update(request_context):
    data = read_json("C:\\Users\\paneek\\Desktop\\Python_Playwright\\PlayWright_API\\API_Learning\\testdata\\patch_request_body.json")
    response = request_context.patch(f"{base_url}/booking/{booking_id}",
                                     data=data,
                                     headers= {"Cookie":f"token={token}"})

    assert response.status == 200, "Different response code printed"
    assert response.ok, "Patch request failed"

    response_body = response.json()
    print("Booking details by Firstname and lastname", response_body)
    assert "firstname" in response_body
    assert "lastname" in response_body

    for key in data.keys():
        assert key in response_body
        assert response_body[key] == data[key]


### full update using Put request

def test_full_update(request_context):
    data = read_json("C:\\Users\\paneek\\Desktop\\Python_Playwright\\PlayWright_API\\API_Learning\\testdata\\put_request_body.json")
    response = request_context.put(f"{base_url}/booking/{booking_id}",
                                    data = data,
                                    headers={"Cookie":f"token={token}"})
    assert response.status == 200, "Different response code printed"
    assert response.ok, "Put request failed"

    response_body = response.json()
    print(response_body)

    for key in data.keys():
        assert key in response_body
        assert response_body[key] == data[key]


## Deleting the booking
def test_delete_booking(request_context):
    response = request_context.delete(f"{base_url}/booking/{booking_id}", headers={"Cookie":f"token={token}"})
    assert response.status == 201, "Different response code printed"
    assert response.ok, "Delete request failed"


