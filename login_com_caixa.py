"""Caixa eletrônico com login.

Une o módulo login.py (acesso) com as operações da conta.
"""

from login import cadastrar, fazer_login

LIMITE_SAQUE = 500.0


def ler_valor(mensagem):
    """Pede um número positivo ao usuário. Repete até receber um valor válido."""
    while True:
        entrada = input(mensagem).replace(",", ".")
        try:
            valor = float(entrada)
        except ValueError:
            print("Digite apenas números (ex.: 150 ou 150,50).")
            continue
        if valor <= 0:
            print("O valor deve ser maior que zero.")
            continue
        return valor


def depositar(conta):
    valor = ler_valor("Valor do depósito: R$ ")
    conta["saldo"] += valor
    conta["historico"].append(f"Depósito de R$ {valor:.2f}")
    print("Depósito realizado!")


def sacar(conta):
    valor = ler_valor("Valor do saque: R$ ")
    if valor > LIMITE_SAQUE:
        print(f"Limite por saque: R$ {LIMITE_SAQUE:.2f}.")
    elif valor > conta["saldo"]:
        print("Saldo insuficiente.")
    else:
        conta["saldo"] -= valor
        conta["historico"].append(f"Saque de R$ {valor:.2f}")
        print("Saque realizado!")


def mostrar_historico(conta):
    if not conta["historico"]:
        print("Nenhuma operação ainda.")
        return
    print("\n--- Histórico ---")
    for numero, operacao in enumerate(conta["historico"], start=1):
        print(f"{numero}. {operacao}")


def menu_conta(login, conta):
    """Menu de operações da conta. Termina ao escolher sair."""
    while True:
        print(f"\n=== Conta de {login} ===")
        print("1 - Ver saldo")
        print("2 - Depositar")
        print("3 - Sacar")
        print("4 - Ver histórico")
        print("0 - Sair da conta (logout)")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print(f"Seu saldo é R$ {conta['saldo']:.2f}")
        elif opcao == "2":
            depositar(conta)
        elif opcao == "3":
            sacar(conta)
        elif opcao == "4":
            mostrar_historico(conta)
        elif opcao == "0":
            print("Sessão encerrada.")
            break
        else:
            print("Opção inválida, tente de novo.")


def main():
    usuarios = {}   # login -> senha (ou hash), usado pelo login.py
    contas = {}     # login -> dados da conta, usado pelo caixa

    while True:
        print("\n=== BANCO ===")
        print("1 - Entrar")
        print("2 - Cadastrar")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            login = fazer_login(usuarios)
            if login is not None:
                menu_conta(login, contas[login])
        elif opcao == "2":
            # ao cadastrar com sucesso, cria também a conta do caixa
            # (o login digitado é o último item adicionado em usuarios)
            if cadastrar(usuarios):
                novo_login = list(usuarios)[-1]
                contas[novo_login] = {"saldo": 0.0, "historico": []}
        elif opcao == "0":
            print("Obrigado por usar o caixa eletrônico!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()