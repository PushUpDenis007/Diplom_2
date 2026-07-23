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

def pytest_sessionfinish(session, exitstatus):
    """Этот хук автоматически срабатывает, когда pytest закончил работу"""
    print("\n[Allure] Собираем финальный HTML отчет...")

    # Путь к папкам (можете изменить, если нужно)
    results_dir = "allure-results"
    report_dir = "allure-report"

    # Проверяем, что папка с сырыми логами существует
    if os.path.exists(results_dir):
        try:
            # Запускаем генерацию Allure в фоне
            subprocess.run(
                f"allure generate {results_dir} --clean -o {report_dir} --single-file",
                shell=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            print(f"[Allure] Отчет успешно собран в папку {report_dir}!")
        except Exception as e:
            print(f"[Allure] Ошибка при сборке отчета: {e}")
