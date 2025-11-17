def carregar_saldo():
    try:
        with open("saldo.txt", "r") as arquivo:
            conteudo = arquivo.read().strip()
            if conteudo == "":
                return 100  
            return int(conteudo)
    except (FileNotFoundError, ValueError):
        return 100  


def salvar_saldo(saldo):
    with open("saldo.txt", "w") as arquivo:
        arquivo.write(str(saldo))


saldo = carregar_saldo()

while True:
    print("\n=== MENU DO BANCO ===")
    print(f"Saldo atual: {saldo} reais")
    print("1 - Depositar")
    print("2 - Sacar")
    print("3 - Sair")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        valor = int(input("Digite o valor a depositar: "))
        saldo += valor
        salvar_saldo(saldo)
        print(f"Depósito realizado! Novo saldo: {saldo} reais")

    elif opcao == "2":
        valor = int(input("Digite o valor a sacar: "))

        if valor > saldo:
            print("ERRO: Você não pode sacar mais do que tem na conta!")
        else:
            saldo -= valor
            salvar_saldo(saldo)
            print(f"Saque realizado! Novo saldo: {saldo} reais")

    elif opcao == "3":
        print("Saindo... Até a próxima!")
        break

    else:
        print("Opção inválida, tente novamente.")
