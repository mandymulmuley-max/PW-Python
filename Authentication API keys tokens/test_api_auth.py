# Ctrl +alt +L alignment in pycharm code
import base64

import pytest
from playwright.sync_api import Playwright


# basic Authentcation
# usernm= user
# passwrd =pass

def test_basic_auth(playwright: Playwright):
    request_context = playwright.request.new_context()

    # function to decode unam and pass
    credentials = base64.b64encode(b"user:pass").decode("utf-8")

    response = request_context.get("https://httpbin.org/basic-auth/user/pass",
                                   headers={"Authorization": f"Basic {credentials}"}
                                   )
    assert response.status == 200
    response_body = response.json()
    print("Response body:", response_body)

    request_context.dispose()
