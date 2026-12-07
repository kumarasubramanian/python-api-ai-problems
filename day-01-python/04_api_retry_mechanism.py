"""Exercise 4: Simulate API retries with a while loop."""

api_name: str = "Order Management API"
max_attempts: int = 3
count: int = 0
status_codes: list[int] = [503, 503, 200]

print(f"Calling {api_name}")

while count < max_attempts:
    status_code: int = status_codes[count]
    count += 1

    print(f"Attempt {count}: HTTP {status_code}")

    if status_code == 200:
        print("API request successful!")
        break

    if count < max_attempts:
        print("Request failed. Retrying...")
else:
    print("Maximum attempts reached. API request failed.")
