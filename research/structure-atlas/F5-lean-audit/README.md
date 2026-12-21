# F5 · Nezávislý audit Lean formalizace věty E (PR #29)

**Verdikt: PŘIJMOUT.** Formalizace v PR #29 (`3d8bf16`) dokazuje větu E z PR #27 (`6dfb0af`) v plném znění. Jsou v ní jen tři standardní axiomy. Výsledek je reprodukovatelný z čisté kopie. Dvanáct nálezů je drobných nebo informativních a týkají se protokolu a formulací, ne formalizace.

Začněte [posudkem](REPORT.md). Podrobnosti: [shoda výroku](STATEMENT.md) · [důvěra a ověřovače](TRUST.md) · [rozdíly důkazů](DIFFERENCES.md) · [rozsah ověření pro článek](SCOPE.md) · [reprodukce](REPRODUCE.md).

Reprodukce jedním příkazem (Lean 4.35.0 na `PATH`, commit `3d8bf16` v klonu):

```bash
bash research/structure-atlas/F5-lean-audit/scripts/run-f5.sh
```

| Adresář | Obsah |
|---|---|
| `audit/F5Audit/Target.lean` | nezávislé znění věty E, importuje jen `Init` — jediný soubor, který je třeba číst |
| `audit/F5Audit/Meaning.lean` | `audit_E : TargetE` z vět PR #29 |
| `audit/F5Audit/Content.lean`, `Sharp.lean` | důsledky a vyvrácení blízkých nepravdivých variant, jen z `audit_E` |
| `audit/negative/` | zdroje, které musí kontrola odmítnout |
| `scripts/` | `run-f5.sh`, čtení exportu `f5_scan.py`, sken zdrojů `lean_tokens.py`, mutace exportu |
| `logs/run-f5.log` | log posledního úplného běhu (cesty nahrazeny proměnnými) |

Formalizace ani rukopis nebyly změněny. Nikdo nebyl kontaktován.
