# Exercícios de Código 2: Listas, Tuplas, Conjuntos, Dicionários e Funções

Pasta de prática do bootcamp **DIO x Vivo (Python)**. Reúne **25 exercícios**, um arquivo por exercício, para fixar as estruturas de dados nativas do Python e o uso de funções. Cada arquivo começa com o enunciado em um comentário e pode ser executado sozinho.

## O que foi estudado

### Listas
- Criação, indexação e fatiamento (`[inicio:fim:passo]`)
- Métodos: `append`, `insert`, `extend`, `remove`, `pop`, `sort`, `sorted`, `count`
- Compreensão de listas (*list comprehension*), inclusive com condição e com dois laços
- Listas de listas (matrizes) e o cuidado com referências
- Lista usada como fila (FIFO) e como pilha (LIFO)

### Tuplas
- Imutabilidade e a diferença para listas
- Desempacotamento, inclusive com `*`
- Retorno múltiplo de funções
- Tuplas como chaves de dicionário e como elementos ordenáveis
- Tuplas nomeadas (`namedtuple`)

### Conjuntos
- Criação, `add`, `remove`, `discard` e a regra de elementos únicos
- Operações: união, interseção, diferença e diferença simétrica (`|`, `&`, `-`, `^`)
- Relações entre conjuntos: `issubset`, `issuperset`, `isdisjoint`
- Remoção de duplicados e normalização de dados
- Desempenho de busca em conjunto vs lista

### Dicionários
- Criação, acesso, inclusão, alteração e remoção de chaves
- `.get()`, `.items()`, `.keys()`, `.values()` e `KeyError`
- Dicionários aninhados e listas de dicionários
- Contagem, agrupamento e ranking
- *Dict comprehension*, `zip` e mesclagem com `|`
- Conversão de e de para JSON (`json.dumps` e `json.loads`)

### Funções
- Parâmetros, retorno e diferença entre `print` e `return`
- Valores padrão, `*args` e `**kwargs`
- Funções como valores (dicionário de funções)
- Escopo e mutabilidade (sem `global`)
- Recursão e cache de resultados
- Docstrings e testes simples com `assert`

## Exercícios

| ☐ | Arquivo | Assunto |
|---|---|---|
| ☐ | `listas_01_lista_de_compras.py` | Menu com adicionar, remover e listar itens, sem repetidos |
| ☐ | `listas_02_mediana_e_moda.py` | Média, mediana, moda e amplitude sem bibliotecas |
| ☐ | `listas_03_fila_de_atendimento.py` | Lista como fila e como pilha |
| ☐ | `listas_04_tabuleiro_matriz.py` | Matriz 4x4, marcação de posições e referências |
| ☐ | `listas_05_fatiamento_e_compreensao.py` | Fatiamento, comprehension e lista achatada |
| ☐ | `tuplas_01_coordenadas.py` | Distância de pontos `(x, y)` até a origem |
| ☐ | `tuplas_02_cadastro_funcionarios.py` | Ordenação e filtros em lista de tuplas |
| ☐ | `tuplas_03_conversor_de_tempo.py` | Retorno múltiplo e tupla como parâmetro |
| ☐ | `tuplas_04_imutabilidade_e_chaves.py` | Tuplas como chaves e conteúdo mutável por dentro |
| ☐ | `tuplas_05_namedtuple.py` | `namedtuple` vs tupla comum vs dicionário |
| ☐ | `conjuntos_01_emails_unicos.py` | Normalização e remoção de duplicados |
| ☐ | `conjuntos_02_permissoes.py` | Perfis de acesso com operações de conjuntos |
| ☐ | `conjuntos_03_corretor_de_texto.py` | Palavras desconhecidas e repetidas |
| ☐ | `conjuntos_04_loteria.py` | Sorteio sem repetidos e interseção de acertos |
| ☐ | `conjuntos_05_conjunto_vs_lista.py` | Medição de tempo e Big O na prática |
| ☐ | `dicionarios_01_estoque_da_loja.py` | Dicionário aninhado e regras de venda e reposição |
| ☐ | `dicionarios_02_votacao_e_ranking.py` | Contagem de votos, percentuais e empate |
| ☐ | `dicionarios_03_pedidos_aninhados.py` | Totais por pedido, cliente e produto |
| ☐ | `dicionarios_04_comprehension_e_zip.py` | Transformações com comprehension, `zip` e `|` |
| ☐ | `dicionarios_05_json_e_dados_de_api.py` | Dados no estilo de API e módulo `json` |
| ☐ | `funcoes_01_calculadora_modular.py` | Uma função por operação e dicionário de funções |
| ☐ | `funcoes_02_validadores.py` | Validadores com retorno `(bool, motivos)` |
| ☐ | `funcoes_03_args_e_kwargs.py` | `*args`, `**kwargs` e valores padrão |
| ☐ | `funcoes_04_recursao.py` | Recursão e cache de resultados |
| ☐ | `funcoes_05_gerenciador_de_tarefas.py` | Mini sistema com funções e estado por parâmetro |



## Principais aprendizados

> Preencher ao terminar: 3 a 5 coisas que ficaram claras.

-
-
-

## Dificuldades e como resolvi

> Preencher: o que travou, o que foi pesquisado e qual aula foi reassistida.

| Exercício | Dificuldade | Como resolvi |
|---|---|---|
| | | |

## Próximos passos

- Desafio de projeto: *Otimizando o Sistema Bancário com Funções Python*
- Refazer os exercícios marcados como difíceis após 3 a 7 dias, sem consultar
- Orientação a objetos e testes automatizados
