"""Exercise 1: Display API service information using typed variables."""

api_name: str = "Order Management API"
version: str = "1.0"
status_code: int = 200
response_time: float = 125.5
active: bool = True

print(f"API name: {api_name}")
print(f"Version: {version}")
print(f"Status Code: {status_code}")
print(f"Response time: {response_time} ms")
print(f"Active: {active}")
print(f"Response time in seconds: {response_time / 1000}")
print(f"Uppercase API name: {api_name.upper()}")
