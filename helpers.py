import random
import string
from api_client import UserApi

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def create_user_payload():
    email = f"{generate_random_string(10)}@yandex.ru"
    password = generate_random_string(10)
    username = generate_random_string(10)

    payload = {
        "email": email,
        "password": password,
        "name": username
    }
    return payload

def delete_user_from_db(payload):
    login_resp = UserApi.login_user({
        "email": payload["email"],
        "password": payload["password"]
    })
    if login_resp.status_code == 200:
        access_token = login_resp.json().get("access_token")
        UserApi.delete_user(access_token)