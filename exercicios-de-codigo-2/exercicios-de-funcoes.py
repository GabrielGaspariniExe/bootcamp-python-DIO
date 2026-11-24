'''

Exercícios de Funções em Python:
1. Calculadora modular:
Uma função por operação (somar, subtrair, multiplicar, dividir, potência), com divisão por zero tratada. Use um dicionário {'+': somar, ...} para
escolher a função pelo símbolo digitado.

2. Validadores:
eh_email_valido(texto), eh_senha_forte(senha) (devolvendo (bool, lista_de_motivos)) e tem_formato_de_cpf(texto) (11 dígitos, com ou sem pontuação).
Teste cada uma com 3 casos usando assert.

3. *args e **kwargs:
media(*notas), maior(*numeros), relatorio(titulo, *linhas, separador='-', largura=30) e configurar(**opcoes), que mescla as opções com valores
padrão. Chame também usando *lista e **dicionario.

4. Recursão:
fatorial, fibonacci, soma_digitos, potencia e inverter(texto), todas recursivas. Meça fibonacci(30) ingênuo e depois com um dicionário de
resultados guardados. O que acontece com uma recursão sem caso base?

5. Gerenciador de tarefas:
O estado fica numa lista de dicionários passada por parâmetro, sem global: adicionar_tarefa(tarefas, descricao, prioridade='media'),
concluir_tarefa(tarefas, id), listar(tarefas, apenas_pendentes=False) e resumo(tarefas). Menu em laço e assert nas funções que não imprimem.

'''