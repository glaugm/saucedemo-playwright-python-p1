from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage

def test_finalizar_compra_com_sucesso(page: Page):
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)
    checkout_page = CheckoutPage(page)

    # 1. Login e adição ao carrinho
    login_page.acessar()
    login_page.fazer_login("standard_user", "secret_sauce")
    inventory_page.adicionar_jaqueta_ao_carrinho()
    inventory_page.abrir_carrinho()

    # 2. Fluxo de Checkout
    checkout_page.iniciar_checkout()
    checkout_page.preencher_dados("Glaucia", "Messias", "04194260")
    checkout_page.finalizar_compra()

    # 3. Validação final
    expect(checkout_page.mensagem_sucesso).to_have_text("Thank you for your order!")