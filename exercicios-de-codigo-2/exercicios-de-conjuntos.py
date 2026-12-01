'''

Exercício Integrador de Conjuntos em Python:
Portal do Clube

Contexto: um clube tem cadastro de membros, perfis de acesso, um mural de mensagens, um sorteio de brindes e relatórios. Cada etapa vem de um exercício
da lista de Conjuntos. Organize o arquivo em 5 seções com comentários e teste uma etapa de cada vez.

Etapa 1 - E-mails únicos:
Dada uma lista de e-mails de cadastro com repetições e maiúsculas misturadas, padronize (sem espaços nas pontas e em minúsculas), remova os duplicados,
mostre quantos havia e a lista final ordenada.

Etapa 2 - Permissões:
Crie conjuntos de permissões para os perfis admin, editor e leitor. Mostre as permissões efetivas de um membro com dois perfis, o que o editor tem e o
leitor não, o que há em comum entre os perfis e se o admin contém todas as permissões do editor.

Etapa 3 - Corretor simples (mural de mensagens):
Com um conjunto de palavras válidas e o texto de uma mensagem, mostre as palavras desconhecidas, as repetidas (usando um conjunto auxiliar enquanto
percorre o texto) e o percentual de palavras válidas.

Etapa 4 - Loteria (sorteio de brindes):
Sorteie 6 números únicos de 1 a 60, leia 6 números do membro (sem repetidos e dentro do intervalo), mostre os acertos e classifique: 4 é quadra, 5 é quina,
6 é sena.

Etapa 5 - Conjunto vs lista:
Gere 50.000 números com repetições. Remova os duplicados de duas formas (laço com in numa lista e set) e meça o tempo. Meça também a busca de um item em
lista e em conjunto. Escreva 3 linhas, em comentário, ligando o resultado a Big O.

Critérios de aceite:
- Conjunto em todo lugar onde há pertinência ou unicidade
- Normalização antes de qualquer comparação
- Entradas inválidas da etapa 4 não derrubam o programa

'''