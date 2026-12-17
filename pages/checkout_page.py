from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        # 1. Mapeie aqui os elementos usando os locators do codegen:
        self.botao_checkout = page.locator('[data-test="checkout"]')
        self.campo_nome = page.locator('[data-test="firstName"]')
        self.campo_sobrenome = page.locator('[data-test="lastName"]')
        self.campo_cep = page.locator('[data-test="postalCode"]')
        self.botao_continue = page.locator('[data-test="continue"]')
        self.botao_finish = page.locator('[data-test="finish"]')
        self.mensagem_sucesso = page.locator('h2[class="complete-header"]')

    # 2. Crie as funções (def) de ação:
    def iniciar_checkout(self):
        self.botao_checkout.click()

    def preencher_dados(self, nome: str, sobrenome: str, cep: str):
        self.campo_nome.fill(nome)
        self.campo_sobrenome.fill(sobrenome)
        self.campo_cep.fill(cep)
        self.botao_continue.click()

    def finalizar_compra(self):
        self.botao_finish.click()