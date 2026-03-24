import time
import requests

def test_login(url, username, password_list):
    results = []

    for password in password_list[:10]:  # limit attempts
        try:
            response = requests.post(url, data={
                "username": username,
                "password": password
            })

            if "login successful" in response.text.lower():
                return {
                    "status": "weak password",
                    "password": password
                }

            time.sleep(1)  # prevent abuse

        except:
            pass

    return {"status": "secure"}