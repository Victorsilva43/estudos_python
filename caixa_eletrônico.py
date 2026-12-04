"""Mini caixa eletrônico em linha de comando.

Projeto de estudo: demonstra laços, condicionais, listas e funções.
"""

SALDO_INICIAL = 1000.0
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


def mostrar_menu():
    print("\n=== CAIXA ELETRÔNICO ===")
    print("1 - Ver saldo")
    print("2 - Depositar")
    print("3 - Sacar")
    print("4 - Ver histórico")
    print("0 - Sair")


def depositar(saldo, historico):
    """Registra um depósito e devolve o novo saldo."""
    valor = ler_valor("Valor do depósito: R$ ")
    saldo += valor
    historico.append(f"Depósito de R$ {valor:.2f}")
    print("Depósito realizado!")
    return saldo


def sacar(saldo, historico):
    """Registra um saque, se permitido, e devolve o novo saldo."""
    valor = ler_valor("Valor do saque: R$ ")
    if valor > LIMITE_SAQUE:
        print(f"Limite por saque: R$ {LIMITE_SAQUE:.2f}.")
    elif valor > saldo:
        print("Saldo insuficiente.")
    else:
        saldo -= valor
        historico.append(f"Saque de R$ {valor:.2f}")
        print("Saque realizado!")
    return saldo


def mostrar_historico(historico):
    if not historico:
        print("Nenhuma operação ainda.")
        return
    print("\n--- Histórico ---")
    for numero, operacao in enumerate(historico, start=1):
        print(f"{numero}. {operacao}")


def main():
    saldo = SALDO_INICIAL
    historico = []

    while True:
        mostrar_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            print(f"Seu saldo é R$ {saldo:.2f}")
        elif opcao == "2":
            saldo = depositar(saldo, historico)
        elif opcao == "3":
            saldo = sacar(saldo, historico)
        elif opcao == "4":
            mostrar_historico(historico)
        elif opcao == "0":
            print("Obrigado por usar o caixa eletrônico!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()