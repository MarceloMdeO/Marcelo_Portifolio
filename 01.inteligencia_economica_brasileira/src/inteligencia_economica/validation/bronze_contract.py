import argparse
import json
import re
from datetime import datetime, timezone
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED_META = ("source", "series_code", "indicator", "extracted_at", "pipeline_version", "record_count")

def audit_payload(payload: object, *, expeced_series: int = 432) -> dict:
    errors = []
    warnings = []

    if not isinstance(payload, dict):
        return {'valid': False,
                'record_count': 0,
                'errors': ['Deve ser um JSON'],
                'warnings': []}

    meta = payload.get('metadata')
    records = payload.get('data')

    if not isinstance(meta, dict):
        errors.append('metadata deve ser objeto')
        meta = {}
    
    meta = normalize_metadata(meta)

    if not isinstance(records, list):
        errors.append('Dados devem ser uma lista')
        records = []

    for field in REQUIRED_META:
        if field not in meta:
            errors.append(f"metadada.{field} ausente")

    if type(meta.get('series_code')) is not int or meta.get('series_code') != expeced_series:
        errors.append('metadata.series_code incorreto')

    if not isinstance(meta.get('source'), str) or not meta.get('source', '').strip():
        errors.append("metadata.indicator inválido")

    if not isinstance(meta.get('pipeline_version'), str) or not meta.get('pipeline_version', '').strip():
        errors.append('metadata.pipeline_version inválido')

    if not isinstance(meta.get('record_count'), int) is not int or meta.get('record_count') != len(records):
        errors.append('metadata.record_count difere de base')

    if not validate_extraction_timestamp(meta.get("extracted_at")):
        errors.append("metadata.extracted_at inválido")
                                         
    seen = set()
    previous = None

    for index, row in enumerate(records):
        prefix = f'data[{index}]'
        if not isinstance(row, dict):
            errors.append(f'{prefix}: registro não é objeto')
            continue

        data_str = row.get('data')
        if not isinstance(data_str, str) or not re.fullmatch(r'\d{2}/\d{2}/\d{4}', data_str):
            errors.append(f'{prefix}: data ausente ou formato inválido')
        else:
            try:
                day = datetime.strptime(data_str, '%d/%m/%Y').replace(tzinfo=timezone).astimezone(timezone)
                if day in seen:
                    errors.append(f'{prefix}: data duplicada {data_str}')
                if previous and day < previous:
                    warnings.append(f'{prefix}: ordem cronológica decrescente')

                seen.add(day)
                previous = day

            except ValueError:
                errors.append(f'{prefix}: data impossível')
        
        raw = row.get('valor')
        if not isinstance(raw, (str, int, float)) or isinstance(raw, bool):
            errors.append(f'{prefix}: valor ausente ou tipo inválido')
        else:
            try:
                number = Decimal(str(raw).replace(',', '.'))
                if not number.is_finite():
                    errors.append(f'{prefix}: valor não finito')
            except InvalidOperation:
                errors.append(f'{prefix}: valor não numérico')

    if not records:
        warnings.append('data está vazia')

    return {'valid': not errors, 'record_count': len(records), 'errors': errors, 'warnings': warnings}

def audit_file(path: Path, *, expected_series: int = 432) -> dict:

    try:
        payload = json.loads(path.read_text(encoding='utf-8'))
        result = audit_payload(payload, expeced_series=expected_series)

    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        result={'valid': False, 'record_count': 0, 'errors': [f'Falha de leitura no JSON: {type(exc).__name__}'], 'warnings': []}
    
    return {'file': str(path), **result}

def audit_directory(root: Path, *, expectec_series: int = 432) -> dict:
    
    files= sorted(root.rglob('*.json')) if root.is_dir() else []
    results = [audit_file(path, expected_series=expectec_series) for path in files]
    
    return {'root': str(root), 'total_files': len(files),
            'passed': sum(r['valid'] for r in results),
            'failed': sum(not r['valid'] for r in results),
            'files': results}

def normalize_metadata(metadata: dict) -> dict:

    normalized = metadata.copy()

    if "indicator" not in normalized:
        normalized["indicator"] = normalized.get("indocador")

    if "record_count" not in normalized:
        normalized["record_count"] = normalized.get("record count")

    return normalized

def validate_extraction_timestamp(value: str) -> bool:

    if not isinstance(value, str):
        return False

    try:
        timestamp = datetime.fromisoformat(value)
        if timestamp.tzinfo is not None:
            return True

    except ValueError:
        pass

    try:
        datetime.strptime(value, "%Y-%m-%d_%H-%M-%S").replace(tzinfo=timezone).astimezone(timezone)
        return True

    except ValueError:
        return False

def main() -> int:

    parser = argparse.ArgumentParser(description='Audita arquivos Bronze do BCB')
    parser.add_argument('--input', type = Path, default = Path('data/bronze/selic'))
    parser.add_argument('--output', type = Path, default = Path('reports/ieb013_audit.json'))
    parser.add_argument('--series', type = int, default = 432)

    args = parser.parse_args()
    report = audit_directory(args.input, expectec_series=args.series)
    args.output.parent.mkdir(parents = True, exist_ok = True)
    args.output.write_text(json.dumps(report, indent = 2, ensure_ascii= False), encoding = 'utf-8')

    print(f"Auditados: {report['total_files']} | Aprovadoos: {report['passed']} | Reprovados: {report['failed']}")
    print(f'Relatório: {args.output}')

    return 0 if report['total_files'] > 0 and report['failed'] == 0 else 1

if __name__ == '__main__':
    raise SystemExit(main())
