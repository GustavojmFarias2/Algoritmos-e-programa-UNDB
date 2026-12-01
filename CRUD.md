# CRUD HEVY — Gerenciamento de Fichas de Treino
#Professor: falta incluir no repositório os arquivos do programa (.py).
Projeto desenvolvido em Python para a disciplina de Algoritmos e Programação e documentado para a disciplina de Gestão Ágil de Projetos.

Objetivo: desenvolver um sistema de terminal inspirado no aplicativo HEVY para registrar e administrar informações de exercícios físicos, facilitando a organização das fichas de treino e o acompanhamento das atividades realizadas na academia.

# Tipos de dados

Nome do exercício  str
Grupo muscular     str 
Quantidade de séries int 
Repetições por série int 
Carga em kg float

## Funcionalidades do CRUD

Cadastrar: registrar um exercício e suas informações.
Listar: consultar os dados do exercício cadastrado.
Atualizar: modificar as informações de um exercício.
Excluir: remover o exercício registrado.

## Requisitos funcional


RF01 — O sistema deve permitir cadastrar exercícios e suas respectivas informações.
RF02 — O sistema deve permitir consultar os dados do exercício cadastrado.
RF03 — O sistema deve permitir atualizar as informações de um exercício.
RF04 — O sistema deve permitir excluir um exercício cadastrado.


## Regras de negócio

RN01 — O nome do exercício não pode ficar vazio. Caso isso aconteça, o sistema deve informar que é necessário preencher o nome.
RN02 — A quantidade de séries deve ser maior que zero. Caso contrário, o sistema deve informar que o valor é inválido.
RN03 — A quantidade de repetições deve ser maior que zero. Caso contrário, o sistema deve solicitar um valor válido.
RN04 — A carga utilizada deve ser igual ou superior a zero quilograma. Caso seja informado um valor negativo, o sistema deve apresentar uma mensagem de erro.
RN05 — O sistema só deve permitir consultar, atualizar ou excluir um exercício quando houver um registro cadastrado.


## Requisitos não funcional


RNF01 — O sistema deve ser executado por meio do terminal.
RNF02 — O sistema deve possuir uma interface textual simples e fácil de utilizar.
RNF03 — O sistema deve funcionar sem necessidade de conexão com a internet.
RNF04 — O sistema deve ser desenvolvido utilizando a linguagem Python.



# ETAPA 1 

# CRUD HEVY - Etapa 1

nome = ""
grupo = ""
series = 0
repeticoes = 0
carga = 0.0
cadastrado = False
opcao = 0

while opcao != 5:
    print("\n===== HEVY =====")
    print("1 - Cadastrar")
    print("2 - Listar")
    print("3 - Atualizar")
    print("4 - Excluir")
    print("5 - Sair")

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


# CRUD HEVY - Etapa 2
# Gerenciamento de exercícios físicos

# Lista que armazena todos os exercícios cadastrados
exercicios = []


# FUNÇÃO PARA LER TEXTOS OBRIGATÓRIOS
def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()

        if texto != "":
            return texto
        else:
            print("Este campo é obrigatório.")


# FUNÇÃO PARA LER NÚMEROS INTEIROS POSITIVOS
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


# FUNÇÃO PARA LER A CARGA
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


# FUNÇÃO PARA RECEBER OS DADOS DO EXERCÍCIO
def coletar_dados():
    nome = ler_texto("Nome do exercício: ")
    grupo = ler_texto("Grupo muscular: ")
    series = ler_inteiro_positivo("Quantidade de séries: ")
    repeticoes = ler_inteiro_positivo("Repetições por série: ")
    carga = ler_carga()

    # Dicionário com as informações de um exercício
    exercicio = {
        "nome": nome,
        "grupo": grupo,
        "series": series,
        "repeticoes": repeticoes,
        "carga": carga
    }

    return exercicio


# FUNÇÃO PARA CADASTRAR UM EXERCÍCIO
def cadastrar():
    print("\n===== CADASTRAR EXERCÍCIO =====")

    exercicio = coletar_dados()

    # Adiciona o dicionário à lista
    exercicios.append(exercicio)

    print("\nExercício cadastrado com sucesso!")


# FUNÇÃO PARA LISTAR OS EXERCÍCIOS
def listar():
    print("\n===== EXERCÍCIOS CADASTRADOS =====")

    if len(exercicios) == 0:
        print("Nenhum exercício cadastrado.")
    else:
        # Percorre a lista mostrando cada dicionário
        for numero, exercicio in enumerate(exercicios, start=1):
            print("\nExercício:", numero)
            print("Nome:", exercicio["nome"])
            print("Grupo muscular:", exercicio["grupo"])
            print("Séries:", exercicio["series"])
            print("Repetições:", exercicio["repeticoes"])
            print("Carga:", exercicio["carga"], "kg")


# FUNÇÃO PARA SELECIONAR UM EXERCÍCIO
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


# FUNÇÃO PARA ATUALIZAR UM EXERCÍCIO
def atualizar():
    print("\n===== ATUALIZAR EXERCÍCIO =====")

    indice = selecionar_exercicio()

    if indice is not None:
        print("\nDigite as novas informações do exercício:")

        novos_dados = coletar_dados()

        # Atualiza as informações do dicionário
        exercicios[indice].update(novos_dados)

        print("\nExercício atualizado com sucesso!")


# FUNÇÃO PARA EXCLUIR UM EXERCÍCIO
def excluir():
    print("\n===== EXCLUIR EXERCÍCIO =====")

    indice = selecionar_exercicio()

    if indice is not None:
        removido = exercicios.pop(indice)

        print("\nExercício", removido["nome"], "excluído com sucesso!")


# FUNÇÃO DO MENU PRINCIPAL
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


# INÍCIO DO PROGRAMA
menu()

