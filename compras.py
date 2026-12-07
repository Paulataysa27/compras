compras = []

while True:
    menu = int(input("\nMenu\n"
                 "\t1 - Adicionar produto\n"
                 "\t2 - Ver lista\n"
                 "\t3 - Remover Item\n"
                 "\t0 - Sair\n"))
    
    if menu == 0:
        print("\tEncerrando Sistema...\n")
        break
        
    if menu == 1:
        item = input("\tDigite o item que deseja adicionar\n")
        compras.append(item)
        
    if menu == 2:
        for produto in compras:
            print(f"\tLista: {produto}\n")
            
    if menu == 3:
        remover = input("\tDigite o item que deseja remover:\n")
        if remover in compras:
            compras.remove(remover)
            print(f"\t'{remover}' removido com sucesso!\n")
        else:
            print("\tItem não encontrado na lista.\n")