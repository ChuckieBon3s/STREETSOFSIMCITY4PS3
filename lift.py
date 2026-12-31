"""Prepare a private Streets static recompilation from an owned US disc."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parent
EXE = '55e7cee2415fb766e8cb5daf77750dabd247dce961de87127946695752c82c1a'


def read_disc(path):
    import pycdlib
    from io import BytesIO
    iso = pycdlib.PyCdlib()
    iso.open(str(path))
    output = BytesIO()
    try:
        iso.get_file_from_iso_fp(output, iso_path='/EXE/STREETS.EXE;1')
    finally:
        iso.close()
    data = output.getvalue()
    if hashlib.sha256(data).hexdigest() != EXE:
        raise SystemExit('Unsupported Streets.exe revision. No lift performed.')
    return data


def sources(folder):
    for name, (url, digest) in json.loads((ROOT / 'sources.json').read_text()).items():
        target = folder / name
        if target.exists():
            data = target.read_bytes()
        else:
            with urlopen('https://raw.githubusercontent.com/' + url, timeout=60) as f:
                data = f.read()
        if hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit('Unexpected source contents: ' + name)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('iso', type=Path)
    parser.add_argument('--verify-only', action='store_true')
    args = parser.parse_args()
    data = read_disc(args.iso)
    print('Verified Streets.exe', EXE, flush=True)
    if args.verify_only:
        return
    folder = ROOT / '.private'
    sources(folder)
    streets = folder / 'streetsofsimcity'
    (streets / 'game').mkdir(exist_ok=True)
    (streets / 'game/Streets.exe').write_bytes(data)
    env = dict(os.environ, PCRECOMP=str(folder / 'pcrecomp'))
    for script in ('tools/catalog.py', 'run_lift.py'):
        subprocess.run([sys.executable, script], cwd=streets, env=env, check=True)
    stats = json.loads((streets / 'work/lift_stats.json').read_text())
    print(stats)
    if stats['errors'] or not stats['lifted']:
        raise SystemExit('Review lift statistics before proceeding.')


if __name__ == '__main__':
    main()
