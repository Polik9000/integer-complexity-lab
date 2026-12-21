# F1 — graf závislostí důkazu věty E

Graf jsem sestavil sám podle vlastní rekonstrukce (`BLIND.md`). Se souborem `E-synthesis/DEPENDENCIES.md`
jsem ho porovnal až ve fázi 2. Je s ním v souladu; rozdíly v podání jsou uvedeny na konci.

## 1. Uzly

| Uzel | PROOF | Obsah | Přímo používá |
|---|---|---|---|
| **N1** | §1 | definice $C$, $I$, $L_j$, $d_j$; Selfridgeova mez $n\le3^{P/3}$; $P(3^r)=3r$ | — |
| **N2** | §1 | monotonie $L_j$, existence $P_*$, $K_P$ (stabilizace); $P_*(3^rn)=P_*(n)+3r$; subaditivita $P_*$ | N1 |
| **N3** | §1 | $\Delta=\sum d_j$, $K=\max\{j:d_j>0\}$; nutnost ve větě E | N2 |
| **N4** | §2 | vlastnosti $s$; $s\le P$ | N1 |
| **N5** | §2 | lemma o číslicích $s\le2^{\delta/e}$, mezera $\delta\ge e$; stabilní verze | N1, N2, N4 |
| **N6** | §2 | menší sčítanec těsného součtu $x\le2\cdot3^{\delta/3}$ | N1 |
| **N7** | §2 | lemma o uniformitě $K_P(n)\le V(\delta_P(n))$ | N1, N2, N5, N6 |
| **N8** | §3 | $\delta(a3^k+b)\le D$ stejnoměrně v $k$ | N1 |
| **N9** | §3 | separační lemma (součty; součiny, i se stabilním přebytkem $H$) | N5, N6, N8, N2 |
| **N10** | §3 | věta A (rekurence $F_P$) | N2 (báze $b=0$), N9 |
| **N11** | §3 | jeden práh pro všechna $j$; stabilní vzorec $\min_{i\le V}F(a,3^ib)$ | N10, N7, N8 |
| **N12** | §4 | (1) $C_*(a)\le F\le C_*(a)+s(b)$; $F(1,b)=s(b)$ | N10, N4, N2 |
| **N13** | §4 | $\gamma(a)$; první nečistý násobitel stojí $\ge C_*(a)+\gamma(a)$ | N12, N2 |
| **N14** | §4 | transfer (2) | N9 (s přebytkem), N11, N12, N13 |
| **N15** | §4 | (3) $3^\ell+c$ stabilní s cenou $3\ell+s(c)$, $\gamma\to\infty$ | N11, N12 ($a=1$), N9 (s přebytkem) |
| N16 | §5 | jediný pokles (volitelné) | N11, N12, N13, N15 |
| **N17** | §6 | vkládací lemma (4) | N10, N11, N12, N13, N7, N1 (Selfridge pro $\sum x_i$), N4, stabilita $t$ |
| **N18** | §7 | zpětné plánování (6) | N17 (jen tvar (4)), N3 |
| **N19** | §8.1 | formální volby; stabilita a cena $t_i$; identita pro $g_i$ | N15, N18 |
| **N20** | §8.2 | číslice $a_i$, $b_i$; $s(b_i)=S_i$, $s(a_i)=W_i$, $3\nmid b_i$ | jen aritmetika (N4) |
| **N21** | §8.3 | existence v pořadí $m\to t_i\to\ell\to k_1\to\dots\to k_R$; invariant pro $\gamma$ | N14, N17, N19, N20, N11 |
| **E** | §1, §8 | věta E | N3 (nutnost), N21 + N18 (postačitelnost) |
| N22 | §9 | mnoho prvočinitelů (volitelné) | E, periodicita mod $p$ |
| N23 | §3 | tvrzení o remízách ve větě A (volitelné) | N9, N10 |

Uzly, které věta E nepotřebuje: N16 (§5), N22 (§9), N23 (remízy) a celá varianta s gramatikou $I$.

## 2. Kritická cesta

```
N1 ─┬─ N4 ─┬─ N5 ─┬─ N7 ──────────────┐
    │      │      │                    │
    ├─ N6 ─┼──────┤                    │
    │      │      │                    ▼
    ├─ N2 ─┴──────┴─ N9 ── N10 ──── N11 ──┬── N12 ── N13 ──┬── N14 ─────────┐
    │                 ▲                   │                 │                │
    └─ N8 ────────────┘                   │                 ├── N15 ── N19 ──┤
                                          │                 │          ▲     │
                                          └─────────────────┴── N17 ── N18   │
                                                                  │          ▼
                                                                  └──────► N21 ──► E
                                                      N20 (aritmetika) ──────┘
```

## 3. Kruhovost

Nenašel jsem žádnou. Pořadí je lineární §1 → §8. Čtyři místa, kde by kruhovost hrozila, jsem
zkontroloval zvlášť:

* **Uniformita (N7) nepoužívá větu A.** Používá jen defekt, číslice a první dosažení. Věta A (N10)
  uniformitu nepoužívá vůbec. Jednotný práh (N11) ji používá jen ke ztotožnění sloupců $j>V$.
* **(4) (N17) nepředpokládá stabilitu koeficientu $a$.** Stabilní je jen $t$, a ta pochází z (3) (N15)
  přes §8.1. Neplyne z věty E.
* **Invariant $\gamma(a_{i-1})>\sum_{l\ge i}S_l$ (N21)** se v každé fázi získá z transferu (N14) s
  přebytkem $\sum_{l>i}S_l$. Ten je pevný, protože všechna $S_l$ jsou zvolena v §8.1 před konstrukcí
  koeficientů. Podmínka tedy nezávisí na budoucích $k_l$.
* **Pořadí voleb.** $m$ závisí jen na seznamu. $t_i$ závisí jen na $m$. $\ell$ závisí na $m$ a
  $t_i$, protože $\gamma(a_0)$ musí převýšit $\sum S_l$ podle (3). $k_i$ závisí jen na už pevných
  $a_{i-1}$ a $b_i$. Nikde se nebere maximum přes nekonečnou pohyblivou rodinu.

## 4. Vnější závislosti

Důkaz je samonosný. Selfridgeova mez i existence stabilizace (Altman–Zelinsky) jsou v §1 dokázány
znovu. Nepoužívá se žádný výpočet, klasifikace malých defektů, prvočíselná hypotéza ani věta o
pokrytích polynomy. To jsem ověřil při rekonstrukci ve fázi 1, kdy jsem literaturu nečetl.

## 5. Co zbude, když některý uzel padne

| Kdyby padl | Zůstane | Padne |
|---|---|---|
| N23 (remízy) | vše | jen tvrzení o všech optimálních kořenech |
| N16 (§5) | vše; E nepoužívá | samostatný důkaz jediného poklesu |
| jen kosmetika N7 (např. $B+\lfloor M/2\rfloor\to B+M+1$) | vše (původní mez z C stačí) | — |
| N11 ve formě „jeden práh“ | E přes alternativu z C/D2 (sloupce do $\max(V,h+K(a))$) | jen stylistické zjednodušení |
| N20 ve verzi $0,2,8$ | E přes původní verzi C ($0,2,5$; ověřil jsem ji také) | — |
| N9 (separace) | jen §1–§2 | věta A a vše dál |
| N17 ((4)) | §1–§5, tj. jediný pokles a neomezenost $(K,\Delta)$ | plná věta E |

**Postřeh.** Pro novou formulaci jednotného prahu (N11) i pro novou digitální konstrukci (N20) existuje
v C ověřená záložní cesta. Případná chyba v částech nových v E by proto větu E neohrozila. Jediné uzly
bez alternativy jsou N9 a N17. V N9 jsou ale dvě nezávislé verze (C a D2) a obě jsem ověřil.

## 6. Srovnání s `E-synthesis/DEPENDENCIES.md`

* Tabulka „What survives …“ v E se s mým oddílem 5 shoduje.
* E uvádí tři důkazy věty A (C/D1, D2, D3 přes pokrytí). Verzi D3 jsem nekontroloval, protože pro
  samonosný důkaz není potřeba. Verze C a D2 jsem ověřil.
* E má navíc uzly pro výsledky mimo větu E (kvantitativní B, sousední rozdíly, uzávěr dělitelů).
  Ty nejsou předmětem tohoto auditu.
