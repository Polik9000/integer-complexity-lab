# Reprodukce Atlasu F3

Z kořene repozitáře ve větvi `research/structure-atlas-f3-lean`. Vlastní matematika je kompletní od revize [3c4ef62](https://github.com/Polik9000/integer-complexity-lab/commit/3c4ef62dd4c040d1f2c6d552a2ac5c00b8cfe092), reprodukční skripty od [824d59a](https://github.com/Polik9000/integer-complexity-lab/commit/824d59ad51ae108f42365a4e72baf1c655656555). Pro kontrolu celé dodávky použij hlavu PR. Čtení výchozího rukopisu nepatří do sestavení.

## Prostředí

- Lean 4.35.0 pro Linux x86_64, revize `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`, režim Release. Výběr verze je v [lean-toolchain](../../../lean/lean-toolchain).
- Lake, bez Mathlibu, seznam dalších balíčků v [lake-manifest.json](../../../lean/lake-manifest.json) je prázdný.
- Pro rozšířenou kontrolu je potřeba plná distribuce včetně `leanchecker`, `leanexport`, `nanoda_bin` a `con-leche`, dále Bash s `mapfile`, Python 3, GNU grep, awk a GNU coreutils. Pro samotný důkaz stačí Lean a Lake.

S nainstalovaným Elanem vybere verzi soubor v `lean/`. Lze také přidat do PATH adresář `bin` rozbalené [oficiální distribuce](https://releases.lean-lang.org/lean4/v4.35.0/lean-4.35.0-linux.tar.zst).

## Čisté sestavení a čtení výroku

```bash
cd lean
lean --version
lake clean
lake build
lake env lean scripts/CheckAtlas.lean
lake env lean scripts/CheckAxioms.lean
```

`lake clean` maže místní produkty překladu tohoto projektu. Pro rychlou opakovanou kontrolu ho lze vynechat. V protokolu zkontroluj typy `fixed_family` a `tree_family`. V posledním typu jsou přímo uvedeny výrazy a univerzální nerovnosti proti všem jejich konkurentům.

## Úplná kontrola jedním během

V adresáři `lean/` lze místo předchozího bloku spustit následující příkazy.

```bash
lake clean
FRESH=1 bash scripts/check-atlas.sh
```

[Skript](../../../lean/scripts/check-atlas.sh) ověřuje návratové kódy, zastaví se při chybě a nakonec vypíše `Atlas checks passed.` Vynechání `FRESH=1` vypíná pouze poslední, nejdelší opakování kontroly všech importů včetně knihoven Leanu v prázdném prostředí. Standardní opakovaná kontrola modulů projektu se provede vždy.

Skript čte tři původní nástroje v `lean-cert/scripts/` přímo ze stejné revize repozitáře. Nemění ani nesestavuje balíček `lean-cert`. Dočasný export a konfigurace po doběhnutí odstraní. V negativní kontrole je očekávaným výsledkem výslovné odmítnutí `Classical.choice`. Chybový text v tomto jediném kroku je žádoucí. Význam hlášení tiskárny Nanody vysvětluje [AXIOMS.md](AXIOMS.md).

## Samostatná kontrola exportu

Pro uchování exportu lze v `lean/` po sestavení spustit následující příkazy v Bashi.

```bash
mapfile -t names < <(awk '$1 == "#print" && $2 == "axioms" {print $3}' scripts/CheckAtlas.lean)
lake env leanexport IntegerComplexity.Atlas.Results -- "${names[@]}" > /tmp/atlas-f3.ndjson
python3 -I ../lean-cert/scripts/scan_export.py /tmp/atlas-f3.ndjson \
  --expect-axioms propext,Classical.choice,Quot.sound
lake env con-leche --jobs=2 /tmp/atlas-f3.ndjson
```

Samostatné příkazy pro ověření povolených axiomů Nanodou jsou ve skriptu. Referenční export obsahoval 516 090 řádků a 25 887 519 bajtů. Jeho SHA-256 byl `8750cbb83577e33f965bdaba2cccdc03254f2b4e6051f9dd777fc537ecf59810`. Otisk identifikuje konkrétní běh. Úspěch kontroly důkazů se posuzuje podle ověřovačů, pořadí serializace se může v jiném prostředí lišit.

## Jak odhalit změnu zadání

1. Porovnej [Basic.lean](../../../lean/IntegerComplexity/Basic.lean) se základem `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. List má cenu 1, oba druhy uzlů sčítají náklady.
2. V [CheckAtlas.lean](../../../lean/scripts/CheckAtlas.lean) zkontroluj také nezávislé typové přiřazení přes `HasComplexity`. Testy zahrnují hodnotu 1, nereprezentovatelnost nuly, prázdný nosič, sousední poklesy, čekání 2 a 3 i nekonečný nepřípustný vzor.
3. Při změně otisků neaktualizuj očekávané hodnoty bez revize zápisu příslušných definic a vět. Otisky typu i těla se mohou změnit také po legitimní úpravě důkazu.
