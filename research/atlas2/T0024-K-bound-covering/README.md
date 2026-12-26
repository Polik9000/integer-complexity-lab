# T0024 · H-0008 ($K\le2\delta_{st}-2$) pro všechna čísla se stabilním defektem pod $43\delta(2)$

Vlastní úkol `…/loop/tasks/T0024-self.md`. Hypotéza [H-0008](../../../hypotheses/H-0008-stabilization-linear-in-defect.md)
(dosud jen testovaná, R-0320, R-0321). Metoda je stejná jako v T0022 (R-0341).

## Věta

**Věta 1 (`PROVEN` za podmínky, že použité pokrytí je správné; konečný výpočetní krok `COMPUTATIONALLY VERIFIED` nad
pokrytími obou implementací).**
Pro každé nestabilní $n\ne1$ s $\delta_{st}(n)<43\delta(2)\approx4{,}61$ platí $K(n)\le2\delta_{st}(n)-2$. V tomto rozsahu je tedy
$K(n)\le7$.

*Důkaz.* Pro nestabilní $n$ je $m=3^{K(n)}n$ vůdce (první dosažení minima) a $\delta(m)=\delta_{st}(n)$. Platí $K(n)\le\nu_3(m)$.
Pokrytí $S_{43}$ reprezentuje $m$ efektivně, $m=f(3^{e})$. Prefaktor $3^i$ s $i\ge1$ v efektivní 3-reprezentaci
$m=3^if(\dots)$ u vůdce být nemůže, protože jinak by $C(m/3)\le C(m)-3$. Vůdce sám dělitelný třemi být může. Pro každou dvojici a každou oblast (velké proměnné $e_i>E$, malé pevně v $0..E$) platí
$f(3^e)=P_0+\sum_{S\ne\emptyset}3^{\sum_Se_i}P_S$ s $P_0>0$.
- Je-li $\nu:=\nu_3(P_0)\le E$, je $\nu_3(m)=\nu$ přesně. Jinak se oblast zjemní, tj. v kódu se zvětší $E$ až do 24. Nakonec
  nezůstala žádná nevyřešená oblast.
- $\delta(m)\ge\delta_{f,C}$ v rohu oblasti (monotonie, TCS 2016 Prop. 2.14).

Kontroluje se $\nu\le2\delta_{\min}-2$ všude, kde $\nu\ge1$. Body se záporným rozdílem se vyřadí jen tehdy, když doloženě
nemohou být efektivní reprezentací vůdce:
1. $m=3$ (výjimka $n=1$);
2. jediné číslo $m\le4\cdot10^9$: efektivita a vlastnost vůdce přímo z tabulky;
3. jediné číslo $m>4\cdot10^9$: levnější zápis $m$ nebo $m/3$ (tabulka po odštěpení mocniny 3, případně `ubsearch.py` z T0021);
4. jedna velká proměnná $x$: $m=3^\nu g\,(c_0/g+(P_x/g)3^{e_x-\nu})$ s $g=\gcd(c_0,P_x)$, takže
   $C(m),\,C(m/3)+3\le C(g)+C(c_0/g)+C(P_x/g)+3e_x$. Pokud je to nejvýš cena dvojice, nejde o efektivního vůdce, a to pro všechna
   $e_x$ v oblasti;
5. kořen je součin a hodnota některého činitele (se samými malými proměnnými) je dělitelná 3: pak
   $C(m/3)+3\le C'(v/3)+3+\sum_{\text{ostatní}}(\text{cena}+3\sum e)$ (s $C'(1)=0$). Pokud je to nejvýš cena dvojice, $m$ není vůdce.

Všechny použité ceny jsou horní meze doložené tabulkou nebo rozklady. ∎

| pokrytí | dvojic | porušení | nevyřešené oblasti | soubor |
|---|---:|---:|---:|---|
| $S_{34}$ (T0015) | 8 280 | 0 | 0 | `K34_t0015.txt` |
| $S_{34}$ (T0020) | 42 653 | 0 | 0 | `K34_t0020.txt` |
| $S_{43}$ (T0015) | 129 294 | 0 | 0 | `K43_t0015.txt` |
| $S_{43}$ (T0020) | 1 135 638 | 0 | 0 | `K43_t0020.txt` |

Kontrola bod po bodu (`test_K.py`): 2 340 efektivních reprezentací vůdců s $\nu_3\ge1$ do $10^7$ z $S_{34}$ splňuje nerovnost
s nejmenší rezervou 0,21.

**Jak to souvisí s daty.** $K(217697)=8$ (R-0337) při $\delta_{st}=39-3\log_3217697=5{,}44>4{,}61$, tedy mimo rozsah Věty 1.
Nejmenší $n$ s $K=k$ pro $k\le7$ (R-0332) mají $\delta_{st}$ v souladu s mezí.

**Podmínky.** Stejné jako u R-0341: věty z literatury použité pro pokrytí (jako u R-0332), TCS Prop. 2.14 (monotonie je pro
tvar $f=Ax_i+B$ s $B>0$ vidět přímo) a korektnost pravidel prořezávání ($S_{43}$ z T0015: oponentura G).

**Postup vzniku (kvůli poctivosti).** První verze kontroly hlásila stovky „porušení“. Všechna byla v bodech, které nejsou
efektivní reprezentací vůdce, např. $m=81(3^{x+1}+1)$ nebo $3^8(3^{13}+1)$. Testy 3–5 přibyly postupně, dokud nezmizela. Každý
test vyřazuje jen body s doloženě levnějším zápisem, takže horní mez $K$ pro skutečné vůdce neoslabuje. Nerovnost by bylo možné
falešně „dokázat“ jedině tím, že by se vyřadil skutečný efektivní vůdce, a to testy svou konstrukcí nedělají. Ověřuje to
oponentura.

## Reprodukce

```
export ICL_COST_BIN=/path/to/cost.bin
python3 cover_K.py ../T0015-alg8-certificate/covering_S34.txt     # < 1 s
python3 cover_K.py S43_t0015.txt                                    # 19 s (S_43: viz T0022 dump_cover.py)
python3 cover_K.py S43_t0020_alt.txt                                # 98 s (T0022 conv_t0020.py)
python3 test_K.py                                                   # kontrola bod po bodu
```

Kontrolní součty vstupů: `covering_S34.txt` (T0015, commitnutý); $S_{43}$ z T0015 `8f56247c869ac813…` (z `dump_cover.py 43`,
viz T0022); $S_{43}$ z T0020 `26e7896b…37a50`, po převodu `conv_t0020.py` `9d866d96…`; $S_{34}$ z T0020: `python3
../T0022-weight-bound/conv_t0020.py ../T0020-second-implementation/S34.txt > S34_t0020_alt.txt`. Prostředí: 4 vCPU, Python 3,
tabulka EXP-0011. Návratový kód `cover_K.py` je 1, pokud najde porušení nebo nevyřešenou oblast.

## Oponentura K (independent-context AI check, same model)

`red-team/`: všech pět vyřazovacích testů je korektních a implementace odpovídá. Oponent přepočítal všechny oblasti přesným
celočíselným testem ($3^{2C'-2-\nu}$ proti $f^6$, 0 rozdílů ve znaménku). Ověřil 34 445 vyřazených bodů do $4\cdot10^9$ proti
tabulce (žádný není efektivní vůdce) a fuzzingem asi 83 tisíc náhodných dvojic nenašel žádné neoprávněné vyřazení. Přímým
skenem tabulky ověřil, že všech 174 826 vůdců $m\le4\cdot10^9$ s $3\mid m$, $m\ne3$ a $\delta<43\delta(2)$ splňuje
$\nu_3\le2\delta-2$. Opraveno podle něj:
- formulace o prefaktoru $3^i$;
- zpevněný test vůdce a assert v testu 4;
- nenulový návratový kód při porušení;
- přísnější tokenizer v `conv_t0020.py`;
- štítek;
- kontrolní součty.

