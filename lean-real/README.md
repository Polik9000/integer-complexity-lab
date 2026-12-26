# Atlas II · Reálný výrok R-0399 v Lean 4

Pro reálné $D\ge9$ dokazuje [R0399](AtlasReal/Lower.lean) v prostoru jmen `IntegerComplexity.Atlas.Exponential` odhad $K_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$. Parametr omezuje stabilní defekt. [AtlasReal.lean](AtlasReal.lean) doplňuje samostatný horní odhad $4096(D+2)^2\,2^D$ pro $D\ge0$.

Aritmetická část v [lean/IntegerComplexity/Atlas2/Exponential](../lean/IntegerComplexity/Atlas2/Exponential) je součástí výchozího projektu `lean` bez Mathlibu. Tento druhý projekt přidává `ℝ`, logaritmus, podlahu, strop a supremum. Oba používají Lean 4.35.0. Závislosti jsou připnuté v [lake-manifest.json](lake-manifest.json).

## Reprodukce

Z kořene čisté pracovní kopie se standardním nástrojem `elan`, Gitem a Bashem 4 nebo novějším lze spustit

```bash
(
  cd lean-real
  lake exe cache get Mathlib.Analysis.SpecialFunctions.Log.Base Mathlib.Algebra.Order.Archimedean.Real.Basic
)
bash lean-real/scripts/check.sh
```

První příkaz stahuje mezipaměť externích závislostí pro oba importy. Je volitelný, bez něj může sestavení trvat podstatně déle. K reprodukci není třeba měnit verze příkazem `lake update`. Cesta `../lean` v definici projektu vyžaduje zachovat strukturu repozitáře. Skript nastaví ve výchozím stavu `LEAN_NUM_THREADS=2` a skončí chybou při neúspěchu kteréhokoli kroku.

[scripts/Targets.lean](scripts/Targets.lean) kontroluje znění vět a vypisuje jejich axiomy. [scripts/Closure.lean](scripts/Closure.lean) projde závislosti a znovu je předloží prázdnému jádru. [scripts/check.sh](scripts/check.sh) navíc spustí `leanchecker` pro oba projekty i samostatnou kontrolu axiomů z `lean-cert`.

- [Shoda s rukopisem a oponenturou](../research/atlas2-exponential-lean/REPORT.md)
- [Důkaz horní meze a vztah k literatuře](../research/atlas2-exponential-lean/UPPER.md)
- [Výsledky kontrol a rozsah důvěry](../research/atlas2-exponential-lean/VERIFICATION.md)
