# Formální kontrola a přesný význam tvrzení

## Co říká Lean

[ExponentialBase.lean](../../lean/IntegerComplexity/Atlas3/ExponentialBase.lean)
je běžnou součástí `lake build` v `lean/` (Lean 4.35.0, bez Mathlibu).
Prostor jmen je `IntegerComplexity.Atlas.BaseTwo`. Používají se původní
definice `C`, `star` a `K`. Výrok `dyadic_lower` je

$$
\forall r,X\in\mathbb N,\quad 2\le r\ \Longrightarrow\
\exists N\ge X,\quad N>1,\quad 2^r\le K(N),\quad
3^{C_*(N)}<3^{r+4}N^3 .
$$

Jde o celý nový dolní odhad v celočíselném zápisu (`FORMALLY VERIFIED`).
Při $N>0$ je poslední nerovnost ekvivalentní
$\delta_{\rm st}(N)<r+4$ po aplikaci rostoucího $\log_3$.
V `from_block` lze nahradit cenu bloku jiným horním odhadem.
V hlavní větě už žádná premisa o cenách nezbývá.

[Rate.lean](Rate.lean) propojuje tuto větu s `upper_integer` z PR #34.
Věta `rate` dává explicitní modul konvergence pro celé jednotkové intervaly.
Pro **každá** přirozená $p\ge1$ a $d\ge(8p+8)4p$ dokazuje současně

$$
\begin{aligned}
 &\exists n>1:\quad 3^{C_*(n)}<3^d n^3,\quad
 2^{(d+1)(p-1)}\le K(n)^p,\\
 &\forall n>0:\quad 3^{C_*(n)}\le3^{d+1} n^3
 \ \Longrightarrow\ K(n)^p\le 2^{d(p+1)} .
\end{aligned}
$$

Pro kontrolu velikostí v druhé části zvolíme $m=\lfloor d/(4p)\rfloor$.
Pak $d+3\le m^2\le2^m$ a $(13+2m)p\le d$. Funkce `envelope` z #34
v bodě $d+1$ je nejvýše $2^{d+13+2m}$. Pro první část stačí
$(d-4)p\ge(d+1)(p-1)$. Všechny tyto nerovnosti ověřuje kód.

**Ruční přechod k reálné limitě** (`PROVEN`). Pro $d\le D\le d+1$ je
svědek z prvního řádku přípustný a druhý řádek platí pro celou množinu
v supremu. Tedy po odmocnění

$$
2^{1-1/p}\le K_{\max}(D)^{1/D}\le2^{1+1/p}.
$$

Zde se použije $(d+1)/D\ge1$ vlevo a $d/D\le1$ vpravo. Necháme
$p$ růst. V Leanu je dokázána dvojice kvantifikovaných celočíselných
nerovností. Zápis pomocí `Real.rpow`, `sSup` a `Filter.Tendsto`
není součástí tohoto modulu. Ani ruční doplňky o přesném profilu
nejsou předpoklady formálního důkazu.

## Reprodukce

Z kořene repozitáře s plnou historií (při mělké kopii nejprve zpřístupnit
commit #34, viz příkaz ve skriptu) spustíme

```bash
bash research/atlas3-exponential-base/check-rate.sh --export
```

Skript použije v dočasném adresáři výhradně `Accounting.lean` a
`Packing.lean` z `afaa260b3f3eb2186c1112396678a887c81560f2`.
Nezasahuje do větví. Běžné CI nad #32 samo o sobě sestavuje nový dolní
odhad, společný důkaz `rate` se kontroluje tímto skriptem zvlášť.
Bez `--export` končí po přehrání `leanchecker -v --fresh Rate`.

- `lake build` prošlo. Dvě upozornění v původních souborech `SuperCount`
  a `Bridge` jsem ponechal. [Výpis axiomů](axioms.txt) pro dolní odhad
  a kontrola `rate` obsahují přesně `propext`, `Classical.choice`, `Quot.sound`.
- `leanchecker -v --fresh Rate` prošel včetně importů.
  V kontrole exportu se vyžadují jména všech tří cílů, přesná množina
  axiomů a jediná změna důkazu při záporné kontrole. Samotné nulové
  návratové číslo kontroloru nestačí, prázdný export by byl bezcenný.
- Při prvním souběhu s přehráváním byl export ukončen pro nedostatek
  paměti. Nulový soubor je vyřazen. Úspěšný export má 279 180 řádků
  a 13 875 314 bajtů, SHA-256
  `cc866fd50621d403f9995d3a27edd6119f4fa71203cf76b04be6ae3d7d5869e6`.
  Při změně pořadí deklarací se může otisk změnit.
- Výstup `leanchecker --from-export` potvrdil přijetí. `lean4lean --import`
  hlásí 2 401 kontrolovaných deklarací, `con-ron` a `con-leche` po 2 404
  přijatých deklaracích. Uvádím počty podle jednotlivých nástrojů.
- [Záporná kontrola](check_export.py) zachová typ `rate` a nahradí tělo
  důkazu samotným typem. `leanchecker`, `con-ron` a `con-leche` odmítly
  upravený export s chybou typu přímo u `rate`. Dodatečný běh
  `lean4lean --import changed.ndjson` skončil též kódem 1 a oznámil
  neshodu typu u `rate`, ale současně chybu diagnostického výpisu
  (`PANIC` při formátování). V reprodukčním skriptu proto u tohoto
  čtvrtého nástroje vyžaduji jen přijetí původního exportu.

Přezkoušení realizují programy dodané v linuxové distribuci Lean 4.35.0
(`eb6cafb7290e8bd5f2937522d8d804f58f02bafc`). Kontrola důkazových termů
nemůže sama ověřit, že jsme zvolili zamýšlenou specifikaci. Tu je třeba
porovnat s definicemi v [PROOF.md](PROOF.md) a při nezávislé oponentuře.
