#!/usr/bin/env python3
"""Check the draft specification; never infer scientific qualification."""
import argparse
import json
import math
import re
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]

class CheckFailure(Exception):
    pass

def require(condition, gate, message):
    if not condition:
        raise CheckFailure(f'{gate}: {message}')

def read_json(path):
    def reject(value):
        raise ValueError(f'Non-JSON constant: {value}')
    return json.loads(path.read_text(), parse_constant=reject)

def validate(value, schema):
    Draft202012Validator(schema).validate(value)
    if value.get('kind') == 'estimate':
        lo, hi = value['uncertainty']['lower'], value['uncertainty']['upper']
        if not lo <= value['probability'] <= hi:
            raise ValueError('probability outside uncertainty interval')
        states = value['regime_probabilities']
        if len({s['state'] for s in states}) != len(states):
            raise ValueError('duplicate regime')
        if abs(math.fsum(s['probability'] for s in states) - 1) > 1e-12:
            raise ValueError('posterior does not normalize')

def check(root=ROOT, quiet=False):
    schemas = {}
    for path in sorted((root / 'schemas').glob('*.schema.json')):
        schema = read_json(path)
        Draft202012Validator.check_schema(schema)
        schemas[str(path.relative_to(root))] = schema
    for name in ('requirements', 'gates'):
        data_path = 'requirements/phobos.json' if name == 'requirements' else 'requirements/gates.json'
        try:
            validate(read_json(root / data_path), schemas[f'schemas/{name}.schema.json'])
        except Exception as exc:
            raise CheckFailure(f'S1: invalid {data_path}: {exc}') from exc
    cases = read_json(root / 'fixtures/index.json')['cases']
    require(len(cases) >= 9, 'S1', 'fixture corpus unexpectedly reduced')
    require(len({c['file'] for c in cases}) == len(cases), 'S1', 'duplicate fixture entry')
    for case in cases:
        require(case['schema'] in schemas, 'S1', 'unknown fixture schema')
        require((root / case['file']).is_file(), 'S1', 'missing fixture')
        try:
            validate(read_json(root / case['file']), schemas[case['schema']])
            actual = True
        except Exception:
            actual = False
        require(actual == case['valid'], 'S1', f"fixture verdict mismatch: {case['file']}")
    requirements = read_json(root / 'requirements/phobos.json')['requirements']
    gates = read_json(root / 'requirements/gates.json')['gates']
    require({g['id'] for g in gates} == {f'G{i}' for i in range(9)}, 'S2', 'gate ID coverage')
    prd = (root / 'docs/prd/PHOBOS-PRD-v0.1.0.md').read_text()
    matches = re.findall(r'^\*\*(PHO-[A-Z]{3}-\d{2})\*\* — (.+)$', prd, re.M)
    require(len(matches) == len(dict(matches)), 'S2', 'duplicate PRD requirement')
    normative = dict(matches)
    ids = [r['id'] for r in requirements]
    require(len(ids) == len(set(ids)), 'S2', 'duplicate registry requirement')
    require(set(ids) == set(normative), 'S2', 'PRD and registry ID mismatch')
    for r in requirements:
        require(r['statement'] == normative[r['id']], 'S2', f"wording drift: {r['id']}")
        require(r['owner'] != r['verifier'], 'S2', f"self-verification: {r['id']}")
        require((root / r['rfc']).is_file(), 'S2', f"missing RFC: {r['id']}")
        require(r['id'] in (root / r['rfc']).read_text(), 'S2', f"RFC missing trace: {r['id']}")
        require(r['status'] not in ('implemented', 'qualified') or r['evidence'], 'S2', f"unsupported status: {r['id']}")
    links = 0
    for path in sorted(root.rglob('*.md')):
        if any(p.startswith('.') for p in path.relative_to(root).parts):
            continue
        for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text()):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:', target) or target.startswith('#'):
                continue
            target = target.split('#')[0]
            require((path.parent / target).exists(), 'S3', f'broken link: {path.relative_to(root)} -> {target}')
            links += 1
    if not quiet:
        print(f'S1 PASS: {len(schemas)} schemas, {len(cases)} positive/negative fixtures')
        print(f'S2 PASS: {len(requirements)} requirements, G0–G8 traceability')
        print(f'S3 PASS: {links} local file links (anchors/external URLs not checked)')
    return len(requirements)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=ROOT)
    args = parser.parse_args()
    try:
        check(args.root)
    except Exception as exc:
        raise SystemExit(str(exc)) from exc
