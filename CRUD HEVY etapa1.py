opcao = int(input("Opcao: "))

if opcao == 1 or opcao == 3:
    if opcao == 1 and cadastrado:
        print("Exercicio ja cadastrado.")
    elif opcao == 3 and not cadastrado:
        print("Nenhum exercicio cadastrado.")
    else:
        nome = input("Nome: ")
        while nome.strip() == "":
            nome = input("Nome obrigatorio: ")

        grupo = input("Grupo muscular: ")
        series = int(input("Series: "))
        repeticoes = int(input("Repeticoes: "))
        carga = float(input("Carga em kg: "))

        while series <= 0 or repeticoes <= 0 or carga < 0:
            print("Valores invalidos.")
            series = int(input("Series: "))
            repeticoes = int(input("Repeticoes: "))
            carga = float(input("Carga em kg: "))

        cadastrado = True
        print("Operacao realizada com sucesso!")

elif opcao == 2:
    if cadastrado:
        print(nome, "-", grupo)
        print("Series:", series, "| Repeticoes:", repeticoes)
        print("Carga:", carga, "kg")
    else:
        print("Nenhum exercicio cadastrado.")

elif opcao == 4:
    if cadastrado:
        nome = ""
        grupo = ""
        series = 0
        repeticoes = 0
        carga = 0.0
        cadastrado = False
        print("Exercicio excluido.")
    else:
        print("Nenhum exercicio cadastrado.")

elif opcao == 5:
    print("Sistema encerrado.")

else:
    print("Opcao invalida.")
