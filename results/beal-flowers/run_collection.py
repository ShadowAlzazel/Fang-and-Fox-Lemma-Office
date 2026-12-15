#!/usr/bin/env python3
"""Verify and reproduce the Fang & Fox Beal collection without changing its data.

Default: verify collection hashes, then run all five audited programs in a
temporary copy. Standard library only; mpmath is an optional extra numerical
check in the dynamics audit. --plots requires the recorded plotting packages.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


ROOT = Path(__file__).resolve().parent


def verify_collection():
    """Verify every indexed payload against the collection-level manifest."""
    manifest = json.loads((ROOT/'COLLECTION_MANIFEST.json').read_text())
    entries = manifest['files']
    seen = set()
    for entry in entries:
        relative = Path(entry['path_relative_to_beal_folder'])
        if relative.is_absolute() or '..' in relative.parts or str(relative) in seen:
            raise ValueError(f'Unsafe or duplicate manifest path: {relative}')
        seen.add(str(relative))
        path = ROOT/relative
        data = path.read_bytes()
        if len(data) != entry['bytes'] or hashlib.sha256(data).hexdigest() != entry['sha256']:
            raise ValueError(f'Content differs from collection manifest: {relative}')
    print(f'PASS: {len(entries)} payload files match their SHA-256 hashes.')
    return manifest


def run_program(path, label):
    """Run an included program; display details if an assertion or command fails."""
    result = subprocess.run([sys.executable,str(path)],cwd=path.parent,
                            capture_output=True,text=True)
    if result.returncode:
        print(result.stdout)
        print(result.stderr,file=sys.stderr)
        raise RuntimeError(f'{label} failed with exit code {result.returncode}')
    print(f'PASS: {label}')


def reproduce(working, *, include_originals=False, plots=False):
    """Rerun audited certificates in a disposable or separately saved copy."""
    audit = working/'03_arithmetic_audit'
    shutil.copytree(ROOT/'03_arithmetic_audit',audit,
                    ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
    names = ['audit_exact_checks.py','audit_dynamics.py','cycle_certificate.py',
             'height_lab.py','resultant_ledger.py']
    for name in names:
        run_program(audit/name,name)
    cycle=json.loads((audit/'cycle_certificate.json').read_text())
    heights=json.loads((audit/'height_results.json').read_text())['controls']
    resultants=json.loads((audit/'resultant_results.json').read_text())
    if cycle['status'] != 'EXACT_INTERVAL_CERTIFICATE_PASS':
        raise RuntimeError('Exact cycle certificate did not pass')
    if cycle['distinguished_critical_point_capture']['capture_step'] != 28:
        raise RuntimeError('Critical capture result differs from the recorded certificate')
    positive=sum(v['rows'][-1]['strictly_positive_canonical_height_certified']
                 for v in heights.values())
    if len(heights) != 9 or positive != 8 or len(resultants['controls']) != 9:
        raise RuntimeError('Recorded arithmetic control counts do not match')
    if include_originals:
        original = working/'00_02_originals'
        shutil.copytree(ROOT/'00_02_originals',original,
                        ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        for name in ['stage_01_beal_exact_verification_script.py',
                     'stage_02_beal_belyi_newton_lab_script.py']:
            run_program(original/name,f'historical source: {name}')
        print('Historical source programs ran; their original theorem/status labels remain subject to the audits.')
    if plots:
        run_program(audit/'plot_stage03.py','three mathematical figures')
    print('PASS: least period four, seed capture at step 28, nine height controls, and nine ordinary resultants.')
    print('Lean receipt pending. These certificates do not prove Beal.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify-only',action='store_true',help='Check hashes without rerunning programs')
    parser.add_argument('--include-originals',action='store_true',help='Also run the two historical source programs')
    parser.add_argument('--plots',action='store_true',help='Also regenerate the three PNG figures')
    parser.add_argument('--keep-results',type=Path,help='Save the reproduced working tree to a new directory')
    args=parser.parse_args()
    if args.verify_only and (args.include_originals or args.plots or args.keep_results):
        parser.error('--verify-only cannot be combined with reproduction options')
    if args.keep_results and args.keep_results.exists():
        parser.error('--keep-results must name a new directory')
    verify_collection()
    if args.verify_only:
        return
    with tempfile.TemporaryDirectory(prefix='fang-fox-beal-') as temporary:
        working=Path(temporary)/'reproduced'
        working.mkdir()
        reproduce(working,include_originals=args.include_originals,plots=args.plots)
        if args.keep_results:
            shutil.copytree(working,args.keep_results,
                            ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
            print(f'Reproduced files saved to {args.keep_results.resolve()}')


if __name__ == '__main__':
    main()
