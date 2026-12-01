'''

Exercício Integrador de Funções em Python:
Caixa de Ferramentas

Contexto: você vai montar uma biblioteca de funções e um aplicativo que a utiliza. Cada parte vem de um exercício da lista de Funções. Nenhuma função
pode usar global.

Parte 1 - Calculadora modular:
Uma função por operação (somar, subtrair, multiplicar, dividir, potência), com divisão por zero tratada. Use um dicionário {'+': somar, ...} para escolher a
função pelo símbolo digitado.

Parte 2 - Validadores:
eh_email_valido(texto), eh_senha_forte(senha) (devolvendo (bool, lista_de_motivos)) e tem_formato_de_cpf(texto) (11 dígitos, com ou sem pontuação). Teste cada
uma com 3 casos usando assert.

Parte 3 - *args e **kwargs:
media(*notas), maior(*numeros), relatorio(titulo, *linhas, separador='-', largura=30) e configurar(**opcoes), que mescla as opções com valores padrão. Chame
também usando *lista e **dicionario.

Parte 4 - Recursão:
fatorial, fibonacci, soma_digitos, potencia e inverter(texto), todas recursivas. Meça fibonacci(30) ingênuo e depois com um dicionário de resultados guardados.
O que acontece com uma recursão sem caso base?

Parte 5 - Gerenciador de tarefas (aplicativo final):
O estado fica numa lista de dicionários passada por parâmetro: adicionar_tarefa(tarefas, descricao, prioridade='media'), concluir_tarefa(tarefas, id),
listar(tarefas, apenas_pendentes=False) e resumo(tarefas). Menu em laço e assert nas funções que não imprimem. O aplicativo deve reaproveitar pelo menos duas
funções das partes anteriores (por exemplo, relatorio para imprimir o resumo e uma validação para a descrição da tarefa).

Critérios de aceite:
- Funções de lógica não leem input nem imprimem
- Docstring em todas as funções
- assert cobrindo um caso normal e um de borda de cada função pura

'''