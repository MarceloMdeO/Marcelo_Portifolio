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

- [ ] Escopo e arquiterura registrados  
- [ ] Repositorio organizado e funcionado
- [ ] Ambiente e dependencias reproduzíveis  
- [ ] Conector de dados reais e fontes oficiais
- [ ] Armazenamento de dados bronze e metadados
- [ ] Validações e testes automatizados
- [ ] CI executar com sucesso
- [ ] README perminte a reprodução por tercieros
- [ ] Versão `v.0.1.0`
