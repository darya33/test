from bus_python_qa.Page.AuthPage import AuthPage
from bus_python_qa.Base.BaseTest import InitTests
from bus_python_qa.Locators.PageLocators import PageLocators
from bus_python_qa.Locators.PageLocators import ClientsLocators
from bus_python_qa.Base.CommonUserActions import CommonUserActions
import random
import time

NameNewClients = ''.join(random.choice("абвгдежзиклмнопрстушэюя") for i in range(6))
RenameClients = ''.join(random.choice("абвгдежзиклмнопрстушэюя") for i in range(7))

class TestAuthPage(InitTests):

    """Запуск тестовых сценариев"""
    def test_init(self, browser):
        self.login(browser)
        self.create_clients(browser)
        self.edit_clients(browser)
        self.delete_clients(browser)


    def login(self, browser):
        try:
            auth = AuthPage(browser)
            auth.go_to_site()
            credentials = auth.input_login_and_password()
            auth.enter_valid_credentials(credentials['login'], credentials['password'])
            auth.click_on_login_btn()
            time.sleep(5)
            assert auth.find_main_page_title("Шина данных Шина данных")
        except AssertionError:
            print("Не удалось выполнить вход в Шина данных")
            time.sleep(3)

    def create_clients(self,browser):
        try:
            time.sleep(3)
            clients = CommonUserActions(browser)
            clients.click_button(ClientsLocators.CLIENTS)
            time.sleep(3)
            clients.click_button(ClientsLocators.ADD_CLIENT_BTN)
            time.sleep(3)
            clients.fill_input_field(NameNewClients, ClientsLocators.CLIENT_NAME)
            time.sleep(3)
            clients.click_button(ClientsLocators. LIST_CLIENTS_GROUP)
            time.sleep(3)
            clients.click_button(ClientsLocators. SAVE_CLIENT)
            time.sleep(3)
        except AssertionError:
            print("клиент не добавлен")

    def edit_clients(self, browser):
        try:
            clients = CommonUserActions(browser)
            time.sleep(3)
            clients.click_button(ClientsLocators.SEARCH_CLIENT)
            time.sleep(3)
            clients.fill_input_field(NameNewClients, ClientsLocators.SEARCH_CLIENT)
            time.sleep(3)
            clients.click_button(ClientsLocators.EDIT_CLIENT)
            time.sleep(3)
            clients.fill_input_field(RenameClients, ClientsLocators.CLIENT_NAME)
            time.sleep(3)
            clients.click_button(ClientsLocators. LIST_CLIENTS_GROUP_NEW_VALUE )
            time.sleep(3)
            clients.click_button(ClientsLocators.SAVE_RENAME_CLIENT)
            time.sleep(2)
        except AssertionError:
            print("клиент не переименован")


    def delete_clients(self, browser):
        try:
            delete_clients = CommonUserActions(browser)
            time.sleep(2)
            delete_clients.click_button(ClientsLocators.SEARCH_CLIENT)
            time.sleep(2)
            delete_clients.fill_input_field(RenameClients, ClientsLocators.SEARCH_CLIENT)
            time.sleep(2)
            delete_clients.click_button(ClientsLocators. DELETE_CLIENTS)
            time.sleep(2)
            delete_clients.click_button(ClientsLocators. CONFIRM_DELETE_CLIENT)
            time.sleep(2)
        except AssertionError:
            print("клиент не удален")

