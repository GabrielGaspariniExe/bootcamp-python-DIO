'''

Exercício Integrador de Dicionários em Python:
Loja Virtual

Contexto: uma loja guarda estoque, votos de clientes, pedidos e preços em dicionários, e exporta seus dados em JSON. Cada etapa vem de um exercício da lista
de Dicionários. Reaproveite os mesmos dados nas etapas: os produtos dos pedidos devem existir no estoque.

Etapa 1 - Estoque da loja:
Dicionário código → {nome, preço, quantidade}. Menu: vender (diminui a quantidade e recusa se faltar), repor, listar produtos abaixo de um mínimo e calcular o
valor total do estoque.

Etapa 2 - Votação e ranking (produto favorito do mês):
Dada uma lista de votos (nomes de produtos com maiúsculas e espaços variados), conte os votos, mostre o ranking com percentuais e detecte empate no primeiro
lugar.

Etapa 3 - Pedidos aninhados:
Estrutura {id: {cliente, itens: [{produto, qtd, preco}]}}. Calcule o total de cada pedido, o cliente que mais gastou e o produto mais vendido em quantidade.

Etapa 4 - Comprehension e zip:
Com o dicionário de preços do estoque: aumente 10%, filtre os acima de um valor, inverta, ordene por valor e mescle com outro dicionário usando |. Crie um
dicionário a partir de duas listas (nomes e preços).

Etapa 5 - JSON e dados de API:
Monte um dicionário aninhado no estilo de resposta de API (loja com endereço, lista de produtos e pedidos). Acesse campos com segurança, converta para texto
com json.dumps(indent=2) e volte com json.loads. Bônus: uma função recursiva que conta as chaves de todos os níveis.

Critérios de aceite:
- Nenhum acesso direto a chave que possa não existir
- Percentuais e valores em dinheiro com 2 casas
- Quantidade em estoque nunca fica negativa

'''