from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page):
        self.page = page
        # Elementos da tela de produtos (capturados no codegen)
        self.titulo_pagina = page.locator(".title")
        self.botao_add_fleece_jacket = page.locator('[data-test="add-to-cart-sauce-labs-fleece-jacket"]')
        self.icone_carrinho = page.locator('[data-test="shopping-cart-link"]')
        self.badge_carrinho = page.locator('[data-test="shopping-cart-badge"]')

    def adicionar_jaqueta_ao_carrinho(self):
        self.botao_add_fleece_jacket.click()

    def abrir_carrinho(self):
        self.icone_carrinho.click()