import os
import re

import pytest
from playwright.sync_api import Page

from loja_page import LojaPage

ANUNCIOS = re.compile(r"googlesyndication|doubleclick|googleads|adservice|fundingchoices")


@pytest.fixture
def loja(page: Page):
    # os anúncios mudam a tela e podem cobrir os botões
    page.route(ANUNCIOS, lambda rota: rota.abort())
    return LojaPage(page)


@pytest.fixture
def conta():
    """E-mail e senha da conta de teste, lidos de variáveis de ambiente."""
    email = os.getenv("EMAIL")
    senha = os.getenv("SENHA")
    if not email or not senha:
        pytest.skip("Defina EMAIL e SENHA para rodar este teste")
    return email, senha
