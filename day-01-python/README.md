# Day 1 — Python Programming Fundamentals

Part of my AI & API Solutions Engineer career transition. These exercises build Python coding fluency using practical API engineering scenarios.

## Exercise index

| # | Problem statement | Python solution | Concepts |
|---|---|---|---|
| 01 | [API Service Information](#01-api-service-information) | [View code](01_api_service_info.py) | Variables, type hints, strings |
| 02 | [HTTP Status Classifier](#02-http-status-classifier) | [View code](02_http_status_classifier.py) | Conditions, chained comparisons |
| 03 | [HTTP Status Analyzer](#03-http-status-analyzer) | [View code](03_http_status_analyzer.py) | Lists, loops, counters |
| 04 | [API Retry Mechanism](#04-api-retry-mechanism) | [View code](04_api_retry_mechanism.py) | While loops, break, while...else |

## 01. API Service Information

**Problem:** Declare typed variables for an API name (Order Management API), version (1.0), HTTP status (200), response time (125.5 ms), and active flag (True). Print each value using f-strings, convert milliseconds to seconds, and print the API name in uppercase.

**Expected output:**

```text
API name: Order Management API
Version: 1.0
Status Code: 200
Response time: 125.5 ms
Active: True
Response time in seconds: 0.1255
Uppercase API name: ORDER MANAGEMENT API
```

[Python solution](01_api_service_info.py)

## 02. HTTP Status Classifier

**Problem:** Given an integer HTTP status code, classify it using if, elif, else and chained comparisons.

| Range | Classification |
|---|---|
| 100–199 | Informational |
| 200–299 | Success |
| 300–399 | Redirection |
| 400–499 | Client Error |
| 500–599 | Server Error |
| Other | Invalid Status Code |

For input 503, print `HTTP 503: Server Error`. Try 200, 302, 404 and 700 as additional test cases.

[Python solution](02_http_status_classifier.py)

## 03. HTTP Status Analyzer

**Problem:** Given a list of HTTP status codes, iterate through it, classify each code using the rules from Exercise 02, and count successful responses and server errors. Print total requests using len().

**Input:** `[101, 200, 201, 301, 400, 401, 404, 500, 503, 700]`

**Expected summary:**

```text
Total requests: 10
Successful requests: 2
Server errors: 2
```

[Python solution](03_http_status_analyzer.py)

## 04. API Retry Mechanism

**Problem:** Simulate successive responses from an Order Management API. Retry failed requests up to three attempts, stop immediately on HTTP 200, print retry messages only when another attempt remains, and report exhaustion using `while...else`.

**Input:** `[503, 503, 200]`

**Expected output:**

```text
Calling Order Management API
Attempt 1: HTTP 503
Request failed. Retrying...
Attempt 2: HTTP 503
Request failed. Retrying...
Attempt 3: HTTP 200
API request successful!
```

| Test input | Expected result |
|---|---|
| `[200, 503, 503]` | Success on attempt 1 |
| `[503, 200, 503]` | Success on attempt 2 |
| `[503, 503, 200]` | Success on attempt 3 |
| `[503, 503, 503]` | Maximum attempts reached |

The loop's `else` runs when the condition becomes false normally, but is skipped when `break` executes. This simulation assumes enough status codes for the configured maximum attempts; production retries also require retryable-error classification, backoff and idempotency considerations.

[Python solution](04_api_retry_mechanism.py)

## Syntax notes: iteration

```python
for code in status_codes:
    print(code)  # value

for i in range(len(status_codes)):
    print(i, status_codes[i])  # index and indexed value

for i, code in enumerate(status_codes):
    print(i, code)  # index and value
```

Use snake_case for variables, four spaces for indentation, colons after control-flow headers, and += 1 to increment counters.

## Run locally

Requires Python 3.9+; no third-party dependencies.

```bash
python 01_api_service_info.py
python 02_http_status_classifier.py
python 03_http_status_analyzer.py
python 04_api_retry_mechanism.py
```

## Learning status

Exercises 1–4 completed in practice. Solutions are lightly cleaned up for readability. Exercise 1 includes the seconds conversion; Exercise 4 uses a refactored while loop with early termination and retry exhaustion handling. Next topic: dictionaries.
