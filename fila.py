print("Fila de atendimento")
fila = []
filaprioritaria = []

while True: 
    print("Digite 1 para adicionar um cliente a fila de Prioridade  ")
    print("Digite 2 para adicionar um cliente")
    print("Digite 3 para atender um cliente ")
    print("Digite 4 para ver as filas completas")
    print("Digite 5 para sair ")

    opcao = input("Escolha uma opção:")

    if opcao == "1": 
        if len(filaprioritaria) < 5: 
            nomepri = input("Nome do cliente Prioritário: ")
            filaprioritaria.append(nomepri)
            print("Cliente adicionado a fila prioritária! ")
        else: 
            print("A Fila prioritária está cheia!")
    if opcao == "2":
        if len(fila) < 5: 
            nome = input("Nome: ")
            fila.append(nome) # adiciona o cliente ao final da fila 
            print("Cliente adicionado a fila!")
        else: 
            print("A fila já está cheia! ")
            
    elif opcao == "3": 
        if len(filaprioritaria) > 0: 
            clientepri = filaprioritaria.pop(0)
            print("Cliente Atendido! Próximo!")
        else: 
            if len(filaprioritaria) == 0:  # verifica quantos clientes tem na fila 
                cliente = fila.pop(0) # remove o primeiro cliente da fila 
                print("Cliente atendido! Próximo!")
            else: 
                print("Fila Vazia!")
    elif opcao == "4": 
        print("Fila de prioridades: ", filaprioritaria)
        print("Fila atual: ", fila )
    elif opcao == "5": 
        print("Fila encerrada!")
        break



   


