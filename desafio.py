from textual.app import App, ComposeResult
from textual.widgets import Button, Header, Footer, Static
from textual.containers import Container, Center, CenterMiddle, Vertical, Horizontal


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

class SisbankApp(App):
    
    # Declaração de Constantes
    CSS_PATH = "sisbank.tcss"
    LIMITE_SAQUES = 3

    # Declaração de Variáveis
    saldo = 0
    limite = 500
    extrato = ""
    numero_saques = 0
    

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Container(
                Static("Bem Vindo ao Sisbank - Seu banco digital", id="title_label"),
                id="title"
            ),
            Container(
                Vertical(
                    Button("Depositar", id="depositar"),
                    Button("Sacar", id="sacar"),
                    Button("Extrato", id="extrato"),
                    Button("Sair", id="sair"),
                    id="buttons-panel"
                ),
                Vertical(
                    Static("As telas das operações serão exibidas aqui."),
                    id="operations-screen"
                )
            ),
            id="main-container"
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        button_id = event.button.id
        if button_id == "depositar":
            pass

        elif button_id == "sacar":
            pass

        elif button_id == "extrato":
            pass

        elif button_id == "sair":
            self.exit()


if __name__ == "__main__":
    app = SisbankApp()
    app.run()
