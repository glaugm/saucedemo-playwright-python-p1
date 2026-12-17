import re
from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_adicionar_produto_ao_carrinho(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    # 1. Faz login
    login_page.acessar()
    login_page.fazer_login("standard_user", "secret_sauce")

    # 2. Adiciona o produto e abre o carrinho
    inventory_page.adicionar_jaqueta_ao_carrinho()
    expect(inventory_page.badge_carrinho).to_have_text("1")

    inventory_page.abrir_carrinho()
    expect(page).to_have_url(re.compile(".*cart.html"))
    expect(page.get_by_text("Sauce Labs Fleece Jacket")).to_be_visible()