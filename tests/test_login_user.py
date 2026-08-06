from api_client import UserApi as api
import pytest, allure 

@allure.feature("Проверка логина юзера")
class TestLoginApi:

    @allure.title("Позитивный логин пользователя")
    def test_login_user_valid_data_200(self,user_setup): #курьер может авторизоваться;
        payload=user_setup[0]
        response = api.login_user(payload)
        assert response.status_code == 200
        assert response.json().get("success") == True


    @pytest.mark.parametrize(
        "test_id, modify_payload", [
            ("missing_password", lambda d: d.pop("password")),
            ("missing_email", lambda d: d.pop("email"))
        ]
    )
    @allure.title("Авторизация с пропущенными данными: {test_id}")
    def test_login_user_empty_data_401(self,user_setup,modify_payload,test_id): #для авторизации нужно передать все обязательные поля;
        payload=user_setup[0].copy()
        modify_payload(payload)
        response = api.login_user(payload)
        assert response.status_code == 401
        assert "email or password are incorrect" in response.json().get("message") #если какого-то поля нет, запрос возвращает ошибку;

    @pytest.mark.parametrize(
        "test_id, modify_payload", [
            ("wrong_email", lambda d: d.update({"email":"wrong_email"})),
            ("wrong_password", lambda d: d.update({"password":"wrong_password"}))
        ]
    )
    @allure.title("Авторизация с неправильными данными: {test_id}")
    def test_login_user_invalid_data_401(self,user_setup,modify_payload,test_id):
        payload=user_setup[0].copy()
        modify_payload(payload)
        response = api.login_user(payload)
        assert response.status_code == 401
        assert "email or password are incorrect" in response.json().get("message") #система вернёт ошибку, если неправильно указать логин или пароль;