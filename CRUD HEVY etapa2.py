exercicios = []


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto
        else:
            print("Este campo é obrigatório.")


def ler_inteiro_positivo(mensagem):
    while True:
        try:
            valor = int(input(mensagem))

            if valor > 0:
                return valor
            else:
                print("Informe um valor maior que zero.")

        except ValueError:
            print("Digite um número inteiro válido.")


def ler_carga():
    while True:
        try:
            carga = float(input("Carga em kg: ").replace(",", "."))

            if carga >= 0:
                return carga
            else:
                print("A carga não pode ser negativa.")

        except ValueError:
            print("Digite um valor numérico válido.")


def coletar_dados():
    nome = ler_texto("Nome do exercício: ")
    grupo = ler_texto("Grupo muscular: ")
    series = ler_inteiro_positivo("Quantidade de séries: ")
    repeticoes = ler_inteiro_positivo("Repetições por série: ")
    carga = ler_carga()

    exercicio = {
        "nome": nome,
        "grupo": grupo,
        "series": series,
        "repeticoes": repeticoes,
        "carga": carga
    }

    return exercicio


def cadastrar():
    while True:
        print("\n===== CADASTRAR EXERCÍCIO =====")

        exercicio = coletar_dados()

        exercicios.append(exercicio)

        print("\nExercício cadastrado com sucesso!")
        print("Total de exercícios cadastrados:", len(exercicios))

        continuar = input(
            "\nDeseja cadastrar outro exercício? (s/n): "
        ).strip().lower()

        if continuar != "s":
            break


def listar():
    print("\n===== EXERCÍCIOS CADASTRADOS =====")

    if len(exercicios) == 0:
        print("Nenhum exercício cadastrado.")
    else:
        for numero, exercicio in enumerate(exercicios, start=1):
            print("\nExercício:", numero)
            print("Nome:", exercicio["nome"])
            print("Grupo muscular:", exercicio["grupo"])
            print("Séries:", exercicio["series"])
            print("Repetições:", exercicio["repeticoes"])
            print("Carga:", exercicio["carga"], "kg")


def selecionar_exercicio():
    if len(exercicios) == 0:
        print("\nNenhum exercício cadastrado.")
        return None

    listar()

    while True:
        try:
            numero = int(
                input("\nDigite o número do exercício (0 para cancelar): ")
            )

            if numero == 0:
                print("Operação cancelada.")
                return None

            if 1 <= numero <= len(exercicios):
                return numero - 1
            else:
                print("Número de exercício inválido.")

        except ValueError:
            print("Digite um número inteiro válido.")


def atualizar():
    print("\n===== ATUALIZAR EXERCÍCIO =====")

    indice = selecionar_exercicio()

    if indice is not None:
        print("\nDigite as novas informações do exercício:")

        novos_dados = coletar_dados()

        exercicios[indice].update(novos_dados)

        print("\nExercício atualizado com sucesso!")


def excluir():
    print("\n===== EXCLUIR EXERCÍCIO =====")

    indice = selecionar_exercicio()

    if indice is not None:
        removido = exercicios.pop(indice)

        print("\nExercício", removido["nome"], "excluído com sucesso!")


def menu():
    while True:
        print("\n===== HEVY =====")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Excluir")
        print("5 - Sair")

        opcao = input("Opção: ").strip()

        if opcao == "1":
            cadastrar()

        elif opcao == "2":
            listar()

        elif opcao == "3":
            atualizar()

        elif opcao == "4":
            excluir()

        elif opcao == "5":
            print("\nSistema HEVY encerrado!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


menu()
