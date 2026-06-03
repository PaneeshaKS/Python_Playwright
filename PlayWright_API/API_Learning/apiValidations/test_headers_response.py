from playwright.sync_api import Playwright

def test_headers_response(playwright:Playwright):
    request_context = playwright.request.new_context(
        ignore_https_errors=True
    )
    response = request_context.get("https://www.google.com/")

    assert response.status_text == "OK", "Put request failed"
    # assert response.ok, "Put request failed"
    assert response.status == 200, "Put request failed"

    ## extracting the headers
    headers = response.headers
    for key, values in headers.items():
        print(key, values)
        print(f"{key} ==> {values}")

    ## Validate specific headers
    print("Valu of the headerss content type =====>", headers.get("content-type"))
    assert "text/html" in headers.get("content-type"), "Put request failed"


    assert "gzip" == headers.get("content-encoding"), "Put request failed"

    ### validate specific headers presence
    assert "server" in headers

    assert "set-cookie" in headers

