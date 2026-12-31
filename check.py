"""Host-side interface test, without linking or executing the game."""
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parent / '.private'
game = root / 'streetsofsimcity'
stats = json.loads((game / 'work/lift_stats.json').read_text())
gen = game / 'src/recomp/gen'
units = sorted(gen.glob('recomp_*.c'))
if len(units) != stats['files'] + 1 or stats['errors'] or not stats['lifted']:
    raise SystemExit('Incomplete lift')
for unit in units:
    print(unit.name, flush=True)
    subprocess.run(['gcc', '-std=gnu11', '-fsyntax-only', '-Werror=implicit-function-declaration',
                    '-DHLE_BOUNDED_MEMORY', '-include', str(root.parent / 'streets_x87.h'), '-I', str(root / 'include'), str(unit)], check=True)
print('Passed', len(units), 'host syntax checks')
