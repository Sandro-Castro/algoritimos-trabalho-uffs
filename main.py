#Estudante: Sandro de Oliveira de Castro

# Utilizando __init__ para inicializar os atributos das tarefas
# e self para acessar os atributos de cada objeto individualmente,
# com base no trabalho de exemplo disponibilizado no SIGAA.

class Tarefa:
    proximoId = 1

    def __init__(self, descricao, prioridade):
        self.id = Tarefa.proximoId
        self.descricao = descricao
        self.prioridade = prioridade
        self.situacao = "Ativa"

        Tarefa.proximoId += 1


def cadastrarTarefa(afazeres):
    print("\n--- Cadastrar tarefa ---")

    descricao = input("Informe a descrição da tarefa: ")

    print("\nTarefas tem 4 níveis de prioridade: 1 - Urgente, 2 - Alta, 3 - Média, 4 - Baixa")
    prioridade = input("Informe a prioridade dessa tarefa: ").strip().lower()

    if prioridade == "1" or prioridade == "urgente":
        prioridade = "Urgente"
    elif prioridade == "2" or prioridade == "alta":
        prioridade = "Alta"
    elif prioridade == "3" or prioridade == "media" or prioridade == "média":
        prioridade = "Média"
    elif prioridade == "4" or prioridade == "baixa":
        prioridade = "Baixa"
    else:
        print("Prioridade inválida!")
        return
    
    tarefa = Tarefa(descricao, prioridade)
    afazeres.append(tarefa)
    print("Tarefa cadastrada com sucesso!")

def visualizarTarefa(afazeres):
    if not afazeres:
        print("Nenhuma tarefa cadastrada no sistema até o momento")
        return None

    print("Todas as tarefas: ")

    for tarefa in afazeres:
        print(f"\nid {tarefa.id} | descrição: {tarefa.descricao} | prioridade: {tarefa.prioridade} | situação: {tarefa.situacao}")
  

def concluirTarefa(afazeres): 
    print("\n--- Concluir tarefa ---")

    escolhaTarefa = input("Informe o número da tarefa que deseja marcar como concluída: ").strip

    encontrou = False

    for tarefa in afazeres:
        if escolhaTarefa == str(tarefa.id):
            tarefa.situacao = "Concluída"
            print("Tarefa marcada como concluída!")
            print(f"\nid {tarefa.id} | descrição: {tarefa.descricao} | prioridade: {tarefa.prioridade} | situação: {tarefa.situacao}")
            encontrou = True
    
    if not encontrou:
        print("Tarefa não encontrada por esse ID")


def reabrirTarefa(afazeres):
    print("\n--- Reabrir tarefa ---")

    escolhaTarefa = input("Informe o número da tarefa que deseja marcar como Ativa: ").strip

    encontrou = False

    for tarefa in afazeres:
        if escolhaTarefa == str(tarefa.id):
            tarefa.situacao = "Ativa"
            print("Tarefa marcada como Ativa!")
            print(f"\nid {tarefa.id} | descrição: {tarefa.descricao} | prioridade: {tarefa.prioridade} | situação: {tarefa.situacao}")
            encontrou = True
    
    if not encontrou:
        print("Tarefa não encontrada por esse ID")

def editarTarefa(afazeres):
    print("\n--- Editar tarefa ---")

    print("1 - Editar descrição")
    print("2 - Editar prioridade")

    escolhaTipoAtributo = input("Qual dos dados você deseja editar? ")

    if escolhaTipoAtributo != "1" and escolhaTipoAtributo != "2":
        print("Opção inválida!")
        return

    escolhaTarefa = input("Informe o ID da tarefa que deseja editar: ").strip

    for tarefa in afazeres:
        if escolhaTarefa == str(tarefa.id):

            print("\nTarefa escolhida:")
            print(f"id {tarefa.id} | descrição: {tarefa.descricao} | prioridade: {tarefa.prioridade} | situação: {tarefa.situacao}")

            if escolhaTipoAtributo == "1":
                tarefa.descricao = input("\nInforme a nova descrição: ")

            elif escolhaTipoAtributo == "2":
                print("\n1 - Urgente")
                print("2 - Alta")
                print("3 - Média")
                print("4 - Baixa")

                prioridadeEscolhida = input("Informe a nova prioridade: ").strip().lower()

                if prioridadeEscolhida == "1" or prioridadeEscolhida == "urgente":
                    tarefa.prioridade = "Urgente"
                elif prioridadeEscolhida == "2" or prioridadeEscolhida == "alta":
                    tarefa.prioridade = "Alta"
                elif prioridadeEscolhida == "3" or prioridadeEscolhida == "media" or prioridadeEscolhida == "média":
                    tarefa.prioridade = "Média"
                elif prioridadeEscolhida == "4" or prioridadeEscolhida == "baixa":
                    tarefa.prioridade = "Baixa"
                else:
                    print("Prioridade inválida!")
                    return

            print("\nTarefa atualizada com sucesso!")
            print(f"id {tarefa.id} | descrição: {tarefa.descricao} | prioridade: {tarefa.prioridade} | situação: {tarefa.situacao}")
            return

    print("Nenhuma tarefa encontrada por esse ID")
        
def main():
    print("TRABALHO 1 ALGORITMOS E PROGRAMAÇÃO")
    print("Estudante: Sandro de Oliveira de Castro")
    afazeres = [] 

    while True:
        print("\n========== LISTA DE AFAZERES ==========")
        print("1 - Cadastrar Tarefa")
        print("2 - Visualizar Tarefas")
        print("3 - Concluir Tarefa")
        print("4 - Reabrir Tarefa")
        print("5 - Editar Tarefa")
        print("0 - Sair")
        print("=========================================")

        opcao = input("Escolha uma opção (0-5): ")

        if opcao == '1':
            cadastrarTarefa(afazeres)
        elif opcao == '2':
            visualizarTarefa(afazeres)
        elif opcao == '3':
            concluirTarefa(afazeres)
        elif opcao == '4':
            reabrirTarefa(afazeres)
        elif opcao == '5':
            editarTarefa(afazeres)
        elif opcao == '0':
            print("\nEncerrando lista de afazeres.")
            break
        else:
            print("Digite um número entre 1 e 5 (ou 0 para sair)")

main()