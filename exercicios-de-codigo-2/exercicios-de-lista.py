'''Exercícios de Listas em Python:
1. Lista de compras:
Menu em laço: adicionar item, remover pelo nome, mostrar a lista numerada e limpar tudo.
Não aceite itens repetidos, ignorando maiúsculas.'''

menu = """
    LISTA DE ITENS ORGANIZADA
     (DIGITAR APENAS ITENS)
---------------------------------
    [A] Adicionar Item
    [R] Remover Item
    [V] Visualizar Lista
    [E] Excluir Lista
    [F] Finalizar Listagem
    
"""

lista = []

while True:
    opcao = input(menu).strip().upper()

    if opcao == "A":
        item_adicionado = input("Digite o item que você deseja adicionar: ").strip()
        
        # Verifica se o item já existe ignorando maiúsculas/minúsculas
        if any(item.lower() == item_adicionado.lower() for item in lista):
            print(f"O item '{item_adicionado}' já está na lista.")
        elif item_adicionado:
            lista.append(item_adicionado)
            print(f"Item '{item_adicionado}' adicionado na lista.")

    elif opcao == "R":
        item_removido = input("Digite o item que deseja remover: ").strip()
        # Busca o item na lista ignorando maiúsculas/minúsculas para remover
        encontrado = next((item for item in lista if item.lower() == item_removido.lower()), None)
        
        if encontrado:
            lista.remove(encontrado)
            print(f"Item '{encontrado}' foi removido da lista.")
        else:
            print("Item não encontrado na lista.")

    elif opcao == "V":
        if not lista:
            print("A lista está vazia.")
        else:
            # Percorre a lista usando nomes distintos para índice e item
            for indice, item in enumerate(lista, start=1):
                print(f"{indice}: {item}")

    elif opcao == "E":
        lista.clear()  # Parênteses adicionados para executar a limpeza
        print("A lista foi excluída.")

    elif opcao == "F":
        print(f"Lista criada: {lista}\nObrigado por usar a JurandasList!")
        break

    else:
        print("Escolha uma das opções exatas do menu.")

