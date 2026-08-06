import pytest
import os, subprocess
from helpers import create_user_payload, delete_user_from_db
from api_client import UserApi

@pytest.fixture
def user_setup():

    payload=create_user_payload()
    response = UserApi.create_user(payload)
    access_token = response.json().get("accessToken")
    yield payload, access_token
    delete_user_from_db(payload)
