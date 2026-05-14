def carregar_tarefas():
    try:
        with open("tarefas.txt", "r", encoding="utf-8") as arquivo:
            return [linha.strip() for linha in arquivo]
    except FileNotFoundError:
        return[]
    
def salvar_tarefas(tarefas):
    with open("tarefas.txt", "w", encoding="utf-8") as arquivo:
        for tarefa in tarefas:
            arquivo.write(f"{tarefa}\n")

def exibir_menu():
    print("\n--- LISTA DE TAREFAS ---")
    print("1. Adicionar tarefa")
    print("2. Ver tarefas")
    print("3. Remover tarefa")
    print("4. Sair")
    return input("Escolha uma opção: ")

def main():
    tarefas = carregar_tarefas()

    while True:
        opcao = exibir_menu()

        if opcao == "1":
            nova_tarefa = input("Digite a tarefa: ")
            tarefas.append(nova_tarefa)
            salvar_tarefas(tarefas)
            print("Tarefa adicionada!")

        elif opcao == "2":
            print ("\nSua Lista: ")
            if not tarefas:
                print ("A lista esta vazia.")
            else:
                for i, tarefa in enumerate(tarefas, 1):
                    print(f"{i}. {tarefa}")

        elif opcao == "3":
            if not tarefas:
                print("Nada para remover.")
                continue

            try:
                indice = int(input("Número da tarefa para remover: "))
                removida = tarefas.pop(indice - 1)
                salvar_tarefas(tarefas)
                print(f"Tarefa '{removida}' removida!")
            except (ValueError, IndexError):
                print("Número inválido! Tente novamente")

        elif opcao == "4":
            print("Saindo... Até logo!")
            break

        else:
            print("Opção inválida.")

if __name__ == "__main__":
    main()
