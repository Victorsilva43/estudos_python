"""Módulo de cadastro e login de usuários (sem imports)."""


def cadastrar(usuarios):
    """Cria um novo usuário. Devolve True se criou, False se não."""
    login = input("Escolha um login: ").strip().lower()

    if not login:
        print("O login não pode ser vazio.")
        return False
    if login in usuarios:
        print("Esse login já existe. Escolha outro.")
        return False

    senha = input("Escolha uma senha (mínimo 4 caracteres): ")
    if len(senha) < 4:
        print("Senha muito curta.")
        return False

    confirmacao = input("Repita a senha: ")
    if senha != confirmacao:
        print("As senhas não conferem.")
        return False

    usuarios[login] = senha
    print(f"Usuário '{login}' cadastrado!")
    return True


def fazer_login(usuarios):
    """Pede login e senha (3 tentativas). Devolve o login ou None."""
    login = input("Login: ").strip().lower()

    if login not in usuarios:
        print("Login ou senha incorretos.")
        return None

    for tentativa in range(1, 4):
        senha = input("Senha: ")
        if senha == usuarios[login]:
            print(f"Bem-vindo(a), {login}!")
            return login
        print(f"Senha incorreta. Tentativa {tentativa} de 3.")

    print("Número de tentativas excedido.")
    return None


def main():
    usuarios = {}   # login -> senha

    while True:
        print("\n=== ACESSO ===")
        print("1 - Entrar")
        print("2 - Cadastrar")
        print("0 - Sair")
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            login = fazer_login(usuarios)
            if login is not None:
                print("Login concluído. (Aqui entrará o caixa eletrônico.)")
        elif opcao == "2":
            cadastrar(usuarios)
        elif opcao == "0":
            print("Até logo!")
            break
        else:
            print("Opção inválida, tente de novo.")


if __name__ == "__main__":
    main()
    