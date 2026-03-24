import requests
import time
from concurrent.futures import ThreadPoolExecutor
from payloads import payloads, time_payloads
from crawler import get_forms
from ai_detector import analyze_response

# NEW IMPORTS
from bruteforce import test_login
from session_tester import test_session
from waf_detector import detect_waf


def test_payload(url, payload):
    try:
        start = time.time()
        response = requests.get(f"{url}?input={payload}", timeout=5)
        duration = time.time() - start

        severity = "low"

        # Error-based detection
        if "sql" in response.text.lower():
            severity = "high"

        # Time-based detection
        if duration > 4:
            severity = "high"

        # AI detection
        if analyze_response(response.text):
            severity = "medium"

        return {
            "endpoint": url,
            "payload": payload,
            "severity": severity,
            "response_time": round(duration, 2)
        }

    except:
        return {
            "endpoint": url,
            "payload": payload,
            "severity": "low",
            "response_time": 0
        }


def scan_url(url):
    results = []

    forms = get_forms(url)

    all_payloads = payloads + time_payloads

    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = []

        for payload in all_payloads:
            futures.append(executor.submit(test_payload, url, payload))

        for future in futures:
            results.append(future.result())

    return results


# 🔥 NEW: FULL SCAN FUNCTION (MAIN ENGINE)
def full_scan(url):
    final_results = {}

    # 1. SQL Injection scan
    final_results["sqli"] = scan_url(url)

    # 2. Session test
    final_results["session"] = test_session(url)

    # 3. WAF detection
    final_results["waf"] = detect_waf(url, "' OR 1=1 --")

    # 4. Bruteforce test (optional)
    final_results["bruteforce"] = test_login(
        url,
        "admin",
        ["admin", "password", "123456"]
    )

    # 5. Risk Score (NEW 🔥)
    score = 0

    if any(r["severity"] == "high" for r in final_results["sqli"]):
        score += 5

    if final_results["session"].get("session_vulnerable"):
        score += 2

    if final_results["waf"]:
        score += 1

    if final_results["bruteforce"]["status"] == "weak password":
        score += 2

    final_results["risk_score"] = min(score, 10)

    return final_results