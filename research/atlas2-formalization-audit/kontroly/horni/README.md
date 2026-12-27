# Kontroly horní meze $K_{\max}(D)\le4096(D+2)^2\,2^D$

Kontrolní kód k posudku [`../../posudky/horni-mez.md`](../../posudky/horni-mez.md). Všechny skripty jen čtou.
Nic v PR #34 nemění.

## Spuštění

```bash
bash research/atlas2-formalization-audit/kontroly/horni/spust.sh <PRACOVNI_ADRESAR> <SESTAVENA_KOPIE_PR34>
```

- `PRACOVNI_ADRESAR`: místo pro tabulku $C(n)$ do $3^{18}$ (387 MB, do repozitáře se nedává) a pro přeložené programy.
- `SESTAVENA_KOPIE_PR34`: adresář s `lean/` a `lean-real/` z `git archive afaa260 lean lean-real lean-cert`, sestavený
  včetně Mathlib (`lake exe cache get` a `lake build` v `lean-real`).

Druhý, nezávislý běh koordinátora proběhl 2026-12-27 v nedotčené kopii PR #34. Výsledek: `exit=0`, 93 s. Všechny
neprázdné řádky souborů ve `vystupy/` se po odstranění časových údajů znovu objevily ve výstupu běhu
(4/4 soubory, 0 chybějících řádků).

Prostředí: 4 jádra Intel Xeon @ 2,30 GHz, Linux 6.18.44, gcc 13.3.0, Python 3.13.18, NumPy 2.5.3, Lean 4.35.0.
Velikost tabulky zůstává pod 0,5 GB RAM a CPU pod 3 min, takže to nepotřebuje plán podle pravidla 11 v CLAUDE.md.

## Co skript dělá

| Krok | Soubor | Co ověřuje | Výstup |
|---|---|---|---|
| 1 | `algorithms/c/complexity_table.c` (repozitář) | přesná tabulka $C(n)$, $n\le3^{18}$ | SHA-256 `2d196bed70e8ef1edda1357f3be95097f91bf22bbb7dd55eca824991d4450e0c` |
| 2 | `optsum.c` | všechny optimální součty $n=x+y\le3^{18}$ (160 374 965); `gains`, `DefectLe.sum`, `tight_sum_small`, `sum_bridge`, `large_addition` | `vystupy/optsum_3p18.out` |
| 3 | `analyza.py` | A: tabulka proti `algorithms.exact_table` ($n\le10^5$); B: obálka v racionálních číslech, $k\le2000$; C: přehrání indukce `estimate` pro $n\le2\cdot10^5$ dvěma politikami; D: pozorované $K$ pro $m\le3^{13}$ | `vystupy/analyza.out` |
| 4a | `UpperClosure.lean` | uzávěr konstant `upper_integer`, `upper_real`, `upper_pointwise`; negativní kontroly detektoru (`R0399`, `s_terms_bound`) | `vystupy/closure.out` |
| 4b | `UpperPointwiseDirect.lean` | bodová mez bez `indices_bounded`/`uniform_star` (`upper_pointwise_direct`, `upper_pointwise_poly`), standardní axiomy | `vystupy/pointwise_direct.out` |

## Kontrolní součty (SHA-256)

```
d1b45a7dd7dd609e9dbfbd97a615b231991ff0fd75877f92420fbbb854a86bd0  UpperClosure.lean
96a16f30a682a553cd96a7cff73c489afe26e61878c17e7135754b460ac43c82  UpperPointwiseDirect.lean
c9d869c6cd6bda21375179d1aaa395cc3e4e0d0d8c22dbc01c5b7260cd9b04ce  analyza.py
e75871e6d0f353218a935aafd29bf0b5a2aad10763b2593bd5f31a730ecf918e  optsum.c
03f0783f47093884d1bdcc2b4e4df9022684f9e6aea097badf0089ce08c93396  spust.sh
e45175168d1d0324e39d8b8f40b6de3511478dd5574555077278d61f69108525  vystupy/analyza.out
45ef46a15408ceaf3b5ea52b6dffc0f5be0c76dcef23ae80bd9ef75c822c9dd7  vystupy/closure.out
8aefc2300a30421b112f0bb0d8ce9cd93a3bffff008fd586d52c14f98ccb6b95  vystupy/optsum_3p18.out
6f3406de9be1f3ebc3aac5e591979eabc166c756fcecb5b1d30c6f252e6af839  vystupy/pointwise_direct.out
```

## Statusy

- Konečná tvrzení z kroků 2 a 3 (žádné porušení nerovností pro $n\le3^{18}$, popř. $n\le2\cdot10^5$, obálka pro
  $k\le2000$): `COMPUTATIONALLY VERIFIED` (kód v commitu `e1adcd5`, běh 2026-12-27, jedna implementace).
  Obecnou platnost dokazuje formalizace PR #34, ne tato data.
- Samotnou horní mez $K(m)\le4096(\delta_{\rm st}+2)^22^{\delta_{\rm st}}$ data neověřují a ověřit nemohou. Pro každé $m$,
  které není mocninou 3, je mez aspoň 6920, kdežto tabulka vidí jen $K_{\rm obs}\le6$.
- Krok D dává jen dolní odhady skutečných $K(m)$ (`OBSERVATION`).
