import httpx
from tools.fakers import get_random_email

users_payload = {
    "email": get_random_email(),
    "password": "string",
    "lastName": "string",
    "firstName": "string",
    "middleName": "string"
}

user_response = httpx.post('http://localhost:8000/api/v1/users', json=users_payload)

print(user_response.status_code)
print(user_response.json())
