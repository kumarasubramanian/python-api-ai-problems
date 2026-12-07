"""Exercise 2: Classify a single HTTP status code."""

status_code: int = 503

if 100 <= status_code <= 199:
    print(f"HTTP {status_code}: Informational")
elif 200 <= status_code <= 299:
    print(f"HTTP {status_code}: Success")
elif 300 <= status_code <= 399:
    print(f"HTTP {status_code}: Redirection")
elif 400 <= status_code <= 499:
    print(f"HTTP {status_code}: Client Error")
elif 500 <= status_code <= 599:
    print(f"HTTP {status_code}: Server Error")
else:
    print(f"HTTP {status_code}: Invalid Status Code")
