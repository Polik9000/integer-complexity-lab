# F5 · Reprodukční protokol

## Předpoklady

| Položka | Hodnota použitá v auditu |
|---|---|
| Lean | oficiální vydání `lean-4.35.0-linux.tar.zst`, SHA-256 `7289597a44543246c9227b8cae501767e095ce17f6d448b95fc4a8dc97268f6d`, `lean --version` s commitem `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` |
| Nástroje z `bin/` téže distribuce | `lean`, `lake`, `leanchecker`, `leanexport` (lean4export 3.1.0), `nanoda_bin` 0.4.19, `con-leche`, `con-ron`. Jejich SHA-256 vypisuje krok 0 skriptu |
| Ostatní | Bash, git, Python ≥ 3.10 (použit 3.13.18), GNU coreutils, `zstd` k rozbalení tarballu |
| Auditovaný kód | commit `3d8bf168b33fd57cdf6f79aa94b84076b9866d49` (PR #29), strom `e12120a409546b2a75ac19bb1dc109b144244c6f` |
| Stroj | 4 vCPU Intel Xeon 2,1 GHz, 15 GB RAM, Linux 6.18 (kontejner) |

Spotřeba: pracovní adresář ~200 MB, čas pod 10 min. Naměřená špičková paměť (maxrss): `leanchecker --fresh` 512 MB, con-ron 185 MB, con-leche 138 MB, `leanchecker --from-export` 137 MB, nanoda 44 MB. Paměť sestavení nebyla měřena. Spadá tedy pod práh CLAUDE.md §3.11.

## Příkazy

```bash
# 1. Lean 4.35.0 (jednou); bin/ musí být na PATH
tar --zstd -xf lean-4.35.0-linux.tar.zst
export PATH="$PWD/lean-4.35.0-linux/bin:$PATH"

# 2. auditovaný commit musí být v lokálním klonu
git fetch origin pull/29/head

# 3. celý audit (WORKDIR volitelný, jinak mktemp)
bash research/structure-atlas/F5-lean-audit/scripts/run-f5.sh /tmp/f5work
# volitelně navíc skript autorů na rozbalené kopii:
F3PROTOCOL=1 bash research/structure-atlas/F5-lean-audit/scripts/run-f5.sh /tmp/f5work

# 4. jednotkové testy nástrojů (bez Leanu)
python3 -m pytest -q tests/test_f5_audit_tools.py
```

Skript nic nemění v repozitáři. Auditovaný strom rozbalí přes `git archive` a audit zkopíruje do pracovního adresáře. Končí `F5 checks passed.` a kódem 0, jinak `F5 FAIL: …`.

## Kroky skriptu a očekávané výstupy

| Krok | Obsah | Očekávaný výsledek (běh z 21. 12. 2026, audit `8cb0a6f`) |
|---|---|---|
| 0 | verze a hashe nástrojů, kontrola commitu a stromu | `commit eb6cafb7…`, strom `e12120a4…` |
| 1 | `git archive 3d8bf16`, kopie `audit/` | — |
| 2 | `lean_tokens.py` na 17 souborech uzávěru a na 5 souborech auditu | přesně jeden nález `Basic.lean:22: deriving`, audit čistý, `Target.lean` bez importů |
| 3 | `lake build` (F3 knihovna + audit) | `Build completed successfully (25 jobs).`, žádné varování |
| 4 | `#print axioms` pro 11 vět | 11× `[propext, Classical.choice, Quot.sound]` |
| 5 | `leanchecker -v F5Audit`, `leanchecker --fresh -v F5Audit` | obojí bez chyby, `--fresh` 80–84 s |
| 6 | `leanexport` → `f5_scan.py` | 450 705 řádků, SHA-256 `9ec24585585072bb764bb18a1c3939cbb1a3eb92e3eeb5b8bcd2bf8ffae55c60`. Uzávěr 3 547, axiomy 3, typ `audit_E` = `TargetE`, otisk `TargetE` = `992599118424ec853707edb684f39230eae0956267899bee332d1b6b7da6c70a` |
| 7 | nanoda (allow / deny / tisk), con-leche, con-ron, `leanchecker --from-export` | `Checked 3637 declarations with no errors`, deny: `unpermitted axiom "Classical.choice"`, `accepted 3337 declarations (--verified)` ×2, `Lean default kernel accepts the solution` |
| 8 | `check_mutants.sh`: 7 kopií exportu × 5 kontrol | všech 7 řádků `expected` (tabulka v [TRUST §4](TRUST.md)) |
| 9 | 4 negativní zdroje + 5 kopií `Target.lean` | `SorryProof`, `AxiomCheat`, `NativeDecide`, `Vacuous` odmítnuty `f5_scan`. Variantní cíle odmítnuty otiskem, `TargetCopy` přijat. Matice kontrolorů podle očekávání |
| 10 | (volitelně) `FRESH=1 check-atlas.sh` autorů | `axiom check: 42/42 OK`, export `8750cbb83577e33f965bdaba2cccdc03254f2b4e6051f9dd777fc537ecf59810` (516 090 řádků), nanoda 3 918, con-leche 3 606, `Atlas checks passed.` |

Celý běh s krokem 10: 439 s a 472 s ve dvou bězích (poslední log: 472 s, 7 min 52 s skutečného času). Bez kroku 10: 314 s. Upravený log (pracovní cesty nahrazeny `$WORK`, `$TMP`, `$LEAN`): [`logs/run-f5.log`](logs/run-f5.log).

## Determinismus

- Export F5 měl ve třech nezávislých bězích z čistých adresářů (pracovní stav před prvním commitem, `d66c9c1` a `8cb0a6f`) tentýž SHA-256 (`9ec24585…5c60`). Změna komentáře v `Meaning.lean` mezi nimi export nezměnila.
- Export autorů reprodukoval přesně hash uvedený v F3 `AXIOMS.md`/`REPRODUCE.md`.
- Otisk výroku `TargetE` nezávisí na jménu modulu ani na jménech vázaných proměnných (test `TargetCopy`, unit test alfa-invariance).

Hash exportu se změní s každou změnou kterékoli auditní věty, otisk `TargetE` jen se změnou výroku. Pokud se `Target.lean` záměrně změní, je nutné po novém přečtení výroku aktualizovat `TARGET_PIN` ve skriptu.

## Co protokol nedělá

- Nespouští lean4lean (v této distribuci nepoužitelný, viz [TRUST §3](TRUST.md)).
- Nekontroluje meta-věty con-leche/con-ron ani zdrojové kódy kontrolorů (nejsou v distribuci).
- Nepoužívá jinou distribuci ani jiný stroj. Kontrola dodavatelského řetězce se omezuje na hashe binárek.
