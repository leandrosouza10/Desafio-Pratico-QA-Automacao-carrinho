from playwright.sync_api import Page, TimeoutError, expect


class LojaPage:
    """Ações da loja usadas nos testes do carrinho."""

    def __init__(self, page: Page):
        self.page = page
        self.mensagem_adicionado = page.get_by_text("Your product has been added to cart.")
        self.mensagem_carrinho_vazio = page.get_by_text("Cart is empty!")
        self.mensagem_pede_login = page.get_by_text("Register / Login account to proceed")

    def informar_quantidade_e_adicionar(self, produto_id: int, quantidade: int):
        self.page.goto(f"/product_details/{produto_id}")
        self.page.get_by_role("spinbutton").fill(str(quantidade))
        self.page.get_by_role("button", name="Add to cart").click()

    def adicionar(self, produto_id: int, quantidade: int):
        self.informar_quantidade_e_adicionar(produto_id, quantidade)
        expect(self.mensagem_adicionado).to_be_visible()

    def tentar_adicionar(self, produto_id: int, quantidade: int):
        """Para quantidade inválida: o certo é a mensagem de sucesso não aparecer."""
        self.informar_quantidade_e_adicionar(produto_id, quantidade)
        try:
            self.mensagem_adicionado.wait_for(state="visible", timeout=5000)
        except TimeoutError:
            pass

    def abrir_carrinho(self):
        self.page.goto("/view_cart")

    def linha(self, produto: str):
        return self.page.get_by_role("row").filter(has_text=produto)

    def remover(self, produto: str):
        self.linha(produto).locator(".cart_quantity_delete").click()
        expect(self.linha(produto)).to_have_count(0)

    def limpar_carrinho(self):
        self.abrir_carrinho()
        botoes = self.page.locator(".cart_quantity_delete")
        while botoes.count() > 0:
            total = botoes.count()
            botoes.first.click()
            expect(botoes).to_have_count(total - 1)

    def validar_item(self, produto: str, quantidade: int, total: str):
        linha = self.linha(produto)
        expect(linha).to_have_count(1)
        # colunas: item, descrição, preço, quantidade, total, remover
        colunas = linha.get_by_role("cell")
        expect(colunas.nth(3)).to_have_text(str(quantidade))
        expect(colunas.nth(4)).to_have_text(total)

    def login(self, email: str, senha: str):
        self.page.goto("/login")
        botao = self.page.get_by_role("button", name="Login", exact=True)
        formulario = self.page.locator("form").filter(has=botao)
        formulario.get_by_placeholder("Email Address").fill(email)
        formulario.get_by_placeholder("Password").fill(senha)
        botao.click()
        expect(self.page.get_by_text("Logged in as")).to_be_visible()

    def logout(self):
        self.page.get_by_role("link", name="Logout").click()
        expect(self.page.get_by_role("link", name="Signup / Login")).to_be_visible()
