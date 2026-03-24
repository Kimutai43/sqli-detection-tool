import requests

def detect_waf(url, payload):
    normal = requests.get(f"{url}?input={payload}")
    encoded = requests.get(f"{url}?input={payload.replace(' ', '%20')}")

    if normal.status_code == 403 and encoded.status_code == 200:
        return True

    return False