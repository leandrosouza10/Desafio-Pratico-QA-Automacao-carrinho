from playwright.sync_api import expect

BLUE_TOP = 1
MEN_TSHIRT = 2
SLEEVELESS_DRESS = 3


def test_ct01_adicionar_produto_escolhendo_a_quantidade(loja):
    loja.adicionar(BLUE_TOP, 3)
    loja.abrir_carrinho()
    loja.validar_item("Blue Top", 3, "Rs. 1500")


def test_ct02_adicionar_produto_que_ja_esta_no_carrinho(loja):
    loja.adicionar(BLUE_TOP, 3)
    loja.adicionar(BLUE_TOP, 2)
    loja.abrir_carrinho()
    loja.validar_item("Blue Top", 5, "Rs. 2500")


def test_ct03_remover_um_produto(loja):
    loja.adicionar(BLUE_TOP, 1)
    loja.adicionar(MEN_TSHIRT, 2)
    loja.abrir_carrinho()
    loja.remover("Men Tshirt")
    loja.validar_item("Blue Top", 1, "Rs. 500")


def test_ct04_acessar_o_carrinho_vazio(loja):
    loja.abrir_carrinho()
    expect(loja.mensagem_carrinho_vazio).to_be_visible()
    expect(loja.page.get_by_role("link", name="here", exact=True)).to_be_visible()


# Falha enquanto o BUG-01 não for corrigido
def test_ct05_quantidade_negativa(loja):
    loja.tentar_adicionar(MEN_TSHIRT, -5)
    loja.abrir_carrinho()
    expect(loja.linha("Men Tshirt")).to_have_count(0)


# Falha enquanto o BUG-02 não for corrigido
def test_ct06_quantidade_zero(loja):
    loja.tentar_adicionar(SLEEVELESS_DRESS, 0)
    loja.abrir_carrinho()
    expect(loja.linha("Sleeveless Dress")).to_have_count(0)


def test_ct07_checkout_sem_login(loja):
    loja.adicionar(BLUE_TOP, 1)
    loja.abrir_carrinho()
    loja.page.get_by_text("Proceed To Checkout").click()
    expect(loja.mensagem_pede_login).to_be_visible()


def test_ct08_manter_o_carrinho_depois_do_login(loja, conta):
    # começa com o carrinho da conta vazio, para não achar item de outro teste
    loja.login(*conta)
    loja.limpar_carrinho()
    loja.logout()

    loja.adicionar(BLUE_TOP, 1)
    loja.login(*conta)
    loja.abrir_carrinho()
    loja.validar_item("Blue Top", 1, "Rs. 500")


def test_ct09_acessar_o_carrinho_depois_do_logout(loja, conta):
    loja.login(*conta)
    loja.limpar_carrinho()
    loja.adicionar(MEN_TSHIRT, 1)
    loja.logout()
    loja.abrir_carrinho()
    expect(loja.mensagem_carrinho_vazio).to_be_visible()
