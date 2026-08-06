import requests
from urls import Urls

class UserApi:

    @staticmethod
    def create_user(payload): #Метод для отправки запроса на создание пользователя
        url = f'{Urls.BASE_URL}/api/auth/register'
        response = requests.post(url, data=payload)
        return response

    @staticmethod 
    def login_user(payload): #Метод для отправки запроса на login пользователя
        url = f'{Urls.BASE_URL}/api/auth/login'
        response = requests.post(url, data=payload)
        return response

    @staticmethod 
    def patch_user(payload, access_token=""): #Метод для изменения информации о пользователе
        url = f'{Urls.BASE_URL}/api/auth/user'
        headers_dict = {"Authorization": access_token}
        response = requests.patch(url, headers = headers_dict, data=payload)
        return response

    @staticmethod 
    def get_user_info(access_token): #Метод для получения информации о пользователе
        url = f'{Urls.BASE_URL}/api/auth/user'
        headers_dict = {"Authorization": access_token}
        response = requests.get(url, headers = headers_dict)
        return response

    @staticmethod
    def delete_user(access_token): #Метод для отправки запроса на delete юзера
        '''Ответ: {"success": true,
                   "message": "User successfully removed"}'''
        url = f'{Urls.BASE_URL}/api/auth/user'
        headers_dict = {"Authorization": access_token}
        response = requests.delete(url, headers = headers_dict)
        return response    
    


class OrdersApi:

    @staticmethod
    def create_order(payload, access_token=""): #Метод для отправки запроса на создание заказа
        url = f'{Urls.BASE_URL}/api/orders'
        headers_dict = {"Authorization": access_token}
        response = requests.post(url, headers = headers_dict, data=payload)
        return response

    @staticmethod
    def get_user_order_list(payload=None): #Получение списка заказов конкретного пользователя
        url = f'{Urls.BASE_URL}/api/orders'
        response = requests.get(url, json=payload)
        return response
    