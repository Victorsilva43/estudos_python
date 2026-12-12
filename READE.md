# Caixa Eletrônico em Python

Programa de linha de comando que simula um caixa eletrônico com **cadastro e login de usuários**.
Projeto de estudo para praticar laços, condicionais, dicionários, listas, funções e módulos.

## Funcionalidades

- Cadastro de usuário com login e senha (com confirmação de senha)
- Login com limite de 3 tentativas
- Cada usuário tem sua própria conta, com saldo e histórico separados
- Consultar saldo
- Depositar e sacar (limite de R$ 500 por saque)
- Ver histórico numerado de operações
- Validação de entradas (letras, valores negativos e vírgula decimal)

## Estrutura do projeto

```
caixa-eletronico/
├── login.py    # cadastro e login de usuários
├── caixa.py    # menu principal e operações da conta
├── README.md
└── .gitignore
```

O `caixa.py` importa as funções `cadastrar` e `fazer_login` do `login.py`.
O **login** do usuário é a chave que liga o acesso (`usuarios`) à conta (`contas`).

## Como executar

Requer Python 3.8 ou superior. Na pasta do projeto, rode:

    python caixa.py

No Windows, se o comando `python` não funcionar, use `py caixa.py`.

Para testar só o módulo de login:

    python login.py

## O que aprendi

- Uso de `while`, `for`, `if/elif/else`, `break` e `continue`
- Tratamento de erros com `try/except`
- Organização do código em funções pequenas, com docstrings
- Dicionários aninhados para guardar várias contas
- Divisão do projeto em módulos e uso de `import`
- Uso de `if __name__ == "__main__":`
- Versionamento com Git e GitHub

## Limitações atuais

- Os dados ficam apenas na memória: ao fechar o programa, cadastros e saldos são perdidos.
- Projeto de estudo: não use senhas reais.

## Próximos passos

- [ ] Salvar usuários e contas em arquivo JSON
- [ ] Transferência entre contas
- [ ] Alterar senha
- [ ] Bloquear a conta após tentativas erradas
- [ ] Testes com `pytest`