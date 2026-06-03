import base64

from playwright.sync_api import Playwright
import pytest

""""
## Basic authentication
## Username = user, Password = pass
def test_basic_auth(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)

    ## First have to encode and decode the credentials
    credentials  = base64.b64encode(b"user:pass").decode("utf-8")

    response = request_context.get("https://httpbin.org/basic-auth/user/pass", headers={"Authorization": f"Basic {credentials}"})

    assert response.status == 200
    response_body = response.json()
    print(response_body)

    request_context.dispose()


#### Basic authentication-2
## username = admin, password = admin, url = https://the-internet.herokuapp.com/basic_auth

def test_basic_auth(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)

    ## First have to encode and decode the credentials
    credentials  = base64.b64encode(b"admin:admin").decode("utf-8")

    response = request_context.get("https://the-internet.herokuapp.com/basic_auth", headers={"Authorization": f"Basic {credentials}"})

    assert response.status == 200
    response_body = response.text()
    print(response_body)

    request_context.dispose()


### 3) Token or bearer Authentication

def test_bearer_token_auth_github_repo(playwright:Playwright):
    token = "pmn"

    request_context = playwright.request.new_context(ignore_https_errors=True)

    response = request_context.get("https://api.github.com/user/repos", headers={"Authorization": f"Bearer {token}"})

    assert response.status == 200

    response_body = response.json()
    print(response_body)



### 4) Token or bearer Authentication

def test_bearer_token_auth_github_repo(playwright:Playwright):
    token = "ujjj"

    request_context = playwright.request.new_context(ignore_https_errors=True)

    response = request_context.get("https://api.github.com/user", headers={"Authorization": f"Bearer {token}"})

    assert response.status == 200

    response_body = response.json()
    print(response_body)

"""

#### 5) API Key Authentication  (https://api.openweathermap.org/data/2.5/weather?q={city name}&appid={API key})
def test_api_key_auth1(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)
    api_query = {
        "q" : "Delhi",
        "appid" : "660379367bed4984fbd6448b4810088a"}

    response = request_context.get("https://api.openweathermap.org/data/2.5/weather",
                                   params=api_query)

    assert response.status == 200
    response_body = response.json()
    print(response_body)

### API Key Authentication
def test_api_key_auth2(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)
    api_query = {
        "q" : "Delhi",
        "key" : "59f38ebe55d5436ca0552856250606"}

    response = request_context.get("https://api.weatherapi.com/v1/current.json",
                                   params=api_query)

    assert response.status == 200
    response_body = response.json()
    print(response_body)


#### OAUTH2 Authentication
def test_oauth2_auth(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)

    """"
    1) From the following applicaion get the client ID and secret
    https://imgur.com
    
    2) Send the POST request to get the token
    POST https://api.imgur.com/oauth2/token
    Client ID:
    Client Secret:
    token url
    redirect urlgrant url
    authorization Code
    
    We will get the token once POST request is succesfull
    
    3) Use the 
    """
    ## Step -2
    client_id = "<KEY>"
    client_secret = "<KEY>"
    direct_uri = "https://www.getpostman.com/oauth2/authorize"
    grant_type = "authorization_code"
    authorization_code = "<PASSWORD>"


    ## Step-3 Send POST request to get the access token
    token_response = request_context.post(
        "https://api.imgur.com/oauth2/token",
        form = {
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": grant_type,
            "code": authorization_code,
            "redirect_url":direct_uri
        }
    )

    ## Step-4 : Validate token response

    assert token_response.status == 200
    token_data = token_response.json()
    access_token = token_data("access_token")
    print(access_token)

    assert access_token is not None

    ## Step-5 : use Access token to make the Authentication get request

    image_response = request_context.get("https://api.imgur.com/3/account/me/image",
                                         headers={"Authorization": f"Bearer {access_token}"})

    ## Step -6 : Validate Image API Response
    assert image_response.status == 200, f"Image API Call failed {image_response.text()}"
    print(image_response.json())


    ## sTEP 7 : cleanup
    request_context.dispose()


