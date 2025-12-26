tarefas = []

while True:
    print("\n=== TO-DO LIST ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        tarefa = input("Digite a nova tarefa: ")
        tarefas.append(tarefa)
        print("✅ Tarefa adicionada!")

    elif opcao == "2":
        if len(tarefas) == 0:
            print("📭 Nenhuma tarefa cadastrada.")
        else:
            print("\n📋 Tarefas:")
            for i, tarefa in enumerate(tarefas):
                print(f"{i + 1}. {tarefa}")

    elif opcao == "3":
        if len(tarefas) == 0:
            print("⚠️ Não há tarefas para remover.")
        else:
            for i, tarefa in enumerate(tarefas):
                print(f"{i + 1}. {tarefa}")

            numero = int(input("Digite o número da tarefa para remover: "))
            tarefa_removida = tarefas.pop(numero - 1)
            print(f"❌ Tarefa removida: {tarefa_removida}")

    elif opcao == "4":
        print("👋 Saindo do programa...")
        break

    else:
        print("❌ Opção inválida!")
