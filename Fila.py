fila = []

while True:
    print("\n===== SISTEMA DE FILA =====")
    print("1 - Adicionar pessoa na fila")
    print("2 - Retirar pessoa da fila")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da pessoa: ")
        fila.append(nome)
        print(nome, "foi adicionado(a) à fila!")

    elif opcao == "2":
        if len(fila) > 0:
            pessoa = fila.pop(0)
            print(pessoa, "saiu da fila!")
        else:
            print("A fila está vazia!")

    elif opcao == "3":
        if len(fila) > 0:
            print("\n===== PESSOAS NA FILA =====")

            for posicao, pessoa in enumerate(fila, start=1):
                print(f"Posição {posicao}: {pessoa}")
        else:
            print("A fila está vazia!")

    elif opcao == "4":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")

