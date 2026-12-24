# T0015 · Ověřitelné certifikáty stabilní složitosti (vlastní implementace Altmanových pokrytí a Algoritmu 7)

Zadání `…/loop/tasks/T0015.md`, plán `PLAN.md`. Kód je vlastní, psaný jen podle článků: Altman, *Integer complexity and
well-ordering*, Michigan Math. J. 64 (2015), arXiv:1310.2894 (PDF SHA-256 `fd855da5…1dfe`); Altman, TCS 652 (2016),
arXiv:1603.06122 (`70469ee6…3fea`); Altman–Zelinsky 2012, arXiv:1207.4841 (`5ee225ff…4137`); Altman, Integers 18 (2018) A45,
arXiv:1606.03635. Altmanův program `lowdefect`/`stabinfo` (bez licence) se do repozitáře nedává a sloužil jen
k porovnání výsledků.

## Co certifikát dokazuje

Pro $n$ a $v$ tvrzení **$C_*(n)\ge v$**, kde $C_*(n)=\min_j(C(3^jn)-3j)$. Spolu s tabulkou do $4\cdot10^9$, ve které je
nějaké $L_j(n)=v$, dává přesnou hodnotu $C_*(n)=v$, $K(n)$ a celý vzor poklesů.

**Princip.** Je-li $S$ pokrytí množiny vůdců $B_r$ (každý vůdce s $\delta<r$ je efektivně 3-reprezentován nějakým
low-defect párem z $S$), $C_*(n)\le v-1$ a $(v-1)-3\log_3n<r$, pak pro $K=K(n)$ má $3^Kn$ defekt $<r$. Tedy
$3^Kn=3^im$ s $m\in B_r$, $m=f(3^{n_1},\dots)$ a $C(3^Kn)=C+3\sum n_t+3i$ pro nějaké $(f,C)\in S$. Kontrapozice: když
Algoritmus 7 ukáže, že **každé** řešení $3^kn=3^if(3^{n_1},\dots)$ pro všechna $(f,C)\in S$ má $C+3\sum n_t+3i-3k\ge v$,
je $C_*(n)\ge v$.

## Komponenty

- `ldp.py`: low-defect páry jako stromy (TCS Def. 3.3), cena podle TCS Prop. 3.23, kanonický tvar a striktní parser
  Altmanova formátu bez `eval`. Parser reprodukuje všech 33 496 řádků `lowdefect 34` bajt po bajtu a 14 chybných vstupů
  odmítne (`test_parse.py`).
- `build.py`: pokrytí $S_k$ množiny $B_{k\delta(2)}$ konstruktivním důkazem Věty 4.10 z arXiv:1310.2894 (pravidla (1)–(5),
  $B_\alpha=\{3\}$, $T_\alpha=\{1,2,3\}$, solid čísla z tabulky). K tomu prořezávání, které zachovává invariant
  (INV$_k$): každé $N\in B_{k\alpha}$ je efektivně 3-reprezentováno párem z $S_k$. Důkaz Věty 4.10 používá jen
  (INV$_i$) pro $i\le k$, takže každé prořezání, které invariant zachová, je korektní. Pravidla (náčrty důkazů jsou
  v hlavičce `build.py`):
  - **R1:** existuje-li levnější výraz pro tentýž polynom, pár nic efektivně nereprezentuje (Prop. 4.5).
  - **R2:** konstanta $(c,C)$ zůstane, jen když $C=\|c\|$, $c$ je vůdce a $\delta(c)<k\alpha$.
  - **T:** truncace na $k\alpha$ (TCS Prop. 4.1, Cor. 4.7, Thm 4.8).
  - **R4:** $f=3G$ s platným $(G,C-3)$ nereprezentuje žádného vůdce.
  - **R5:** list kořene $wx+c$ s $3\mid w+c$ a levným $f|_{x=1}/3$: vůdci potřebují $n_x\ge1$, tedy $w\to3w$, $C\to C+3$.
  - **D1:** ze stejných polynomů zůstane nejlevnější.
  - **D2:** $f$ vzniklé z ponechaného $g$ dosazením mocnin 3 do listů s $C_f\ge C_g+3\sum m$ se zahodí.
  Klíčový fakt: je-li $(f,C)$ efektivní v $n$, je $\delta(N)=\delta_{f,C}(n)$, a $\delta_{f,C}$ roste v každé proměnné
  (TCS Prop. 2.14). Porovnání defektů jsou v celých číslech až na dvě (mez ceny solid čísel s rezervou $\ge0{,}0019$ pro
  $k\le199$ a mez $T_\alpha$ chráněná assertem). Kód obsahuje navíc pravidlo R3 a v R2 filtr $\delta_C<k\alpha$; R4
  kontroluje jen kořen dělitelný 3 (prořezává méně, korektně) a konstanty pravidla (5) prochází přes R2 (upřesněno po
  oponentuře G).
- `alg7.py`: Algoritmus 7 z A45 §6.1 ve dvou podobách. `solve_brute` je podle článku: mez $\nu_3(f(3^e))\le V$
  z Lemmatu 6.1, pak úplný výčet. `solve` je strukturální hledání s důkazem úplnosti v docstringu. `check_cert.py`
  vyžaduje, aby obě dala tutéž množinu řešení.
- `check_cert.py` (s `certlib.py`): (0) striktní JSON s pevným zněním tvrzení; (a) **vždy znovu sestaví $S_K$**
  (`build.py K`) a porovná SHA-256 setříděného seznamu párů, takže dodaný soubor pokrytí musí být totožný; (b) přesný
  celočíselný test $3^{v-1}2^{3K}<n^3\,3^{2K}$, tj. $(v-1)-3\log_3n<K\delta(2)$; (c) Algoritmus 7 přes všechny páry.
- `make_cert.py`, `tamper_make.py`, testy `test_ldp.py`, `test_alg7.py` (10 testů včetně porovnání s hrubou silou na
  2000 náhodných stromech) a validace `validate*.py`, `check_levels.py`, `compare.py`, `classify34.py`.

## Validace (mimo certifikáty)

- $S_{12}$ pokrývá přesně 136 vůdců $<4\cdot10^9$ se $\delta<12\delta(2)$ a mimo ně nic efektivně nereprezentuje. To je
  shodné s klasifikací AZ2012 Thm 5.1, kterou jsme četli doslovně.
- Pro každé $k\le34$ pokrývá $S_k$ všechny vůdce $<4\cdot10^9$ se $\delta<k\delta(2)$, při $k=34$ jich je 524 523. Pro
  $k=40$ jich je 3 561 584, žádný nechybí.
- Proti Altmanovu `lowdefect 34` (33 496 párů): všech 8 280 našich párů vzniká z jeho. Na vůdcích pod $4\cdot10^9$ pokrývají
  obě množiny totéž.
- End-to-end pro $n=1..6000$: minimum Algoritmu 7 nad $S_{34}$ se rovná $C_*(n)$ z tabulky ve všech 5 130 případech
  v pokrytém rozsahu.

## Certifikáty (`certs/`)

| n | v | K | verdikt | $K(n)$ | $\|n\|$ | poklesy | Altmanův `stabinfo` |
|---|---|---|---|---|---|---|---|
| 1 787 | 24 | 34 | ACCEPT | 3 | 25 | (3,1) | `(25,[(3,1)])`, shoda |
| 3 643 | 26 | 34 | ACCEPT | 5 | 27 | (5,1) | `(27,[(5,1)])`, shoda |
| 10 929 | 29 | 34 | ACCEPT | 4 | 30 | (4,1) | `(30,[(4,1)])`, shoda |
| 3 019 | 26 | 34 | ACCEPT | 2 | 27 | (2,1) | nedoběhl (EXP-0012, 2 h) |
| 14 513 | 30 | 34 | ACCEPT | 4 | 31 | (4,1) | nedoběhl (900 s) |
| 38 249 | 33 | 34 | ACCEPT | 6 | 34 | (6,1) | nedoběhl (900 s) |
| 249 779 | 39 | 40 | ACCEPT | 7 | 40 | (7,1) | nespuštěn |
| 217 697 | 38 | 34 | ACCEPT pro $v=38$ | ? | 40 | ? | $v=39$ by potřebovalo $K\ge42$ |

**Zmanipulované kopie** (`tampered/`) checker odmítne: (i) $v+1=25$ pro 1787 v kroku (c), protože minimum je 24;
(ii) pokrytí bez jediného páru, který má řešení (`(8((4)3^_+1)((6)3^_+1))3^_+1 : 18`), v kroku (a). Checker, který by
souboru věřil, by tu přijal nepravdivé $C_*(1787)\ge25$, a proto je přestavba nutná. (iii) Cena toho páru snížená o 1
v kroku (a). (iv) Pozměněné znění tvrzení v kroku (0).

## Důsledky (nová přesná minima)

Dolní meze dává tabulka: nejmenší $n$ s poklesem v kroku $h=2,6,7$ je 3 019, 38 249, 249 779 (T0009, `leastdrop`).
Žádné menší $n$ tedy nemůže mít $K=h$. Spolu s certifikáty:
- $w((0,1))=3019$ a nejmenší $n$ s $K(n)=2$ je 3 019. Uzavírá to interval $[3019,3641]$ z T0004.
- $w((0,0,0,0,0,1))=38249$ a nejmenší $n$ s $K=6$ je 38 249; $w((0,0,0,0,0,0,1))=249779$ a nejmenší $n$ s $K=7$ je
  249 779.
- Potvrzení $w((0,0,1))=1787$, $w((0,0,0,1))=10929$, $w((0,0,0,0,1))=3643$ (R-0327) druhou, nezávislou implementací.
- Nejmenší $n$ s $K(n)=k$ pro $k=1..7$: 1 (nebo 107 mezi $n\ne1$), 3 019, 1 787, 10 929, 3 643, 38 249, 249 779. Pro $k=8$
  je kandidát 217 697 nerozhodnut.

## Štítky

- Pro 1787, 3643, 10929: **`COMPUTATIONALLY VERIFIED`**. Certifikát přijal checker s pevným zněním, zmanipulované kopie
  odmítl (pravidlo B-6) a výsledek se shoduje s Altmanovým nezávislým programem.
- Pro 3019, 14513, 38249, 249779: **`COMPUTATIONALLY VERIFIED`** podle B-6 (certifikát a odmítnuté kopie), ale jen jednou
  implementací.
- Obojí je **podmíněno** (A1) větami z literatury: AZ2012 Thm 4.4, Altman 2015 Thm 4.10, TCS 2016 Thm 4.8 a Prop. 2.14,
  A45 Lemma 6.1 (`LITERATURE`, nepřepočítané), a (A2) korektností pravidel prořezávání R1–R5, D1, D2. Jejich důkazy jsou
  náčrty v `build.py`. **Oponentura G** (nový kontext, stejný model, `red-team/`) je prošla pravidlo po pravidle i proti kódu:
  všechna jsou korektní, kód je implementuje tak, jak jsou popsaná, a varianty bez D2, T a R5 pokrývají tytéž vůdce
  (do $k=16$ pod $10^8$ a pro $k=34$ v celé tabulce). Podmínka (A2) tím stojí na prověřeném argumentu.

## Reprodukce

```
export ICL_COST_BIN=/path/to/cost.bin     # tabulka C(1..4e9) z EXP-0011, SHA-256 3e0f0db5…7284
python3 test_ldp.py && python3 test_alg7.py
python3 check_cert.py certs/cert_3019.json                      # asi 15 s (přestavba S_34 + Algoritmus 7)
python3 check_cert.py certs/cert_249779.json                    # asi 4–7 min (S_40)
python3 check_cert.py --covering tampered/tamper_ii_S34.txt tampered/tamper_ii_cert_1787.json   # REJECT
```
`covering_S34.txt` je výstup `build.py 34` (8 280 párů, setříděný SHA-256 `ea030a66…d2cd`). Soubor $S_{40}$ se necommituje
(1,4 MB, SHA-256 `bc26e1f5…2e16`, regenerace `python3 build.py 40`, asi 4 min).
