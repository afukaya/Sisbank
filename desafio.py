from textual.app import App, ComposeResult
from textual.widgets import Button, Header, Footer, Static, Input
from textual.containers import Container, Vertical, HorizontalGroup, Grid


def deposito(saldo, valor, extrato):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        print(f"Seu saldo atual é de R$ {saldo:.2f}")
    else:
        print("Erro: Valor inválido.")
    return saldo, extrato

def saque(saldo, valor, extrato, numero_saques):
    if valor > saldo:
        print("Erro: Saldo insuficiente.")
    elif valor > limite:
        print("Erro: Valor limite excedido.")
    elif numero_saques >= LIMITE_SAQUES:
        print("Erro: Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        print(f"Seu saldo atual é de R$ {saldo:.2f}")
        print(f"Você ainda tem {LIMITE_SAQUES - numero_saques} saques disponíveis.")
    else:
        print("Erro: Valor inválido.")
    return saldo, extrato, numero_saques

def exibir_extrato(saldo, extrato):
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

class PainelInicial(Vertical):

    def compose(self) -> ComposeResult:
        yield Static("<- Pressione um botão para iniciar", id="operations-label")

class PainelDeposito(Grid):

    def compose(self) -> ComposeResult:
        yield Static("Depósito", id="deposit-title")
        yield Input("Digite o valor do depósito: ", id="deposit-input")
        yield Button("Confirmar", id="deposit_button")

class PainelSaque(HorizontalGroup):

    def compose(self) -> ComposeResult:
        yield Static("Tela de Saque - Em construção")

class PainelExtrato(HorizontalGroup):

    def compose(self) -> ComposeResult:
        yield Static("Tela de Extrato - Em construção")

class PainelOperacoes(Vertical):
    
    def compose(self) -> ComposeResult:
        yield Button("Depositar", id="depositar")
        yield Button("Sacar", id="sacar")
        yield Button("Extrato", id="extrato")
        yield Button("Sair", id="sair")

class SisbankApp(App):

    CSS_PATH = "sisbank.tcss"
    
    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Container(
                Static("Bem Vindo ao Sisbank - Seu banco digital", id="title_label"),
                id="title"
            ),
            Container(
                PainelOperacoes(id="buttons-panel"),
                PainelInicial(id="main-screen")
            ),
            id="main-container"
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "depositar":
            tela_deposito = PainelDeposito(id="deposit-panel")
            self.query_one("#main-screen").remove_children()
            self.query_one("#main-screen").mount(tela_deposito)
        
        elif button_id == "confirmar_deposito":
            input_valor = self.query_one(Input)
            try:
                valor = float(input_valor.value)
                global saldo, extrato
                saldo, extrato = deposito(saldo, valor, extrato)
                input_valor.value = ""
            except ValueError:
                print("Erro: Valor inválido. Por favor, insira um número.")

        elif button_id == "sacar":
            tela_saque = PainelSaque()
            self.query_one("#main-screen").remove_children()
            self.query_one("#main-screen").mount(tela_saque)


        elif button_id == "extrato":
            tela_extrato = PainelExtrato()
            self.query_one("#main-screen").remove_children()
            self.query_one("#main-screen").mount(tela_extrato)

        elif button_id == "sair":
            self.exit()

LIMITE_SAQUES = 3

# Declaração de Variáveis
saldo = 0
limite = 500
extrato = ""
numero_saques = 0

if __name__ == "__main__":
    app = SisbankApp()
    app.run()
