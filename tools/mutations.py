#!/usr/bin/env python3
"""Mutate isolated copies, require the named spec gate to reject each fault."""
import json
import shutil
import tempfile
from pathlib import Path
from check import ROOT, CheckFailure, check


def edit_json(root, name, operation):
    path = root / name
    value = json.loads(path.read_text())
    operation(value)
    path.write_text(json.dumps(value, indent=2) + '\n')


def mutate(root, name):
    req = 'requirements/phobos.json'
    if name == 'wording_drift':
        edit_json(root, req, lambda d: d['requirements'][0].update(statement='Altered obligation.'))
    elif name == 'duplicate_requirement':
        edit_json(root, req, lambda d: d['requirements'].append(d['requirements'][0].copy()))
    elif name == 'self_verification':
        edit_json(root, req, lambda d: d['requirements'][0].update(verifier=d['requirements'][0]['owner']))
    elif name == 'unsupported_qualification':
        edit_json(root, req, lambda d: d['requirements'][0].update(status='qualified'))
    elif name == 'missing_rfc':
        edit_json(root, req, lambda d: d['requirements'][0].update(rfc='docs/rfcs/missing.md'))
    elif name == 'missing_manifest_policy':
        edit_json(root, 'fixtures/manifest-valid.json', lambda d: d.pop('acceptance_policy_hash'))
    elif name == 'posterior_corruption':
        edit_json(root, 'fixtures/forecast-valid.json', lambda d: d['regime_probabilities'][0].update(probability=0.9))
    elif name == 'open_manifest_object':
        edit_json(root, 'schemas/manifest.schema.json', lambda d: d.update(additionalProperties=True))
    elif name == 'broken_link':
        with (root / 'README.md').open('a') as f:
            f.write('\n[Missing](not-present.md)\n')
    else:
        raise ValueError(name)


def main():
    check(quiet=True)
    faults = {'wording_drift':'S2', 'duplicate_requirement':'S2', 'self_verification':'S2',
              'unsupported_qualification':'S2', 'missing_rfc':'S2', 'missing_manifest_policy':'S1',
              'posterior_corruption':'S1', 'open_manifest_object':'S1', 'broken_link':'S3'}
    for name, gate in faults.items():
        with tempfile.TemporaryDirectory(prefix='phobos-spec-mutation-') as directory:
            root = Path(directory)
            for folder in ('docs', 'requirements', 'schemas', 'fixtures', 'plans', 'specs',
                           'research', 'reference', 'universes', 'invariants', 'counterexamples',
                           'benchmarks', 'tools', 'community'):
                shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns('__pycache__'))
            shutil.copy2(ROOT / 'README.md', root / 'README.md')
            mutate(root, name)
            try:
                check(root, quiet=True)
            except CheckFailure as exc:
                if not str(exc).startswith(gate + ':'):
                    raise AssertionError(f'{name}: wrong rejection {exc}') from exc
            else:
                raise AssertionError(f'Surviving mutation: {name}')
    print(f'S5 PASS: {len(faults)} isolated specification mutations rejected by expected gate')

if __name__ == '__main__':
    main()
