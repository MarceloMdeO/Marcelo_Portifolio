# IEB-014 - Silver transformation

## 1.Objetivo

A transformação dos dados na camada silver serve para produzir um a base padronizada de dados, em formato em parquet, para uso na modelagem e na produção da base em PostgreSQL. Implementar uma trasnformação reproduzível de JSON para Parquet, sem alterar os arquivos originais da camda bronze.

## 2.Origem dos dados

Os dados utilizados são os arquivos em JSON criados na camada bronze, cada arquivo tem um timestamp indicando quando foram extraídos.

## 3. Contrato Bronze utilizado

Para execução da camada silver e transformação dos dados, primeiro precisamos fazer uma validação dos dados na camada bronze, utilizando o resultado aprovado para criar a camada silver.

## 4. Esquema da camada Silver
```mermaid
flowchart TD
A[JSON Bronze original] --> B[Transformation]
B --> C[Silver Parquet]
C --> D[Validação dos dados]
```

## 5.Conversões realizadas

A primeira conversão é a convresão do arquivo JSON original em bronze para o arquivo final em parquet. Nesse função cria um arquivo históricom todas as extrações e um arquivvo com apenas a última extração realizada. Para isso utilizamos a data completa com o a hora de extração para determinar qual arquivo json é o último.

## 6.Regras de duplicação

## 7.Estratégia de rastreabilidade

Para rastrear os arquviso, utilizamos o timestamp dentro nos nomes dos arquivos assim, fazemos uma checagem das datas com os horários.

## 8.Resultados do testes

Os testes de validação funcinanaram, tendo primeiro verificando a duplicidade de arquvios e depois com os erros de digitação verificados nas versões. 
Os primeiros erros que foram encontrados foram de digitação de algumas variávies que foram consertadas e versonadas no github. 

## 9.Limitações

A limitação mais importante é que os aqurivos Bronze já forma aprovados na auditoria anterior, caso não tenho sido aprovados. Temos alugns pontos que precisamos fazer para antes de implementação na produção final.

- Normalização de timestamps com diferentes formatos.
- Detecção de revisões históricas
- Tratamento de conflitos entre extrações
- Validação do esquema Parquet

## 10.Execução do código

Para executar essa etapa é necessário acessar a pasta raiz e digitar o seguinte código

```text
python -m inteligencia_economica.transformation.run_silver
```

## 11. Critérios de aceite
- [ ] Testes locais passaram.
- [ ] Todos os aqurivos Silver forma encontrados.
- [ ] Arquvios aprovados tem estrutura e funcionalidade testados.
- [ ] Falhas foran regsitradas e corrigidas
- [ ] Documentação feita e postada no github.
