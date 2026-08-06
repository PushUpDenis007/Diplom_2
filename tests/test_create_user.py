from helpers import create_user_payload, delete_user_from_db
from api_client import UserApi as api
import pytest, allure

@allure.feature("Проверка создания юзера")
class TestUserApi:

    @allure.title("Позитивный создание юзера")
    def test_create_user_valid_data_200(self): #курьера можно создать;
        payload=create_user_payload()
        try:
            response = api.create_user(payload)
            assert response.status_code == 200
            assert response.json().get("success") is True #успешный запрос возвращает {"success":true};
        finally:
            delete_user_from_db(payload)

    @allure.title("Создание дубликата юзера")
    def test_create_user_duplicate_data_409(self, user_setup): #нельзя создать двух одинаковых юзеров;
        payload =user_setup[0]
        try:
            response = api.create_user(payload)
            assert response.status_code == 403
            assert "User already exists" in response.json().get("message")
        finally:
            if response.status_code == 201:
                delete_user_from_db(payload)        

    @pytest.mark.parametrize(
        "test_id, modify_payload", [
            ("missing_name", lambda d: d.pop("name")),
            ("missing_password", lambda d: d.pop("password")),
            ("missing_email", lambda d: d.pop("email"))
        ]
    )
    @allure.title("Создание юзера с ошибкой: {test_id}")
    def test_create_user_missed_data_403(self,test_id, modify_payload): #чтобы создать курьера, нужно передать в ручку все обязательные поля;
        payload=create_user_payload()
        modify_payload(payload)
        response = api.create_user(payload)
        assert response.status_code == 403 #запрос возвращает правильный код ответа;
        assert "Email, password and name are required fields" in response.json().get("message") #если одного из полей нет, запрос возвращает ошибку;