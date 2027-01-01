# IEB-013 | Contrato de Dados Bronze

## 1.Objetivo

Esse seguimento serve para realizar a auditoria e testes da função save_bronze.py onde criamos o arquvio JSON de dados extraídos da fonte do banco Central.

## 2.Estrutra Obrigatória dos dados

- Raiz: objeto JSON com 'metadata' (objeto) e 'data' (lista).
- 'metadata.source': texto não vazio.
- 'metadata.series_code': inteiro, esperado '432' para a Selic.
- 'metadata.indicator': texto não vazio.
- 'metadata.extracted_at': timestamp ISO 8601 com fuso horário.
- 'metadata.pipeline_version': texto não vazio.
- 'metadata.record_count': inteiro igual ao número de registros em 'data'.
- Cada registro em 'data': objeto com 'data' no formato 'DD/MM/AAAA' e 'valor' numérico finito.
- Datas repetidas no mesmo arquivo: erro.
- Lista vazia: aviso, não erro estrutural. Defina política mais restritiva se necessário.

## 3.Execução

a partir da raiz do repositório, com o ambiente installado e as dependencias, devemos executar os comandos.

```text
python -m pytest tests/test_bronze_contract.py -v
python -m inteligencia_economica.validation.bronze_contract --input data/bronze/bcb/selic --output reports/ieb013_audit.json
```

### 4.Decisões e limitações

- Contrato baseado no formato da Sprint 01, não é a versão final, não é o schema ofcial da API.
- Valoes são validados com Decimal; não se impõe faixa econômica arbitária.
- Não se verifica continuidade diária, porque datas ausentes podem corresponder a períodos sem publicação.
- Não se compara o conteúdo com a fonte online; essa reconciliação será feita separadamente.
- Arquivos JSON auxiliares dentro do diretório também serão auditados; use um diretório exlcusivo da série.
- A validade do arquivo não garante a correção econômica da informação.

### 5.Critérios de aceite

- [x] Testes locais passam.
- [x] Todos os arquivos Bronze esperados foram encontrados.
- [x] Arquivos aprovados têm estrutura, metadados e registros válidos.
- [x] Falhas são registradas no relatório e investigadas.
- [x] O contrato e suas limitações estão documentados no GitHub.