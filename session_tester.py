import requests

def test_session(url):
    headers = {"Cookie": "user=admin"}
    response = requests.get(url, headers=headers)

    if "admin" in response.text.lower():
        return {"session_vulnerable": True}

    return {"session_vulnerable": False}