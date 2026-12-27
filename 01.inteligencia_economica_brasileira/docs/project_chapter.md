# Projetct Chapter 01 | Sprint 1

**Projeto:** Plataforma de inteligência macroeconômica brasileira  
**Repositorio:** `inteligecia_economica_brasil`  
**Versão do documento:** Versão 1.0  
**Status:** Em Desenvolvimento  
**Autor:** Marcelo Miranda de Oliveira  
**Tempo desemvolvimento:** 7 dias / 30 horas de trabalho  

## 1.Resumo

Plataforma de inteligência macroeconômica brasileira, é uma plataforma de ingestão tratamento e análise dos indicadores macroeconômicos brasileiros. O projeto será baseado em python, com o versionamento dentro de um pasta publica no [Github Portifolio](https://github.com/MarceloMdeO/Marcelo_Portifolio.git), com conexão com o Banco Central para acesso a base do dados, com preservção dos dados utilizados na camada bronze, seguido da validação e testes automatizados de verficação, com integração contínua.

## 2.Contexto e problema

Os indicarores econômicos brasileiros, são dados públicos que são divulgados mensalmente pelo governo federal, porém os dados apresentam diferentes formatos dependendo do governo ou de políticas do executivos de apresentação dos resultados. Esse fato dificulta a analise dos dados e a integrção das informações com outras bases, como indicadores de investimento em educação, ciência e no agronegócio. Esse projeto propõem uma padronização da extração dos dados e preparação para integração co outras bases publicas.

**Pergunta alvo do projeto:** Como construir uma base de dados confiavel dos indicadores ecônomicos oficiais que permitam integrar análises interdiciplinares para tomada de desição

## 3. Objetivo do projeto

### Objetivo Geral

Entregar uma versão funcional e testada de um pipeline de ingestão de dados de econômicos, com execução local e documentação dentro do repositório do GitHub. Junto teremos um painel no Powre BI mostrando os principais indicadores e como e o status da base.

Entregar uma versão funcional e testada de um pipeline de ingestão de dados de econômicos, com execução local e documentação dentro do repositório do GitHub.

### Objetivos específicos

1. Definir o escopo e arquitetura do projeto
2. Criar o repositório no Github do projeto com a organização e versionamento
3. Configurar o ambiente em python no VS Code  e a lista de dependencias
4. Criar e implementar um conector parametrizado com a API do Banco Central
5. Preservar os dados originais  e metadados de extração
6. Validação dos dados, formatos das informações e padronização
7. Automatizar verificações de qualidade e testes em CI
8. Publicar as instruções para execução do projeto

## 4.Escopo

### Atividades sprint

- Série piloto: meta da taxa Selic, sujeita a confirmação do código e metadados do catalogo de Banco Central
- Período de análise dos dados: 01/01/2015 até 31/12/2025
- Extarção dos dados do http, com timeout, e limite de tentativas de acesso a base de dados
- Armazenamento dos dado em JSON no nivel Bronze, mantendo as extrações anteriores.
- Registro da fonte e código de série, com data de extração e versão do pipeline
- Validações básicas e testes unitários com chamadas http
- Github Actions para testes
- Documentação técnicas e publicação da versão  `v.0.1.0`.

### Fora do escopo do projeto

- Banco em PostgreSQL, e Airflow e infraestrutura em nuvem
- Modelos de machine learning ou de inferencia casual
- Ingestão de dados de outras bases do governo

### 5.Fontes de Dados

| **Item**                   | **Definição inicial**                     |
| -------------------------- | ------------------------------------------|
| Fonte                      | Banco Central do Brasil, base publica SGS |
| Indicaor                   | Selic                                     |
| Código candidato           | Verificar antes de postar                 |
| Unidade esperada           | Data e valor em %                         |
| Frequencia da origem       | Serie temporal                            |
| Frequencia de atualizações | Mensal                                    |
| Periodo inicial            | 2015-2025                                 |

Fontes Oficiai de dados:
    - Banco Central: [Banco Central do Brasil](https://dadosabertos.bcb.gov.br)
    - API SIDRA do IBGE: [API SIDRA do IBGE](https://apisidra.ibge.gov.br/)

Regra de trabalho: A base de dados original não pode ser alterada as mudanças irão ocorrer em etapas posteriores

### 6.Arquitetura da Sprint 1

```mermaid
flowchart TD
    A[Configuração YAML] --> B[Conector HTTP Banco Central] 
    B--> C[Resposta Original + metadados] 
    C --> D[Camada Bronze - Json]
    D --> E[Validações e relatórios de qualidade]
    E --> F[Execução local + testes + Github Actions]
```

### 7.Stack tecnológica

- VS Code, Git e GitHub
- Python, httpx, pandas, YAML
- pytest para testes e ruff para lint
- JSON para dados brutos; O formato parquet será para as camadas Silve e Ouro
- Github actions para o CI

### 8.Estrutura de arquivos

```text
01.inteligencia_economica_brasileira/
├── .github/workflow/ci.yml
├──  configs/indicators.yml
├──  data/bronze
├──  docs/project_chapter.md
├──  docs/architecture.md
├──  src/economic_inteligence/
    ├── ingestion/bcb.py
    ├── storege/bronze.py
    ├── validation/schema.py
├── tests/
├── env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

### 9. Backlog e cronograma

|**ID**|**Tarefa**|**Duração - horas**|
|-------|----------|:------------------:|
|IEB-001|Definir escopo e indicadores|3|
|IEB-002|Criar Repositório Github|0,5|
|IEB-003|Estrutura de pastas|0,5|
|IEB-004|Configura python e ambiente|1|
|IEB-005|Congigurar depedencias e qualidade|1|
|IEB-006|Criar congiguração de indicadores|2|
|IEB-007|Desenvolver conector BCB|2|
|IEB-008|Implementar armazenamento Bronze|0,5|
|IEB-009|Implementar validações|0,5|
|IEB-010|Criar testes automatizados|1|
|IEB-011|Criar github actions|1|
|IEB-012|Documentar e publicar `v.0.1.0`|3|

Estimativa de tempo de trabalho de 16 horas dividido em 2 dias de trabalho

### 10.Entregáveis e critérios de aceite

|**Entregável**|**Critério de aceite**|
|--------------|----------------------|
|Repositório|Estrutra definida e commits rastreáveis|
|Ambiente|Instalação do ambiente e criação do arquivo enviroment.yml|
|Conector|Consulta finalizada e parametrizada sem erros|
|Armazenamento Bronze|Dados originais preservados com os metadados|
|Validação|Desvios no esquema e erros na base de dados|
|Testes|Casos de suscesso, timeout, erro HTTP, JSON com errro e respsota vazia|
|CI|Lint e testes executados|
|Documentação|Instrução de instalação, testes e limitações|
|Release|Tag da versão `v.0.1.0` sem erros|

### 11.Métricas de sucesso

- **Reprodutibilidade:** execução documentada e ambiente funcionando
- **Integridade:** sem alterações na base fora do pipeline
- **Rastreabilidade:** alterações indicadas no git de versonamento
- **Qualidade:** verificações automatizadas na branch main
- **Resiliência:** falhas na extração ou erros durante a montagem da base
- **Manutenção:** cógidos separados para cada etapa, ingestão, armazenamento e validação e testes

### 12.Riscos e mitigação

|**Risco**|**Ação de redução**|
|---------|-------------------|
|Mudanção na API ou nos metadados|Conector isolado e testes documentados|
|Limites ou indisponibilidade da API|Timeout, novas tentativas|
|Revisão dos dados e vazios|Prezevar a extração e sinalizar mudanças|
|Duplicidade na execução|Indicadores de extração e política de reprocessamento dos dados|
|Vazamento de credenciais|.gitignore, .env.example revisão antes dos commits|
|Escopo excessivo|Revisão do escopo e deixar dentro do que é possível|
|Diferenças entre sistemas operacionais|Instruções de ambiente e dependencias declaradas|

### 13.Premissas e depedencias

- Acesso ao software VS Code, pyhton, git e o github
- A fonte publica deve estar acessivel durante os testes
- O código da série, a unidade política de consulta serão confirmados na documentação
- Esforço de desenvolvimento individual, tempo de desenvolvimento pode variar de pessoa ou grupo

### 14.Check list da Sprint 1

- [x] Escopo e arquiterura registrados  
- [x] Repositorio organizado e funcionado
- [x] Ambiente e dependencias reproduzíveis  
- [x] Conector de dados reais e fontes oficiais
- [x] Armazenamento de dados bronze e metadados
- [x] Validações e testes automatizados
- [x] CI executar com sucesso
- [x] README perminte a reprodução por tercieros
- [x] Versão `v.0.1.0`

## Project Chapter 02 | Sprint 02

**Nome:** Data Transformation and Analytical Modeling  
**Duração estimada:** 2 semanas de trabalho - 40 a 45 horas de trabalho

## 1. Objetivos

### Objetivo principal

Transformar os dados econômicos coletado em conjuntos de dados padronizados que possam ser utilizados para análises e modelagem preditiva.

### Objetivos específicos da Sprint 02

    a. Camada Silver de dados  
    b. Padronização dos indicadores da base, deixar no mesmo formato todos os dados dos indicadores  
    c. Tratamentos dos dados, avaliar dados ausentes, duplicados, resolver os problemas dentro da base  
    d. Criar o armazenamento dos dadso em formato parquet  
    e. Criar a integração com um banco de dado em SQL no PostgreSQL  
    f. Modelagem dimensional dos dados  
    g. Camada Gold de dados  
    h. Testes de qualidade e integração  
    i. Preparação da base com integração para o Power BI

## 2. Arquiterura da Sprint 02

```mermaid
    flowchart TD
        A[Banco Central] --> B[Ingestão Python]
        B --> C[Bronze Json Original]
        C --> D[Transformações Pandas / Python]
        D --> E[Silver Parquet padronizado]
        E --> F[PostgreSQL]
        F --> G[Gold Modelo dimensional]
        G --> H[Power BI conexão]
```

## 3. Backlog técnico da Sprint 02

|**ID**|**Atividade**|**Prioridade**|**Estimativa - horas**|
|------|---------|:----------:|:----------:|
|IEB-013|Revisar o contrato de dados branze|Alta|1|
|IEB-014|Criar o módulo de transformação Silver|Alta|3|
|IEB-015|Padronizar as datas e o valoes|Alta|1,5|
|IEB-016|Implementar tratamento de duplicações|Alta|1,5|
|IEB-017|Armazenar Silver em Parquet|Alta|2|
|IEB-018|Configurar PostgreSQL em Docker|Alta|4|
|IEB-019|Criar modelo dimensinal SQL|Alta|3|
|IEB-020|Desenvolver camada Gold|Alta|2|
|IEB-021|Criar testes de qualidade|Alta|3|
|IEB-022|Integrar pipeline Bronze -> Gold|Alta|4|
|IEB-023|Atualizar documentação|Baixa|3|

**Estimativa:** 28 horas de trabalho.

## 4. Organização das atividades

### Enehgenharia de dados

**1. IEB-013**  

Revisar os dados da camada Bronze.  
Verificar:

- Estrutura dos arquivos JSON gerados
- Metadados obtidos
- Formato e periodo das datas
- Tipos das variaveis nos arquivos
- Check de duplicações de dados
- Integridade dos registros

**Entregável:** contrato de dados documentado.

**2. IEB-015 e IEB-015**

Construir o módulo de dados Silver.  
Criar: arquivo em python em src/inteligencia_economica/transformation/silver.py

- Ler os arquivos na camda Bronze
- Extrair registros
- Converter as datas para o formato internacional dd/mm/aaaa
- Converter valores numéricos para o formato de números
- Padronizar os nomes das colunas
- Identificar dados com problemas

Modelo de saída:

|**Coluna**|**Tipo**|
|----------|:--------:|
|indicator_code|Integer|
|reference_date|Date|
|value|Decimal|
|source|String|
|unit|String|
|estraction_timestamp|Timestamp|

**3. IEB-016**

Impementação da função de verificação e correção da duplicidade de dados.
Regras:

- Identificar duplicações por indicador e data.
- Preservar histórico de extrações.
- Documentar critérios de seleção.
- Evitar exclusões silenciosas.

**4. IEB-017**

Criar a camada Silver no formato Parquet.
Criar: arquivo em python em src/inteligenica_economica/storage/silver.py

Resultado esperado:  
data/
└── silver/
    └── bcb/
        └── selic/
            └── selic.parquet

### Banco de dados em SQL e modelagem

**5. IEB-018**

Configurar PostgreSQL com Docker Compose
Criar os arquvios:

- compose.yaml
- .env.example

Objetivo:

- Criar banco de dados em SQL.
- Configurar conexção do banco de dados.
- Testar pesesitência a query.
- Documentar execução local.

**6. IEB-019**

Contruir o modelo de tableas dimensional

|**Nome tabela**|**Descrição**|
|---------------|-------------|
|dim_indicator|Informações sobre os indicadores econômicos|
|dim_date|Dimensão temporal|
|fact_economic_indicator|Observações econômicas por indicador e data|

A granularidade original da principal taxa será mantida para futuras agregações.

**7. IEB-020**

Implementar a camda Gold.
Criar indicadores derivados:

- Valor de fechamento mensal da Selic.
- Variação em pontos percentuais da taxa.
- Média mensal.
- Valor mínimo.
- Valor máximo.
- Desvio padrão.

**8. IEB-021 a IEB-023**

Testar, integrar e documentar a sprint 02

Implemntar:

- Testes unitários.
- Testes de integração.
- Validação de esquemas.
- Reconciliação Bronze/Silver.
- Verificação de duplicações.
- Execução completa do pipeline.
- Atualização do README.

## 5. Estrutura de pastas atualizada

brazilian-economic-intelligence/
│
├── configs/
│   └── indicators.yaml
│
├── data/
│   ├── bronze/
│   ├── silver/
│   └── gold/
│
├── docs/
│   ├── project_charter.md
│   ├── architecture.md
│   └── data_dictionary.md
│
├── src/
│   └── economic_intelligence/
│       ├── ingestion/
│       ├── transformation/
│       │   ├── silver.py
│       │   └── gold.py
│       ├── storage/
│       │   ├── bronze.py
│       │   └── silver.py
│       ├── validation/
│       ├── database/
│       │   └── connection.py
│       └── pipelines/
│           └── economic_pipeline.py
│
├── sql/
│   ├── ddl/
│   └── marts/
│
├── notebooks/
├── tests/
├── compose.yaml
└── README.md

## 6. Critérios de conculsão

A Sprint 02 estará concluída quando as seguintes ativides forem entregues

- [ ] Os dados Bronze forem tranformados corretamente.
- [ ] A camada Silver estiver armazenada em Parquet.
- [ ] Datas e valores estiverem padronizados.
- [ ] As regras de duplicação estiverem documentadas.
- [ ] O PostgreSQL estiver fucionando.
- [ ] O modelo dimensional estiver implementado.
- [ ] A camada Gold apresentar indicadores mensais corretos.
- [ ] Os resultados validados junto a fonte original.
- [ ] Passar em todos os testes automatizados.
- [ ] O pipeline completo puder ser reproduzido.
- [ ] A documentação o README estiver atualizado.