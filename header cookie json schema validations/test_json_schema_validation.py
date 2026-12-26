#install pip install jsonschema
from urllib import response
from jsonschema import validate, ValidationError
from playwright.sync_api import sync_playwright,Playwright
#helper function to validate schema
def validate_json_schema(response_json,myschema):
    try:

        validate(instance=response_json,schema=myschema)
        print("Schema validation passed")
        return True
    except ValidationError as e:
        print("Schema validation error")
        return False







def test_validate_json_schema(playwright:Playwright):
    request_context = playwright.request.new_context()

    response=request_context.get("https://mocktarget.apigee.net/json")

    assert response.ok
    response_body=response.json()
    print(response_body)

    schema={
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
    }#schema generated from tool online convertor


    is_valid=validate_json_schema(response_body,schema)
    assert is_valid

    request_context.dispose()