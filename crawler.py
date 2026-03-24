import requests
from bs4 import BeautifulSoup

def get_forms(url):
    forms = []
    try:
        res = requests.get(url, timeout=5)
        soup = BeautifulSoup(res.text, "html.parser")

        for form in soup.find_all("form"):
            action = form.get("action")
            method = form.get("method", "get").lower()

            inputs = []
            for input_tag in form.find_all("input"):
                name = input_tag.get("name")
                if name:
                    inputs.append(name)

            forms.append({
                "action": action,
                "method": method,
                "inputs": inputs
            })
    except:
        pass

    return forms