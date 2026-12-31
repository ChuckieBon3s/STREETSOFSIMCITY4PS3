# US CD translation results

The executable identified in the README produced these results using the pinned tool versions and a fresh work directory.

| Measurement | Result |
| --- | ---: |
| Catalog entries | 23,976 |
| Code range covered by the catalog | 97.2% |
| Additional outside branch targets | 4 |
| Lifted entries | 23,980 |
| Translation errors reported | 0 |
| Entries without a recognized terminator | 322 |
| Generated C lines including dispatch | 7,885,416 |
| Generated lines including the header | 7,909,400 |
| Windows imports | 330 across 16 DLLs |

The 322 entries are a diagnostic count. The branch walk found no path to a recognized endpoint such as a return or a tail call. Some entries may overlap other functions. No runtime behavior has been inferred from these counts.

## Alpha.4 interface

The current PCRecomp emitter expects two x87 operations missing from the alpha.4 header. The local adapter maps the stack depth and reset operations to the default array implementation. It explicitly rejects ring and local stack configurations. The synthetic test checks two pushes, a pop and reset, as well as memory layout. It does not exercise the game.

Run `python3 imports.py` after a local lift to list imports by DLL. Prioritize the software renderer and startup path. KERNEL32 and USER32 account for 165 imports together. The 37 Glide and 35 OpenGL imports require a separate assessment of which paths actually run. The import count alone does not indicate how many new implementations are needed.

GCC 14.2 on Linux passed syntax checks for all 60 generated function units and the dispatch unit with bounded guest memory and the array-stack adapter enabled. PowerPC compilation, linking, startup, graphics, sound and driving remain untested.
