
fila = []
fila_prioritaria = []

while True:
    print("\n===== SISTEMA DE FILA =====")
    print("1 - Adicionar pessoa na fila")
    print("2 - Retirar pessoa da fila")
    print("3 - Mostrar fila")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Digite o nome da pessoa: ")
        tipo = input("A pessoa é prioritária? (S/N): ").upper()

        if tipo == "S":
            fila_prioritaria.append(nome)
            print(nome, "foi adicionado(a) na fila prioritária!")

        elif tipo == "N":
            fila.append(nome)
            print(nome, "foi adicionado(a) à fila normal!")

        else:
            print("Opção inválida!")

    elif opcao == "2":
        if len(fila_prioritaria) > 0:
            pessoa = fila_prioritaria.pop(0)
            print(pessoa, "saiu da fila prioritária!")

        elif len(fila) > 0:
            pessoa = fila.pop(0)
            print(pessoa, "saiu da fila normal!")

        else:
            print("A fila está vazia!")

    elif opcao == "3":

        print("\n====== FILA PRIORITÁRIA ======")

        if len(fila_prioritaria) > 0:
            for posicao, pessoa in enumerate(fila_prioritaria, start=1):
                print(f"Posição {posicao}: {pessoa}")
        else:
            print("A fila prioritária está vazia!")

        print("\n====== FILA NORMAL ======")

        if len(fila) > 0:
            for posicao, pessoa in enumerate(fila, start=1):
                print(f"Posição {posicao}: {pessoa}")
        else:
            print("A fila normal está vazia!")

    elif opcao == "4":
        print("Sistema encerrado!")
        break

    else:
        print("Opção inválida!")
