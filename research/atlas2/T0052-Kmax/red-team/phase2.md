# T0052 · oponentura, fáze 2 (po přečtení README, PREREG, skriptů a výstupů)

Oponent: nezávislý kontext (AI, týž model). Recenzovaný stav: commit 67b7001 (README v1), PREREG 97ffc2b + dodatek 1218020.
Fáze 1 (`phase1.md`) byla psaná před čtením README. Tabulka EXP-0011 se níže značí `<cost.bin>`.

**Verdikt: správně s opravami (correct with fixes).** Tvrzení 1 a Důsledky (a), (b) jsou matematicky správné. Všechny výstupy
se reprodukují bajtově. Nezávislá reimplementace skenu dává totožnou množinu kandidátů a heuristické konstanty sedí. Opravit je
třeba: (i) heuristický dosah bariéry je v README popsán chybně (správně je to báze $2^{2/3}$, ne $\sqrt2$), (ii) tvrzení o novosti
vůči R-0366 a T0048 je nadsazené, (iii) věta, že v okně „platí (Q⁻) z T0047“, tvrdí víc, než test ukazuje. BLOCKER není.

## Co jsem ověřil (shrnutí)

- **Tvrzení 1, Důsledky (a), (b):** souhlasí s mým odvozením (S1)–(S3) ve fázi 1. Monotonie $W_{\mathrm{neg}}$, $F$ a $K_{\max}$,
  hypotézy ($m\ge5$, $d\ge e$, $n\ne1$) i konstanty ($\delta(a_m)<3{,}142+E(m-1)$, $D_m=5{,}142+E(m-1)$, $E(n)\le2\log_2n$) sedí.
  Kruh v tom není.
- **Reprodukce:** `negshare.py` (2–729 i 729–6561), `gaps.py`, `un.py`, `heur.py 1000`. Výstupy jsou totožné s
  `train_negshare.txt`, `test_negshare.txt`, `gaps.txt`, `un.txt` a s první polovinou `heur.txt`. SHA-256 všech čtyř souborů
  souhlasí s README.
- **Nezávislá reimplementace** `my_negshare.py`: stdlib `mmap` místo numpy, celočíselné $\mathrm{len}_3$, vlastní pravidlo
  stability. `compare_nodes.py` porovnává celé množiny uzlů; originál se spouští beze změny na disku, seznam se zachytí patchem
  jednoho řádku v paměti. Výsledek: **totožné** pro hlavy 729..1499 (726 uzlů, `compare_729_1500.txt`) i pro celé testovací okno
  729..6560 (6 688 uzlů, `compare_729_6561.txt`). Také počty bodů ze síly předregistrace sedí: 5 553 684, ve vedlejším režimu
  16 412, s $W\ge6$ 1 774 548. Nejmenší $|$rezerva$|$ v porovnání s prahem je $6{,}6\cdot10^{-2}$ (test) a $6{,}9\cdot10^{-3}$
  (trénink). Plovoucí čárka tedy nehraje roli.
- **Kód `negshare.py`:**
  - $\mathrm{len}_3c$ přes `floor(log(c)/log3+1e-12)+1` je pro $c\le242$, $3\nmid c$ správně. Mocninou 3 je jen $c=1$ a $c=3^k\pm1$
    nejsou blízko celých hodnot.
  - Podmínka vedlejšího režimu, pravidlo stability (`shifts-1-last_change >= 3`), definice $W=K-\mathrm{len}_3c$ a výpočet
    $\delta^{obs}_{st}$ odpovídají PREREG. Kontrola cenzury (`edge`) je rozumná.
  - Jediná nepřesnost je v docstringu ($3\mid c$), viz nález 11.
- **`heur.py`:**
  - Zbytky $m\bmod\mathrm{ord}_\ell(3)$ jsou správně: $a_m\bmod\ell$ závisí na $3^m$ a $3^{3m-1}$, obojí s periodou $\mathrm{ord}_\ell(3)$.
  - $\ell=2$: faktor 2 ($a_m$ liché). $\ell=3$: faktor 3/2 ($a_m\equiv-1$).
  - $\ln a_m$ je správně ($\ln2+m\ln3+\ln(1-2\cdot3^{-m})+(3m-1)\ln3$). Součty jsou správně.
  - `my_heur.py` počítá $a_m\bmod\ell$ z *definice* T0040 (ne z uzavřeného tvaru, jejich shodu kontroluje pro $m<40$) a dává
    $\kappa=2{,}6917$ pro $L=10^3$, totožně s `heur.txt`.
  - $f(x)=2x^4-4x^3-3$ ($a_m=f(3^m)/3$) je ireducibilní nad $\mathbb Q$: je ireducibilní mod 7.
  - Heuristika typu Bateman–Horn/Cramér s lokálními faktory je pro exponenciální posloupnost se všemi $m$ standardní (srov.
    Wagstaffovu heuristiku pro Mersennova čísla). Asymptotika $\approx(\kappa/4\ln3)\ln M=0{,}596\ln M$ sedí.
- **`un.txt`:** `my_un.py` nezávisle na `<cost.bin>` spočetl přesné $C(u_n)$, $2\le n\le20$, metodou větví a mezí z repozitáře
  (`algorithms/exact_single.py` nad tabulkou spočtenou od nuly do $10^5$). Všech 19 hodnot souhlasí s `un.txt`, včetně $C(u_{15})=47<48$.
  Identita $u_{15}=u_5(3^{10}+3^5+1)$ platí. Výraz $u_5\cdot(3^5(3^5+1)+1)$ má 47 jedniček a striktní parser ho přijal.
  Výraz binární metody má přesně $3(n-1)+E(n)$ jedniček pro $2\le n\le40$.
- **Předregistrace:**
  - 97ffc2b (03:02:12) → 1218020 (03:02:58) → 67b7001 (03:14:09, výsledky testu + README).
  - Dodatek změnil v `negshare.py` jen přidaný příznak stability a výpis předpovědí, výběr kandidátů ne (zkontrolováno `git show`).
  - Výsledky jsou hlášeny správně: P1 platí (0 kandidátů), P2 neplatí (8 stabilních kandidátů s $W\ge6$), P3′ platí (0 porušení).

## Nálezy

1. **MAJOR — heuristický dosah bariéry je popsán chybně (báze $2^{2/3}$, ne $\sqrt2$).**
   *Kde:* „Kvalitativně nové proti R-0366 a T0048“, 3. odrážka („mezi $\sqrt2$ a 2 bariéra z $a_m$ heuristicky nepůsobí“), a
   „Rozbor“, 1. odrážka („Mez s bází mezi $\sqrt2$ a 2 bariéra (a) nevylučuje, a (b) jen heuristicky prázdnou podposloupností“).

   *Problém:* Důsledek (a) zahazuje informaci, protože používá hrubý odhad $E(m-1)\le2\log_2(m-1)$. Stejný výpočet bez něj dává
   přesnější rigorózní důsledek:

   > **(a′)** Je-li $W_{\mathrm{neg}}(d)\le A2^{\beta d}d^k$ (nebo totéž pro $K_{\max}$) pro velká $d$, $0\le\beta<1$, pak každé
   > prvočíslo $a_m$ s dost velkým $m$ splňuje $\mathrm{popcount}(m-1)\ge(1/\beta-1)\log_2m-\tfrac{k+1}\beta\log_2\log m-O(1)$.

   *Důkaz:* $3m-1\le F(D_m)\le C\,2^{\beta(\log_2m+p)}(\log m)^{k+1}+O(\log^2m)$ s $p=\mathrm{popcount}(m-1)$, protože
   $E(m-1)\le\log_2m+p-1$. Odtud $m^{1-\beta}\lesssim2^{\beta p}(\log m)^{k+1}$.
   - Pro $\beta<1/2$ je pravá strana nesplnitelná ($p\le\log_2m+1$). To je (a).
   - Pro $\beta<2/3$ je $\alpha=1/\beta-1>1/2$. Množina $\{m:\mathrm{popcount}(m-1)\ge\alpha\log_2m\}$ má v $[2^t,2^{t+1})$ asi
     $2^{tH_2(\alpha)}$ prvků s $H_2(\alpha)<1$, takže $\sum1/m$ přes ni konverguje. Podle téže heuristiky, kterou README používá
     ($\Pr\approx\kappa/\ln a_m$, nezávisle na $\mathrm{popcount}(m-1)$), by v ní bylo jen konečně mnoho prvočísel, kdežto mimo ni
     nekonečně mnoho.
   - Mez s $\beta<2/3$ je tedy heuristicky stejně nepravdivá jako mez s $\beta<1/2$.

   To souhlasí s T0048 („Co zůstává otevřené“ 1: „stejná heuristika pro typické $m$ dává bázi $2^{2/3}$“) i s vlastním Návrhem 2
   v README (báze $2^{1/\lambda}$, $\lambda\approx1{,}5$). README si tu protiřečí.

   *Oprava:*
   - doplnit (a′);
   - rigorózně (za H-0014) je dosah $\beta<1/2$, heuristicky $\beta<2/3$; bez bariéry z $a_m$ zůstává heuristicky jen
     $[2^{2/3},2)$, resp. $\beta\in[2/3,1)$;
   - (b) je pro $\beta\in[1/2,1)$ heuristicky prázdná, to platí dál.

   *(Fáze 1 tento bod nenašla, v objekci 4 jsem uvedl jen $\beta\ge1/2$.)*

2. **MAJOR — novost vůči R-0366 a T0048 je nadsazená.**
   *Kde:* oddíl „Kvalitativně nové proti R-0366 a T0048“ a Verdikt 1 („To je obměna R-0366, rozšířená z polynomu na $2^{\beta D}$“).

   *Problém:*
   - (a) pro $W_{\mathrm{neg}}$ je přesně kontrapozice druhé odrážky T0048 Důsledku 4 („za H-0014 je
     $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$ podél posloupnosti“).
   - (a) pro $K_{\max}$ je kontrapozice kvantitativního tvaru R-0366 ($K>3\cdot2^{(\delta_{st}-5{,}15)/2}$). Ten už pokrývá všechna
     $2^{\beta D}$ s $\beta<1/2$, takže „rozšířená z polynomu“ neplatí.
   - (b) a rozbor bází jsou slovně v T0048 („Co zůstává otevřené“ 1).
   - Obecná verze pro libovolné prvočíslo je rámeček „Jak ověřit $(*)$“ u T0040 Věty 1 složený s T0048 Důsledkem 3 (b′).
   - Fáze 1 došla k témuž nezávisle: (S2) i (S3) jsou kontrapozice.

   *Oprava:* nadpis změnit na „Nové v repozitáři“. Uvést, že Tvrzení 1 je explicitní složení T0040 Věty 1 a T0048 Důsledku 3 a
   že (a), (b) jsou obměny R-0366 a T0048 Důsledku 4. Jako přínos uvést interpretaci jako bariéru, Obecný tvar, (a′) z nálezu 1,
   heuristická čísla a předregistrovaná data. „rozšířená z polynomu na $2^{\beta D}$“ smazat.

3. **MAJOR — věta „(Q⁻) z T0047 v tomto okně platí“ tvrdí víc, než test ukazuje.**
   *Kde:* oddíl Data, „Ve vedlejším režimu tedy (Q⁻) z T0047 v tomto okně platí i pro kandidátní hlavy.“

   *Problém:*
   - (Q⁻) (T0047, Věta 6′) je tvrzení o rozkladech $Z=xy$ s podmínkou na trojkově volné části a s $t=\Delta(a)+2>0$:
     $\delta(x)+\delta(y)>\delta_{st}(H)+t$.
   - Test ověřuje jen $\delta(Z)\ge\delta^{obs}_{st}(H)-0{,}93$. Přes $\delta(x)+\delta(y)\ge\delta(Z)$ to dává nanejvýš slabý tvar
     s $t=-0{,}93$ (neostře), tj. slabou (RA) z T0048 Důsledku 4. Navíc jen pro $c\le242$, $3\nmid c$.
   - Formulace „kandidátní hlavy“ je nejasná.

   *Oprava:* „Ve vedlejším režimu v okně ($729\le H<6561$, $c\le242$, $3\nmid c$) neexistuje uzel s
   $\delta(Z)<\delta_{st}(H)-0{,}93$, tj. slabý tvar (RA)/(Q⁻) s $t=-0{,}93$ tam platí.“

   *Bonus:* tato věta je rigorózní konečné tvrzení (víc než OBSERVATION). Žádný kandidát vůči $\delta^{obs}_{st}$ znamená
   žádný uzel vůči $\delta_{st}\le\delta^{obs}_{st}$. Navrhuji `COMPUTATIONALLY VERIFIED` (dvě implementace: `negshare.py` a
   `red-team/my_negshare.py`, jedna tabulka; viz nález 14). Rozšíření: ani pro $c\le728$ včetně $3\mid c$ není ve vedlejším režimu
   žádný kandidát (`variant_729_6561_c728_with3c.txt`, `variant_2_729_c728_with3c.txt`).

4. **MINOR — chybí diskuse metod, které složenost exponenciálních posloupností umějí dokázat.**
   *Kde:* Verdikt 2, „Takovou metodu pro řídké exponenciální posloupnosti neznáme (názor)“.

   *Problém:* Takové metody existují: pokrývající kongruence (Sierpińského/Rieselova čísla) a algebraické (aurifeuillovské,
   Capelliho) faktorizace na třídách zbytků. Je to hlavní způsob, jak by „bariéra“ mohla selhat, a README ho nezmiňuje.

   *Oprava:* uvést je a vysvětlit, proč tu nejspíš nefungují:
   - $f$ je ireducibilní nad $\mathbb Q$ (`my_heur.txt`);
   - $\kappa>0$, žádné $\ell$ nevyřadí všechna $m$;
   - společné síto s $\ell\le1000$ nechá asi 21,5 % exponentů $m$;
   - pokrývající množina by pro třídu $m=155$ musela obsahovat prvočíslo dělící $a_{155}$, tj. $a_{155}$ samotné, takže žádné
     pokrytí prvočísly pod $a_{155}\approx10^{296}$ neexistuje;
   - algebraické faktorizace na třídách $m\bmod q$ jsem neověřoval. Prvočísla se vyskytují v obou paritách ($m=18$ sudé, ostatní
     lichá), což je proti nim jen slabý argument.

5. **MINOR — závislosti v „Co ověřeno“ jsou nepřesné.**
   *Kde:* „Obě stojí na afinní rekurenci (Věta A, R-0308)“.

   *Problém:*
   - T0048 Důsledek 3 nestojí na Větě A, ale na AZ2012 Thm 1.6 (`LITERATURE`, přes $t\le d/e$) a na T0047 Větě 1 (papírový důkaz).
   - Verze (a), (b) pro $K_{\max}$ T0048 vůbec nepotřebují. Stojí jen na T0040 Větě 1 a Větě 3, tedy na kvalitativní afinní
     rekurenci (Lean `column`) a T0030 Lemmatu 4 (Lean `Path.gap_lower`). Jsou tedy robustnější než verze pro $W_{\mathrm{neg}}$.

   *Oprava:* rozepsat řetězec závislostí. Druhou nerovnost Tvrzení 1 označit „relativně k `LITERATURE` (AZ2012 Thm 1.6) a T0047
   Větě 1“.

6. **MINOR — špatný odkaz na ověření $(*)$ v Důsledku (a).**
   *Kde:* „podmínka $(*)$ je ověřena v T0040 Větě 3“.

   *Problém:* Věta 3 ji ověřuje jen pro $m=5,7,18,155,295$ (tabulka), obecně ji ověřuje T0040 Důsledek 4 (pro $m\ge6$).
   Potřebná podmínka $s(A_m)=2m\ge\lfloor\delta(a_m)\rfloor+3$ platí pro všechna $m\ge5$, protože
   $\lfloor\delta(a_m)\rfloor\le3+E(m-1)\le2m-3$ (fáze 1, P7).

   *Oprava:* doplnit tento řádek.

7. **MINOR — u podposloupnosti $m=2^j+1$ chybí, že $a_5$ už je prvočíslo.**
   *Kde:* Verdikt 2 a tabulka heuristiky („pro řídkou podposloupnost $m=2^j+1$ čeká celkem jen 0,26“).

   *Problém:* $m=5=2^2+1$ a $a_5$ je prvočíslo. Pozorováno je tedy 1 při očekávání 0,26 celkem. S heuristikou to slučitelné je,
   jen to chybí. Váhy podle konkrétního $m$ (`my_heur.txt`): pro $j=3..12$ má každé $a_{2^j+1}$ prvočinitel $\le1000$ a další
   prvočísla v podposloupnosti se čekají jen v počtu asi 0,003 (shora 0,0027 pro $j\ge11$).

   *Oprava:* doplnit.

8. **MINOR — strukturní věta o kandidátech není přesná.**
   *Kde:* Verdikt 4, „záporné sdílení v tabulce je vždy jen o jednu až dvě jedničky“.

   *Problém:*
   - Odporuje to případu $g=-3$, který je hned nad tím.
   - $g\le-1$ plyne automaticky z definice kandidáta: $C(Z)<C^{obs}_*(H)+3K-0{,}93+3\log_3(Z/H3^K)$ a celočíselnost. Pozorováním je
     jen dolní konec $g\ge-3$.
   - Mez $g\ge-C(c)$ z T0050 Lemmatu 3 je triviální subaditivita a platí pro $C_*$, ne pro $C^{obs}_*$ ($g_{obs}\le g_{true}$).

   *Oprava:* „o jednu až tři jedničky ($-3$ jen jednou); $g\le-1$ je z definice“.

9. **MINOR — „Délky bloků tedy v datech rostou s hlavou“.**
   *Kde:* Verdikt 3.

   *Problém:* Při pevném $d$ je test do $d\le4$ pod tréninkem ($d=3$: 4 vs. 2; $d=3{,}5$: 4 vs. 3). Roste to s $d$, protože hlavy
   v testu mají větší $\delta^{obs}_{st}$.

   *Oprava:* „$W^{obs}_{\mathrm{neg}}(d)$ (trénink ∪ test) je 4 pro $d\le4$, 6 pro $d=4{,}5$ a 7 pro $d=6$; nové délky se objevují
   až s větším $d$.“

10. **MINOR — P3 → P3′: chybí, že původní P3 v testu také platí.**
    *Kde:* Verdikt 3, „Původní P3 už porušoval trénink; opraveno dodatkem před testem.“

    *Hodnocení:* Dodatek je poctivý a ve správném pořadí.
    - Commit 1218020 vznikl 46 s po 97ffc2b a před 67b7001.
    - Původní znění zůstalo zachováno.
    - Důvod (H=59) je uveden a je pravdivý.

    *Problém:* README nezmiňuje, že **původní P3 v testu také platí**: 0 porušení, maximum $W-3(\delta(Z)+0{,}93)$ v testu je
    $-6{,}17<-5$ (`my_negshare_729_6561.txt`). Úprava tedy výsledek neovlivnila. Patří sem i dvě poznámky:
    - P3′ je nastavená přesně na tréninkové maximum ($-4{,}39$), je to tedy slabá předpověď;
    - pořadí commitů dokazuje, kdy byly výsledky zapsány, ne kdy byl test spuštěn (běžný standard).

    *Oprava:* doplnit jednu větu.

11. **MINOR — omezení $3\nmid c$ není bez újmy na obecnosti.**
    *Kde:* docstring `negshare.py` („3 | c is a shifted copy“) a všude, kde se hlásí $W^{obs}_{\mathrm{neg}}$.

    *Problém:* Pro $c=3^vc_0$ je $W$ stejné, ale $\delta(Z)\le\delta(Z/3^v)$, protože $C(3x)\le C(x)+3$. Kandidát s $3\mid c$ tedy
    nemusí být kopií. `check3c.txt`: pro hlavy $2\le H<6561$ a $c\le728$ je 514 kandidátů s $3\mid c$, kteří nejsou posunutou kopií
    kandidáta s $3\nmid c$. Největší $W$ mezi nimi je 5. Na P1, P2, P3′, na tabulku $W^{obs}_{\mathrm{neg}}(d)$ ani na maximum $W$
    nemají vliv. Rozšíření na $c\le728$ nepřidá žádného kandidáta s $W\ge6$ ani ve vedlejším režimu.

    *Oprava:* opravit docstring. V README u $W^{obs}_{\mathrm{neg}}$ uvést omezení ($c\le242$, $3\nmid c$) a tuto kontrolu.

12. **MINOR — názor podaný jako fakt (formulace bariéry).**
    *Kde:*
    - Verdikt („Ukazujeme, proč bod 1 bez teorie čísel nepůjde“);
    - „Proč nové“ („polynomiální horní mez nejde dokázat bez věty o prvočíslech … a to podle běžné heuristiky neplatí“, navíc
      dvojznačné);
    - Rozbor („vyžaduje větu o prvočíslech“; „bez teorie čísel může rozhodnout jen dolní strana“).

    *Problém:* Tvrzení 1 ukazuje implikaci: polynomiální mez ⇒ všechna velká $a_m$ složená. Neukazuje, že důkaz musí vést přes teorii
    čísel, ani že rozhodnout může jen dolní strana. Heuristicky z něj spíš plyne, že bod 1 **neplatí**, ne že je nedokazatelný.

    *Oprava:*
    - „implikuje“ místo „vyžaduje“;
    - „polynomiální mez by implikovala konečnost prvočísel v $a_m$, což standardní heuristika považuje za nepravdivé; nejspíš tedy
      neplatí“;
    - poslední odrážku Rozboru označit jako názor.

13. **MINOR — reprodukce `heur.txt`.**
    *Kde:* „Jak reprodukovat“.

    *Problém:* `heur.txt` obsahuje běh pro $L=10^3$ i $10^4$ a výpis `time`. Příkaz `python3 heur.py 1000; python3 heur.py 10000 > heur.txt`
    ale zapíše jen druhý běh, takže SHA-256 nevyjde.

    *Oprava:* napsat `(time (python3 heur.py 1000; python3 heur.py 10000)) > heur.txt 2>&1`, nebo soubor přegenerovat podle
    uvedeného příkazu.

14. **MINOR — štítky dat.**
    *Kde:* Verdikt 3 (celý test `OBSERVATION`).

    *Problém:* P1 nezávisí na $\delta^{obs}_{st}\ge\delta_{st}$ (nález 3) a je to konečné tvrzení ověřené dvěma implementacemi nad
    jednou tabulkou, tedy `COMPUTATIONALLY VERIFIED`. P2, P3′ a $W^{obs}_{\mathrm{neg}}$ jsou o kandidátech, ty `OBSERVATION` zůstávají.

    *Oprava:* rozlišit.

15. **NIT — „u hrany tabulky (c=1)“** (oddíl Data, „žádný u hrany tabulky ($c=1$)“). Kandidáti s $c=1$ existují ($(3023,7,1)$,
    $(5939,7,1)$). Kontrola ve skriptu znamená „žádná hlava nemá kandidáta s $W\ge W_{\mathrm{edge}}-1$, kde
    $W_{\mathrm{edge}}=K_{\mathrm{last}}-1$“. Přeformulovat.

16. **NIT — Obecný tvar a „bod 1“.**
    - „skoro vždy složená“ → „vždy složená“: tvrzení se týká *všech* prvočísel s $h>Q(\delta(a))$.
    - „Bod 1“ je v zadání implikace, která platí (README to samo říká v „Oprava zadání“). Otevřené je *dokázat*
      $W_{\mathrm{neg}}\le\mathrm{poly}$. Doporučuji to jednou explicitně zavést.

17. **NIT — Důsledek (a), technické detaily.**
    - $F(D_m)=O(m^{2\beta}(\log m)^{k+1})$ chybí člen $+O(\log^2m)$ z druhé větve maxima (na $o(m)$ to nemá vliv).
    - Bez újmy na obecnosti lze předpokládat $\beta,k\ge0$.
    - Mez „pro velká $d$“ je použitelná proto, že $D_m\to\infty$. Stojí za to to zmínit.

18. **NIT — drobnosti.**
    - `<cost.bin>` má 4 000 000 001 bajtů (indexy $0..4\cdot10^9$), README uvádí $4\cdot10^9$.
    - V Tvrzení 1 je fakticky $a\ge5$.
    - „Bateman–Hornův odhad“: B–H je pro polynomy, u exponenciální posloupnosti jde o heuristiku cramérovského typu s lokálními
      faktory. Stačí poznámka.
    - Výpočet $\kappa$ označený `OBSERVATION` by byl lépe popsán jako „výpočet, dvě implementace (`heur.py`, `red-team/my_heur.py`)“.

19. **NIT — korelace v $\kappa$.**
    - Součin marginálních hustot ignoruje korelace mezi prvočísly se soudělnými řády $\mathrm{ord}_\ell(3)$.
    - Společné síto ($\ell\le1000$, $5\le m\le2\cdot10^5$) dává $\kappa_{emp}=2{,}652$ místo $2{,}692$ ($-1{,}5$ %).
    - Váhy podle konkrétního $m$ dávají pro $m\le1400$ očekávání 4,01 místo 3,53 (`my_heur.txt`).

    Závěry se nemění, ale do „heuristika předpokládá nezávislost“ by se to hodilo jako číslo.

## Proč by bariéra mohla selhat (shrnutí pro README)

1. Všechna velká $a_m$ mohou být složená. Heuristika čeká v $[1400,10^6]$ asi 3,9 prvočísla, takže prázdný konečný úsek je
   možný ($P\approx0{,}02$). Bariéra pak pro tuto rodinu mizí, Obecný tvar ale zůstává.
2. Složenost všech velkých $a_m$ by mohla jít dokázat pokrytím nebo algebraickou faktorizací (nález 4). Proti tomu svědčí
   dostupná evidence, vyloučeno to ale není.
3. Závislosti:
   - verze pro $K_{\max}$ stojí jen na T0040 (Věta A kvalitativně a Lemma 4, obojí s protějškem v Leanu);
   - verze pro $W_{\mathrm{neg}}$ navíc na T0048 Důsledku 3, tedy na T0047 Větě 1 (papír) a AZ2012 Thm 1.6.
4. Bariéra je postavená na jediné rodině. Obecný tvar ukazuje, že by šla posílit heuristikou přes všechna levná čísla
   $a\equiv-1\pmod{3^h}$ s velkým $s(A)$. Tím by byla méně citlivá na nečekanou obstrukci právě u $a_m$. Navrhuji to jako další krok.

## Soubory oponenta

- `phase1.md`: odvození (S1)–(S3) před čtením README.
- `my_negshare.py` → `my_negshare_729_1500.txt`, `my_negshare_729_6561.txt` (nezávislý sken).
- `compare_nodes.py` → `compare_729_1500.txt`, `compare_729_6561.txt` (totožné množiny uzlů).
- `my_negshare.py … 728 --with3c` → `variant_729_6561_c728_with3c.txt`, `variant_2_729_c728_with3c.txt`.
- `check3c.py` → `check3c.txt` (514 kandidátů s $3\mid c$, kteří nejsou kopiemi; max $W=5$).
- `my_heur.py` → `my_heur.txt` ($\kappa$ z definice, společné síto, podposloupnost $2^j+1$, ireducibilita $f$).
- `my_un.py` → `my_un.txt` (přesné $C(u_n)$ nezávisle na tabulce, identita $u_{15}$, výraz se 47 jedničkami).

Příkazy (z adresáře `red-team/`, `<cost.bin>` = tabulka EXP-0011):
```
python3 my_negshare.py <cost.bin> 729 1500 --dump D1; python3 compare_nodes.py <cost.bin> 729 1500 D1
python3 my_negshare.py <cost.bin> 729 6561 --dump D2; python3 compare_nodes.py <cost.bin> 729 6561 D2
python3 my_negshare.py <cost.bin> 729 6561 728 --with3c; python3 my_negshare.py <cost.bin> 2 729 728 --with3c
python3 check3c.py <cost.bin> 2 6561 728
python3 my_heur.py 1000 200000
(cd ../../../.. && python3 research/atlas2/T0052-Kmax/red-team/my_un.py)
```
CPU celkem pod 1 min (nejdelší běh 11 s).
