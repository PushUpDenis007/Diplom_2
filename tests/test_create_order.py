from api_client import OrdersApi as api
import allure, random
from data import Ingredients

@allure.feature("Проверка создания заказа")
class TestCreateOrderApi:

    @allure.title("Создание заказа с авторизацией с ингредиентами")
    def test_create_order_auth_user_created_order(self,user_setup): #с авторизацией с ингредиентами
        access_token = user_setup[1]
        payload = {"ingredients": [random.choice(Ingredients.BUNS),random.choice(Ingredients.MAINS),random.choice(Ingredients.SAUCES)]}
        response = api.create_order( payload, access_token)
        assert response.json().get("success") is True

    @allure.title("Создание заказа без авторизацией с ингредиентами")
    def test_create_order_unauth_user_created_order(self,user_setup): #без авторизации с ингредиентами
        payload = {"ingredients": [random.choice(Ingredients.BUNS),random.choice(Ingredients.MAINS),random.choice(Ingredients.SAUCES)]}
        response = api.create_order( payload)
        assert response.json().get("success") is True

    @allure.title("Создание заказа без ингредиентов")
    def test_create_order_non_ingred_not_created_order(self,user_setup): #без ингредиентов
        payload = {"ingredients": ""}
        response = api.create_order(payload)
        assert response.json().get("success") is False
        assert response.json().get("message") == "Ingredient ids must be provided"

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    def test_create_order_bad_ingred_not_created_order(self,user_setup): #с неверным хешем ингредиентов
        corrupted_bun = "".join(random.sample(random.choice(Ingredients.BUNS), 24))
        payload = {"ingredients": [corrupted_bun]}
        response = api.create_order(payload)
        assert response.json().get("success") is False
        assert response.json().get("message") == "One or more ids provided are incorrect"












'''    @pytest.mark.parametrize(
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
        #print("ТЕКСТ ОТВЕТА БЭКЕНДА:", response.text)
        #print(f"{api.get_user_info(access_token).text}")
        assert response.status_code == 200
        assert response.json().get("success") is True
        if not field == "password":
            assert response.json().get("user", {}).get(field) == new_value
        payload[field]=new_value'''