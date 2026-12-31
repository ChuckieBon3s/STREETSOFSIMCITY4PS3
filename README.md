# STREETSOFSIMCITY4PS3

![Streets of SimCity PS3 project icon](artwork/ICON0.PNG)

> **Bring your own game data.** No disc image, original executable, playable data or generated game code is distributed here.

This experimental project translates the US CD version of Streets of SimCity into C on a Linux PC. It tests whether the translated code can use the guest memory interface from SimCopter PS3 alpha.4. The goal is a native PS3 HEN build. There is no playable PS3 package yet.

## Reproduce the lift

Use Linux or WSL with Python 3.10+, venv and recent GCC. Work on a Linux filesystem. Leave your disc image outside the checkout.

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 lift.py --verify-only "/path/to/StreetsOfSimCity.iso"
bash test.sh
python3 lift.py "/path/to/StreetsOfSimCity.iso"
python3 check.py
```

The first command that reads the disc checks the executable locally. The test and lift download pinned build tools and a compatibility header from GitHub. Only the tool URLs are requested. The disc stays on your machine.

The supported executable is at `/EXE/STREETS.EXE;1` and has SHA-256 `55e7cee2415fb766e8cb5daf77750dabd247dce961de87127946695752c82c1a`. Other editions stop before translation.

| Local path | Contents |
| --- | --- |
| `.private/streetsofsimcity/work/functions.json` | Function catalog |
| `.private/streetsofsimcity/work/lift_stats.json` | Generation statistics |
| `.private/streetsofsimcity/src/recomp/gen/` | C translation units, declarations and dispatch table |

Keep the entire `.private` directory private. Never attach generated code, game files or compiled game packages to issues or releases.

## What the checks establish

See [measured US disc results](RESULTS.md) for translation counts, the x87 adapter and remaining work.

GitHub Actions runs the synthetic memory probe on Linux and checks tracked paths for common game files. The probe exercises unaligned loads, little-endian byte order and floating-point storage. The local check uses GCC to parse generated C with bounded guest memory enabled. These tests cannot establish correct execution on the PS3.

## Porting plan

1. Resolve any compiler interface differences. Map the original PE sections and imports into bounded guest memory. Verify dispatch from the Streets entry point.
2. Implement the Streets-specific Windows service calls and present the 640 × 480 indexed software framebuffer through the PS3 graphics backend.
3. Test menu input, the garage and one driving route before adding audio, widescreen or performance changes. Record RPCS3 and hardware results separately.

## Upstream projects

- [Streets of SimCity recompilation](https://github.com/sp00nznet/streetsofsimcity) provides the game-specific catalog, rasterizer handling and C generation driver.
- [PCRecomp](https://github.com/sp00nznet/pcrecomp) supplies PE analysis, x86 disassembly and translation.
- [SIMCOPTER4PS3](https://github.com/ChuckieBon3s/SIMCOPTER4PS3) supplies the alpha.4 compatibility header. SimCopter game addresses and patches are excluded.
- [pycdlib](https://github.com/clalancette/pycdlib), [pefile](https://github.com/erocarrera/pefile) and [Capstone](https://github.com/capstone-engine/capstone) handle ISO reading, PE parsing and instruction decoding.
- [PSL1GHT](https://github.com/ps3dev/PSL1GHT) and [ps3dev](https://github.com/ps3dev/ps3dev) are planned for native linking and packaging.

See [sources.json](sources.json) for the exact upstream revisions and file digests. Upstream code retains its own licenses. This independent project is unaffiliated with Maxis or Electronic Arts.
