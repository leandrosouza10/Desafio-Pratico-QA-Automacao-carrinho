# Automação do carrinho - Automation Exercise

Playwright com Python e pytest. 

## Pré-requisito

Python 3

## Instalar

```
python -m pip install -r requirements.txt
python -m playwright install chromium
```

## Configurar a conta de teste

O CT08 e o CT09 precisam de uma conta criada no site. 

PowerShell (Windows):

```
$env:AE_EMAIL="email-da-conta-de-teste"
$env:AE_SENHA="senha-da-conta-de-teste"
```

Linux ou Mac:

```
export AE_EMAIL="email-da-conta-de-teste"
export AE_SENHA="senha-da-conta-de-teste"
```

## Como rodar

## Para	                            Comando
Rodar todos os cenários	            python -m pytest -v
Ver o navegador em ritmo lento	    python -m pytest -v --headed --slowmo 500
Rodar um cenário	                python -m pytest -v -k ct01
Rodar os que precisam de conta	    python -m pytest -v -k "ct08 or ct09"
Repetir só os que falharam	        python -m pytest -v --lf


O relatório sai em `relatorio.html` e os prints em `test-results`.

## Estrutura do projeto

automacao-carrinho/
├── conftest.py        # fixtures: abre a loja, bloqueia anúncios e lê a conta de teste
├── loja_page.py       # classe LojaPage, com as ações na loja (Page Object)
├── test_carrinho.py   # cenários CT01 a CT09
├── pytest.ini         # URL do site, prints e relatório
├── requirements.txt   # pacotes necessários
├── .gitignore         # o que não vai para o repositório
└── README.md


