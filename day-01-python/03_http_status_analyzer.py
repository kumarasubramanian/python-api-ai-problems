"""Exercise 3: Analyze multiple HTTP responses and count outcomes."""

status_codes: list[int] = [
    101, 200, 201, 301, 400,
    401, 404, 500, 503, 700
]
success_counter: int = 0
server_error_counter: int = 0

for status_code in status_codes:
    if 100 <= status_code <= 199:
        print(f"HTTP {status_code}: Informational")
    elif 200 <= status_code <= 299:
        print(f"HTTP {status_code}: Success")
        success_counter += 1
    elif 300 <= status_code <= 399:
        print(f"HTTP {status_code}: Redirection")
    elif 400 <= status_code <= 499:
        print(f"HTTP {status_code}: Client Error")
    elif 500 <= status_code <= 599:
        print(f"HTTP {status_code}: Server Error")
        server_error_counter += 1
    else:
        print(f"HTTP {status_code}: Invalid Status Code")

print(f"Total requests: {len(status_codes)}")
print(f"Successful requests: {success_counter}")
print(f"Server errors: {server_error_counter}")
