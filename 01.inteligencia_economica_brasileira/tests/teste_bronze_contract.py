import json

from inteligencia_economica.validation.bronze_contract import audit_directory, audit_payload


def sample():
    return {'metadata': {'source': 'Banco Central do Brasil', 'series_code': 432, 'indicator': 'selic', 'extracted_at': '2026-12-25T12:00:00+00:00', 'pipeline_version': '0.1.0', 'record_count':2},
            'data': [{'data': '02/01/2025', 'valor': '12.25'}, {'data': '03/01/2025', 'valor':'12.25'}]}

def test_valid():
    assert audit_payload(sample())['valid']

def test_count_mismatch():
    p = sample(); p['metadata']['record_count'] = 5
    assert not audit_payload(p)['valid']

def test_duplicate_date():
    p = sample(); p['data'][1]['data'] = p['data'][0]['data']
    assert any('duplicada' in e for e in audit_payload(p)['errors'])

def test_invalid_number():
    p = sample(); p['data'][0]['valor'] = 'NaN'
    assert not audit_payload(p)['valid']

def test_bad_date():
    p = sample(); p['data'][0]['data'] = '31/02/2025'
    assert not audit_payload(p)['valid']

def test_bad_metadata():
    p = sample(); del p ['metadata']['source']
    assert not audit_payload(p)['valid']

def test_invalid_json(tmp_path):
    (tmp_path / 'bad.json').write_text('invalid', encoding = 'utf-8')
    result = audit_directory(tmp_path)
    assert result['failed'] == 1

def test_directory(tmp_path):
    (tmp_path / 'valid.json').write_text(json.dumps(sample()), encoding = 'utf-8')
    report = audit_directory(tmp_path)
    assert report['passed'] == 1 and report ['failed'] == 0

def test_legacy_metadata():
    payload = {"metadata":{
        "source": "Banco Central do Brasil",
        "series_code": 432,
        "indicador": "selic",
        "extracted_at": "2026-12-27_18-04-38",
        "pipeline_version": "0.1.0",
        "record count": 2,
    },
        "data": [
            {
                "data": "02/01/2025",
                "valor": "12.25",
            },
            {
                "data": "03/01/2025",
                "valor": "12.25",
            },
        ],
    }
    
    result = audit_payload(payload)

    assert result["valid"] is True
    assert result["record_count"] == 2
    assert len(result["warnings"]) > 0
