print("Fila de atendimento")
fila = []
while True: 
    print("Digite 1 para adicionar um cliente  ")
    print("Digite 2 para atender o cliente")
    print("Digite 3 para ver a fila ")
    print("Digite 4 para sair ")

    opcao = input("Escolha uma opção:")

    if opcao == "1": 
        if len(fila) < 5: 
            nome = input("Nome: ")
            fila.append(nome) # adiciona o cliente ao final da fila 
            print("Cliente adicionado a fila!")
        else: 
            print("A fila já está cheia! ")
            
    elif opcao == "2": 
        if len(fila) > 0:  # verifica quantos clientes tem na fila 
            cliente = fila.pop(0) # remove o primeiro cliente da fila 
            print("Cliente atendido! Próximo!")
        else: 
            print("Fila Vazia!")
    elif opcao == "3": 
        print("Fila atual: ", fila )
    elif opcao == "4": 
        print("Fila encerrada!")
        break
    
    else: 
        print("Opção inválida!")


   


