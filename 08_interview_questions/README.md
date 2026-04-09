# ==========================================
# PERGUNTAS E RESPOSTAS DE ENTREVISTA
# ==========================================

## PYTHON BÁSICO

### Q1: Qual a diferença entre lista e tupla?
```
Lista: Mutável, pode ser alterada depois de criada
Tupla: Imutável, não pode ser alterada depois de criada

Quando usar:
- Lista: quando você precisa modificar os dados (adicionar, remover, alterar)
- Tupla: quando os dados são constantes (coordenadas, valores fixos)

Performance: Tuplas são mais rápidas por serem imutáveis
```

### Q2: O que é list comprehension? E dict comprehension?
```python
# List comprehension - criar listas de forma concisa
quadrados = [x**2 for x in range(10)]
pares = [x for x in range(20) if x % 2 == 0]

# Dict comprehension
nomes = ["Ana", "Bruno", "Carlos"]
comprimentos = {nome: len(nome) for nome in nomes}
```

### Q3: Diferença entre is e == ?
```
is: Compara identidade (mesmo objeto na memória)
==: Compara valor (igualdade de conteúdo)

Exemplo:
a = [1, 2, 3]
b = [1, 2, 3]
a == b  # True (mesmos valores)
a is b  # False (objetos diferentes na memória)
```

### Q4: O que são *args e **kwargs?
```python
def func(*args, **kwargs):
    print(args)    # Tupla com argumentos posicionais
    print(kwargs)  # Dicionário com argumentos nomeados

func(1, 2, 3, nome="Ana", idade=25)
# args = (1, 2, 3)
# kwargs = {"nome": "Ana", "idade": 25}
```

### Q5: O que é decorador? Dê exemplo.
```python
# Decorador é uma função que modifica o comportamento de outra função
def meu_decorador(func):
    def wrapper(*args, **kwargs):
        print("Antes da função")
        resultado = func(*args, **kwargs)
        print("Depois da função")
        return resultado
    return wrapper

@meu_decorador
def dizer_oi():
    print("Oi!")

dizer_oi()
# Output:
# Antes da função
# Oi!
# Depois da função
```

### Q6: O que é generator? Quando usar?
```python
# Generator produz valores sob demanda (lazy evaluation)
def contador(max):
    n = 0
    while n < max:
        yield n  # Pausa aqui, não termina
        n += 1

# Uso de memória muito menor que criar lista
for i in contador(1000000):
    print(i)  # Processa um por vez
```

---

## PANDAS

### Q7: Como lidar com valores nulos?
```python
# Detectar
df.isnull().sum()  # Conta nulos por coluna

# Remover
df.dropna()  # Remove linhas com qualquer nulo
df.dropna(axis=1)  # Remove colunas com qualquer nulo

# Preencher
df.fillna(0)  # Com zero
df.fillna(df.mean())  # Com média
df.fillna(method="ffill")  # Forward fill (propaga último valor)
df.fillna(method="bfill")  # Backward fill
```

### Q8: Difference between merge and concat?
```python
# concat: empilha DataFrames (mesmas colunas)
df1 = pd.DataFrame({"A": [1, 2], "B": [3, 4]})
df2 = pd.DataFrame({"A": [5, 6], "B": [7, 8]})
pd.concat([df1, df2])  # 4 linhas

# merge: junta DataFrames por coluna/índice (como SQL JOIN)
vendas = pd.DataFrame({"cliente_id": [1, 2], "valor": [100, 200]})
clientes = pd.DataFrame({"id": [1, 2], "nome": ["Ana", "Bruno"]})
pd.merge(vendas, clientes, left_on="cliente_id", right_on="id")
```

### Q9: groupby().agg() - como usar?
```python
df.groupby("categoria").agg({
    "valor": ["sum", "mean", "count"],  # Múltiplas agregações
    "quantidade": "max"                   # Agregação única
})
```

### Q10: Como otimizar performance de Pandas?
```python
# 1. Usar tipos adequados
df["idade"] = df["idade"].astype("int32")  # Menos memória que int64

# 2. Evitar loops - usar vetorização
# BAD: for i in range(len(df)): df.loc[i, "novo"] = df.loc[i, "a"] * df.loc[i, "b"]
# GOOD: df["novo"] = df["a"] * df["b"]

# 3. Usar query para filtros complexos
df.query("idade > 25 and cidade == 'SP'")

# 4. chunk processing para arquivos grandes
for chunk in pd.read_csv("grande.csv", chunksize=10000):
    process(chunk)
```

---

## SQL

### Q11: Qual a diferença entre WHERE e HAVING?
```
WHERE: Filtra ANTES da agregação
HAVING: Filtra DEPOIS da agregação

Exemplo:
SELECT cliente_id, SUM(valor) as total
FROM vendas
WHERE data >= '2024-01-01'  -- Filtra linhas primeiro
GROUP BY cliente_id
HAVING SUM(valor) > 1000     -- Filtra grupos depois
```

### Q12: O que é Window Function? Dê exemplo.
```sql
-- Window functions calculam valores em relação a um "window" de linhas
-- Não agrupam como GROUP BY, mantêm todas as linhas

SELECT
    data,
    valor,
    SUM(valor) OVER (ORDER BY data) as running_total,  -- Soma acumulativa
    AVG(valor) OVER (PARTITION BY mes) as media_mes,    -- Média por partição
    ROW_NUMBER() OVER (ORDER BY valor DESC) as ranking
FROM vendas
```

### Q13: INNER vs LEFT vs RIGHT vs FULL JOIN
```
INNER: Apenas registros que existem em AMBOS
LEFT: Todos da esquerda +匹配的 da direita (ou NULL)
RIGHT: Todos da direita +匹配的 da esquerda (ou NULL)
FULL: Todos de ambos (NULL onde não há match)
```

### Q14: O que é CTE? Quando usar?
```sql
-- CTE = Common Table Expression (WITH clause)
-- Substitui subqueries, mais legível

WITH vendas_2024 AS (
    SELECT * FROM vendas WHERE data >= '2024-01-01'
),
totais AS (
    SELECT cliente_id, SUM(valor) as total
    FROM vendas_2024
    GROUP BY cliente_id
)
SELECT c.nome, t.total
FROM totais t
JOIN clientes c ON t.cliente_id = c.id
ORDER BY t.total DESC
```

---

## ETL & DATA ENGINEERING

### Q15: O que é idempotência? Por que é importante?
```
Idempotência: Executar a mesma operação múltiplas vezes
produz o mesmo resultado.

Exemplo:
- DELETE id=1 (executado 1x ou 10x = mesmo efeito)
- INSERT sem idempotency = duplica dados!

Importante para:
- Retry automático em falhas
- Processamento paralelo
- Debugging e replay
```

### Q16: Como implementar carga incremental?
```python
# 1. Salvar checkpoint (último ID ou timestamp processado)
last_id = get_checkpoint()

# 2. Extrair apenas dados novos
query = f"SELECT * FROM tabela WHERE id > {last_id} ORDER BY id"

# 3. Processar e carregar

# 4. Atualizar checkpoint
save_checkpoint(max_id_from_batch)
```

### Q17: O que é data validation? Exemplos.
```python
# Schema validation
assert df["id"].dtype == int
assert df["email"].str.contains("@").all()

# Business rules
assert df["valor"] >= 0
assert df["data"] <= datetime.now()
assert df["status"].isin(["pending", "completed", "cancelled"]).all()

# Uniqueness
assert not df.duplicated(subset=["id"]).any()

# Completeness
assert df.isnull().sum().sum() == 0
```

### Q18: Difference between batch and streaming?
```
Batch: Processa grandes volumes de dados em lotes
- Scheduled (diário, semanal)
- Alto throughput
- Latência alta (horas)

Streaming: Processa dados em tempo real
- Event-driven
- Processa um por um ou micro-batches
- Latência baixa (segundos/milissegundos)

Ferramentas:
- Batch: Spark, Airflow, Luigi
- Streaming: Kafka, Flink, Spark Streaming
```

---

## SYSTEM DESIGN

### Q19: Como você desenharia um pipeline de dados para ETL?
```
1. EXTRACT
   - Fontes: DBs, APIs, Files, Streams
   - Conexões seguras
   - Error handling

2. TRANSFORM
   - Validação de schema
   - Limpeza de dados
   - Enriquecimento (joins)
   - Agregações

3. LOAD
   - Data Warehouse (Snowflake, BigQuery, Redshift)
   - Data Lake (S3, GCS)
   - Near real-time (Kafka, Kinesis)

4. ORCHESTRATION
   - Airflow, Prefect, Dagster
   - Scheduling
   - Monitoring
   - Alerting

5. DATA QUALITY
   - Profiling
   - Lineage
   - Testing
   - Documentation
```

### Q20: Como você lida com dados duplicados?
```
Opções:
1. DISTINCT - remove duplicatas na query
2. ROW_NUMBER() - identifica duplicatas
3. deduplicate() - marca/remove na carga

Escolha depende de:
- Se éOLTP (prevenir entrada) vs OLAP (limpar depois)
- Requisitos de audit trail
- Performance
```

---

## EXERCÍCIOS DE CÓDIGO

### Exercício 1: inverter dicionário
```python
def inverter_dict(d):
    return {v: k for k, v in d.items()}
```

### Exercício 2: encontrar duplicatas
```python
def tem_duplicatas(lista):
    return len(lista) != len(set(lista))
```

### Exercício 3: flatten lista aninhada
```python
def flatten(lista):
    resultado = []
    for item in lista:
        if isinstance(item, list):
            resultado.extend(flatten(item))
        else:
            resultado.append(item)
    return resultado
```

### Exercício 4: groupby sem pandas
```python
from collections import defaultdict

def group_by(lista, key_func):
    grupos = defaultdict(list)
    for item in lista:
        grupos[key_func(item)].append(item)
    return dict(grupos)

# Uso
nomes = ["Ana", "Bruno", "Carlos"]
group_by(nomes, len)  # {3: ["Ana"], 5: ["Bruno", "Carlos"]}
```

### Exercício 5: merge de dois dicts
```python
def merge_dicts(d1, d2):
    return {**d1, **d2}  # Python 3.5+

# Com sobrescrita de valores duplicados
def merge_dicts_override(d1, d2):
    d1.update(d2)
    return d1
```
