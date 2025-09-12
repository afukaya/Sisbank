def deposito(saldo,/ ,* ,valor, extrato):
    if valor > 0:
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        print(f"Seu saldo atual é de R$ {saldo:.2f}")
    else:
        print("Erro: Valor inválido.")
    return saldo, extrato

def saque(*, saldo=0.0, valor=0.0, extrato="", numero_saques=0, limite_conta=0.0 , limite_saques=0):
    if valor > saldo:
        print("Erro: Saldo insuficiente.")
    elif valor > limite_conta:
        print("Erro: Valor limite excedido.")
    elif numero_saques >= limite_saques:
        print("Erro: Número máximo de saques excedido.")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        print(f"Seu saldo atual é de R$ {saldo:.2f}")
        print(f"Você ainda tem {limite_saques - numero_saques} saques disponíveis.")
    else:
        print("Erro: Valor inválido.")
    return saldo, extrato, numero_saques

def exibir_extrato(saldo, extrato=''):
    
    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def cadastrar_usuario(usuarios):
    print('Cadastro de usuário')
    cpf = input('Informe o CPF (somente números): ')
    for usuario in usuarios:
        if usuario['cpf'] == cpf:
            print('Não foi possível cadastrar o usuário - CPF já cadastrado.')
            return
    
    nome  = input('Informe o nome completo: ')
    idade = int(input('Informe a idade: '))
    email = input('Informe o e-mail: ')
    endereco = input('Informe o endereço (logradouro, nro - bairro - cidade/sigla estado): ')

    usuario = {
        'cpf': cpf,
        'nome': nome,
        'idade': idade,
        'email': email,
        'endereco': endereco
    }

    usuarios.append(usuario)
    print('Usuário cadastrado com sucesso!')

def criar_conta(agencia, numero_conta, usuarios):
    print('Criar conta')
    cpf = input('Informe o CPF do correntista: ')
    correntista = None
    
    for usuario in usuarios:
        if usuario['cpf'] == cpf:
            correntista = usuario
            break

    if correntista:
        print('Conta criada com sucesso!')
        return {
            'agencia': agencia,
            'numero_conta': numero_conta,
            'usuario': correntista
        }
    print('Não foi possível criar a conta - Correntista não encontrado.')

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t{conta['agencia']}
            C/C:\t{conta['numero_conta']}
            Titular:\t{conta['usuario']['nome']}
        """
        print('=' * 100)
        print(linha)

menu = """
Sisbank - Seu banco digital
---------------------------

Selecione a operação desejada:
[c] Cadastrar usuário
[cc] Criar conta
[l] Listar contas
[d] Depositar
[s] Sacar
[e] Extrato
[q] Sair

=> """

contas = []
usuarios = []
saldo_usuario   = 0.0
limite_usuario  = 500.0
extrato_usuario = ""
numero_saques = 0
LIMITE_SAQUES = 3
AGENCIA = "0001"

while True:

    opcao = input(menu).lower()
    if opcao == "c":
        cadastrar_usuario(usuarios)

    elif opcao == "cc":
        numero_conta = len(contas) + 1
        conta = criar_conta(AGENCIA, numero_conta, usuarios)
        if conta:
            contas.append(conta)
            print(f"Conta número {numero_conta} criada com sucesso!")
    
    elif opcao == "l":
        listar_contas(contas)
        
    elif opcao == "d":
        print("Depósito")
        valor = float(input("Informe o valor do depósito: "))
        saldo_usuario, extrato_usuario = deposito(saldo_usuario, valor= valor, extrato= extrato_usuario)

    elif opcao == "s":
        print("Saque")
        valor = float(input("Informe o valor do saque: "))
        saldo_usuario, extrato_usuario, numero_saques = saque(saldo=saldo_usuario, valor=valor, extrato=extrato_usuario, numero_saques=numero_saques, limite_conta=limite_usuario, limite_saques=LIMITE_SAQUES)
        
    elif opcao == "e":
        print("Extrato")
        exibir_extrato(saldo_usuario, extrato_usuario)

    elif opcao == "q":
        break

    else:
        print("Operação inválida, por favor selecione novamente a operação desejada.")