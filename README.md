# saucedemo-playwright-python-p1

Projeto de automação de testes E2E utilizando **Python**, **Playwright** e **Pytest**, estruturado com o padrão **Page Object Model (POM)**, cobrindo fluxos completos de login, carrinho e checkout.

## Estrutura do projeto

```text
saucedemo-playwright-python-p1/
├── pages/
│   ├── login_page.py      # Mapeamento e ações da tela de Login
│   ├── inventory_page.py  # Mapeamento e ações da vitrine/carrinho
│   └── checkout_page.py   # Mapeamento e ações do fluxo de Checkout
├── tests/
│   ├── test_login.py      # Cenários de login
│   ├── test_carrinho.py   # Cenário de adição de produto ao carrinho
│   └── test_checkout.py   # Cenário de finalização de compra
├── .gitignore
└── requirements.txt
```

## Cenários cobertos

### Login (`test_login.py`)
* **Login com sucesso (`test_login_com_sucesso`):** valida o acesso à aplicação com credenciais válidas.
* **Login com senha inválida (`test_login_senha_invalida`):** valida o comportamento da aplicação ao tentar autenticar com senha incorreta.

### Carrinho (`test_carrinho.py`)
* **Adicionar produto ao carrinho (`test_adicionar_produto_ao_carrinho`):** valida a inclusão de item no carrinho de compras.

### Checkout (`test_checkout.py`)
* **Finalizar compra com sucesso (`test_finalizar_compra_com_sucesso`):** valida o fluxo completo de checkout até a confirmação do pedido.

## Como executar os testes

1. Crie e ative um ambiente virtual:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Instale os navegadores do Playwright (caso ainda não tenha feito):
   ```bash
   playwright install
   ```
4. Execute a suíte de testes:
   ```bash
   pytest
   ```