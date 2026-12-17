from playwright.sync_api import Page

class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        # Elementos da tela de login
        self.username_input = page.locator('[data-test="username"]')
        self.password_input = page.locator('[data-test="password"]')
        self.login_button = page.locator('[data-test="login-button"]')
        self.error_message = page.locator('[data-test="error"]')

    def acessar(self):
        self.page.goto("https://www.saucedemo.com/")

    def fazer_login(self, usuario: str, senha: str):
        self.username_input.fill(usuario)
        self.password_input.fill(senha)
        self.login_button.click()