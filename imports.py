"""Summarize the local porting workload without publishing addresses."""
from pathlib import Path
import pefile

exe = Path(__file__).resolve().parent / '.private/streetsofsimcity/game/Streets.exe'
with pefile.PE(str(exe)) as pe:
    modules = sorted(pe.DIRECTORY_ENTRY_IMPORT, key=lambda m: -len(m.imports))
    for module in modules:
        print(f'{module.dll.decode("ascii"):20} {len(module.imports):4}')
    print(f'{"Total":20} {sum(len(m.imports) for m in modules):4}')
