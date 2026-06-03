from http.client import responses

from playwright.sync_api import Playwright


def test_cookies_handling(playwright:Playwright):
    request_context = playwright.request.new_context(ignore_https_errors=True)

    response = request_context.get("https://google.com/")

    assert response.ok, "Put request failed"
    assert response.status == 200, "Put request failed"

    cookies = request_context.storage_state()['cookies']
    print(cookies)

    ### Extracting all the cookies
    for c in cookies:
        print(f"{c['name']} === >> {c['value']}  === >> {c['domain']}")

    ## verifying the specific cookies
    aec_cookies = None
    for c in cookies:
        if c['name'] == 'AEC':
            aec_cookies = c
            break
    assert aec_cookies is not None, "AEC cookie not found"

    ### printing details of AEC cookie
    print(aec_cookies['name'])
    print(aec_cookies['value'])
    print(aec_cookies['domain'])
    print(aec_cookies['path'])
    print(aec_cookies['secure'])
