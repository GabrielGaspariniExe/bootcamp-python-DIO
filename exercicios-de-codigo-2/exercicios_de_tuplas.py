'''

Exercícios de Tuplas em Python:
1. Coordenadas:
Dada uma lista de pontos (x, y), calcule a distância de cada um até a origem, mostre com 2 casas e indique o mais distante.

2. Cadastro de funcionários:
Lista de tuplas (nome, cargo, salario). Mostre uma tabela ordenada por salário decrescente, o maior e o menor salário e quem ganha acima da média.
Use * no desempacotamento para ignorar campos.

3. Conversor de tempo:
segundos_para_hms(total) devolve a tupla (h, m, s), e hms_para_segundos(tupla) faz o caminho inverso. Teste a ida e a volta com assert para 5 valores.

4. Imutabilidade e chaves:
Use tuplas (lat, lon) como chaves de um dicionário de cidades. Tente usar uma lista como chave e leia o erro. Crie (1, [2, 3]) e explique por que
t[1].append(4) funciona. Compare (1, 2) < (1, 3).

5. Tuplas nomeadas:
Pesquise collections.namedtuple e crie Aluno(nome, curso, nota). Monte uma lista de alunos, acesse campos pelo nome, ordene por nota e use _replace
e _asdict. Compare com tupla comum e com dicionário: quando cada um é melhor?

'''