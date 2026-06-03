### we have to install the plugin <pip install jsonschema>
from jsonschema import validate, ValidationError
from playwright.sync_api import Playwright


### Helper function to validate the schema
def validate_schema(response_json, myschema):
    try:
        validate(instance = response_json, schema = myschema)
        print("Schema validated")
        return True
    except ValidationError as e:
        print(e)
        return False




def test_json_schema_validation(playwright:Playwright):

    request_context = playwright.request.new_context(ignore_https_errors=True)

    response =  request_context.get("https://mocktarget.apigee.net/json")

    assert response.ok
    response_body = response.json()
    print(response_body)


###### JSON Schema for the response body (https://transform.tools/json-to-json-schema)
    schema = {
  "$schema": "http://json-schema.org/draft-07/schema#",
  "title": "Generated schema for Root",
  "type": "object",
  "properties": {
    "firstName": {
      "type": "string"
    },
    "lastName": {
      "type": "string"
    },
    "city": {
      "type": "string"
    },
    "state": {
      "type": "string"
    }
  },
  "required": [
    "firstName",
    "lastName",
    "city",
    "state"
  ]
}
    status = validate_schema(response_body, schema)
    assert status

    request_context.dispose()