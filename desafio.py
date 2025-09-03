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

menu = """
Sisbank - Seu banco digital
---------------------------

Selecione a operação desejada:
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:

    opcao = input(menu).lower()
    if opcao == "d":
        print("Depósito")
        valor = float(input("Informe o valor do depósito: "))
        saldo, extrato = deposito(saldo, valor, extrato)

    elif opcao == "s":
        print("Saque")
        valor = float(input("Informe o valor do saque: "))
        saldo, extrato, numero_saques = saque(saldo, valor, extrato, numero_saques)
        

    elif opcao == "e":
        print("Extrato")
        exibir_extrato(saldo, extrato)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")