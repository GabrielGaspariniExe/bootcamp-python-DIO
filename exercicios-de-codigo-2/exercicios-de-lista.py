'''

Exercícios de Listas em Python:
1. Lista de compras:
Menu em laço: adicionar item, remover pelo nome, mostrar a lista numerada e limpar tudo. Não aceite itens repetidos, ignorando maiúsculas.'''

menu = """
    LISTA DE ITENS ORGANIZADA
     (DIGITAR APENAS ITENS)
---------------------------------
    [A] Adicionar Item
    [R] Remover Item
    [V] Visualizar Lista
    [E] Excluir Lista
    
"""

lista = []
item_adicionado = ""

while True:
    opcao = input(menu)
    
    if opcao == "A":
        item_adicionado = input(print(""))
        lista.append(item_adicionado)
        print(f"Item {item_adicionado} adicionado na lista.")
    else:
        print("Erro")
    break

print(lista)




'''2. Mediana e moda:
Leia números até digitar 0 e calcule, sem bibliotecas, a média, a mediana (atenção a quantidades pares e ímpares), a moda (tratando empates)
e a amplitude.

3. Fila de atendimento:
Use uma lista como fila (o primeiro a chegar é o primeiro a sair): chegar, atender o próximo e mostrar a fila com a posição de cada pessoa.
Trate fila vazia. Bônus: refaça como pilha e compare.

4. Tabuleiro 4x4:
Crie uma matriz de zeros, deixe o usuário marcar posições (linha e coluna) com 1, mostre o tabuleiro formatado, conte as marcadas e diga se alguma
linha ou coluna está completa. Teste criar a matriz com [[0] * 4] * 4, marque uma posição e descubra por que mais de uma linha muda.

5. Fatiamento e comprehension: Com list(range(1, 21)), gere os quadrados dos pares, os múltiplos de 3 em ordem inversa, os 5 últimos e um a cada 3.
Depois "achate" [[1, 2], [3], [4, 5, 6]] numa lista simples.

'''