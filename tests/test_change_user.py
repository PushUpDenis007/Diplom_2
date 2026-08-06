from api_client import UserApi as api
import pytest, allure 
from helpers import create_user_payload

@allure.feature("Проверка изменения данных юзера")
class TestChangeApi:

    @pytest.mark.parametrize(
        "test_id, get_new_value, field", [
            ("change_name", lambda: create_user_payload()["name"], "name"),
            ("change_password", lambda: create_user_payload()["password"], "password"),
            ("change_email", lambda: create_user_payload()["email"], "email")
        ]
    )
    @allure.title("Изменение данных авторизованного пользователя {test_id}")
    def test_change_auth_user_valid_data_200(self,user_setup,test_id, get_new_value, field):
        payload, access_token = user_setup
        new_value = get_new_value()
        response = api.patch_user({field:new_value},access_token)
        assert response.status_code == 200
        assert response.json().get("success") is True
        if not field == "password":
            assert response.json().get("user", {}).get(field) == new_value
        payload[field]=new_value

    @pytest.mark.parametrize(
        "test_id, get_new_value, field", [
            ("change_name", lambda: create_user_payload()["name"], "name"),
            ("change_password", lambda: create_user_payload()["password"], "password"),
            ("change_email", lambda: create_user_payload()["email"], "email")
        ]
    )
    @allure.title("Изменение данных неавторизованного пользователя {test_id}")
    def test_change_unauth_user_valid_data_401(self,test_id, get_new_value, field):
        new_value = get_new_value()
        response = api.patch_user(payload={field:new_value})
        assert response.status_code == 401
        assert response.json().get("success") is False

        
