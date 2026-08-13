import json
def menu():
    print("=========================")
    print(" SISTEMA DE PACIENTES")
    print("=========================")
    print("1 - Cadastrar paciente")
    print("2 - Listar pacientes")
    print("3 - Buscar paciente")
    print("4 - Remover paciente")
    print("5 - Editar paciente")
    print("0 - Sair")
    print("=========================")

pacientes = []

def cadastrar():
    tutor = input('Nome do tutor: ')
    nome = input('Nome: ')
    idade = int(input('Idade: '))
    especie = escolher_especie()
    paciente = [tutor, nome, idade, especie]
    return paciente

def escolher_especie():
    print("Escolha a espécie:")
    print("1 - Cão")
    print("2 - Gato")
    print("3 - Ave")

    especie = 0

    while especie not in [1, 2, 3]:
        especie = int(input("Escolha uma opção: "))

        if especie == 1:
            return "Cão"

        elif especie == 2:
            return "Gato"

        elif especie == 3:
            return "Ave"

        else:
            print("Digite um número válido de 1 a 3")

def salvar():
    with open('pacientes.json', 'w') as arquivo:
        json.dump(pacientes, arquivo)

def carregar():
    try:
        with open("pacientes.json", "r") as arquivo:
            pacientes = json.load(arquivo)
            return pacientes

    except:
        return []

pacientes = carregar()

while True:
    menu()
    opcao = input("Escolha uma opção: ")
    if opcao == "1":
        cadastro = cadastrar()
        pacientes.append(cadastro)
        salvar()
    elif opcao == "2":
        print("\n===== PACIENTES CADASTRADOS =====")
        if len(pacientes) == 0:
            print("Nenhum paciente cadastrado.")
        for paciente in pacientes:
            print(f"Tutor: {paciente[0]}")
            print(f"Paciente: {paciente[1]}")
            print(f"Idade: {paciente[2]}")
            print(f"Espécie: {paciente[3]}")
            print("---------------------------")
    elif opcao == "3":
        nome = input("Nome do paciente: ")
        encontrou = False
        for paciente in pacientes:
            if paciente[1].lower() == nome.lower():
                print(f"Tutor: {paciente[0]}")
                print(f"Paciente: {paciente[1]}")
                print(f"Idade: {paciente[2]}")
                print(f"Espécie: {paciente[3]}")
                encontrou = True
                break
        if not encontrou:
            print("Paciente não encontrado!")

    elif opcao == "4":
        nome = input("Nome do paciente: ")
        encontrou = False
        for paciente in pacientes:
            if paciente[1].lower() == nome.lower():
                confirmar = input(f"Tem certeza que deseja excluir {paciente[1]}? (s/n): ")

                if confirmar.lower() == "s":
                    pacientes.remove(paciente)
                    salvar()
                    print("Paciente removido com sucesso!")
                else:
                    print("Operação cancelada.")

                encontrou = True
                break
        if not encontrou:
            print("Paciente não encontrado!")
    elif opcao == "5":
        nome = input("Nome do paciente: ")
        encontrou = False
        for paciente in pacientes:
            if paciente[1].lower() == nome.lower():
                print("Digite os novos dados do paciente.")
                novo_tutor = input("Novo tutor: ")
                if novo_tutor != "":
                    paciente[0] = novo_tutor
                novo_nome = input("Novo nome: ")
                if novo_nome != "":
                    paciente[1] = novo_nome
                nova_idade = input("Nova idade: ")
                if nova_idade != "":
                    paciente[2] = int(nova_idade)
                alterar = input("Deseja alterar a espécie? (s/n): ")
                if alterar.lower() == "s":
                    paciente[3] = escolher_especie()
                salvar()
                print("Paciente atualizado com sucesso!")
                encontrou = True
                break
        if not encontrou:
            print("Paciente não encontrado!")
    elif opcao == "0":
        print("Encerrando sistema...")
        break
    else:
        print("Opção inválida!")

