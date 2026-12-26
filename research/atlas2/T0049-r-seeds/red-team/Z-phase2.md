# Oponentura Věty Z · fáze 2 (po přečtení `ZAROVNANI.md`)

Nezávislý oponent, čerstvý kontext. Fáze 1 (`Z-phase1.md`) byla napsaná před otevřením `ZAROVNANI.md`. Teď jsem prošel
celý soubor řádek po řádku a porovnal Větu C′ s důkazem Věty C v `README.md`. Nic necommituji, mimo `red-team/Z-*`
nic neměním.

## Verdikt: **správně s opravami**

- **Matematicky jsem chybu nenašel.** Lemma U, Lemma M, kroky 1–8, Věta C′ i Důsledek N\* platí, jak jsou napsané.
  Všechny konstanty stačí, a to s rezervou.
- **Podmínka (Q2) je zbytečná** (nález 1). Případové rozlišení v kroku 8 jde nahradit jedním řádkem: porovnáním kusů
  v okně $K=P_{t-1}$. Věta Z i Důsledek N\* pak platí pro všechna $q$. Souhlasí to s fází 1, kde se (Q2) numericky
  neprojevila. Úprava je nepovinná, důkaz s (Q2) je správný.
- Opravy jsou dokumentační: README je s novým tvrzením v rozporu (nález 2), chybí cesta ke skriptu (nález 3). K tomu dvě
  stručná místa v důkazu (nálezy 4, 5) a zavádějící poznámka (nález 6).

## Nálezy

| # | Závažnost | Místo | Popis | Návrh opravy |
|---|---|---|---|---|
| 1 | kosmetické (zesílení) | krok 8, případ $z_{t-1,\emptyset}=0$; Poznámky „Proč (Q2)“ | (Q2) není potřeba. V okně $K=P_{t-1}$ dává identita po kusech $z_{t-1,P_{t-1}}=3^{\delta_1}(e_{t,\emptyset}-x_{t,\emptyset})$. Protože $z_{t-1,P_{t-1}}\ge0$, je $e_{t,\emptyset}\ge x_{t,\emptyset}$ bez ohledu na $c_P$. | Nahradit oba případy tímto řádkem (důkaz níže) a vypustit (Q2) z Věty Z i z Důsledku N\*. Případně ponechat (Q2) a uvést, že je zbytečná. |
| 2 | nutná oprava (dokumentace) | `ZAROVNANI.md` ř. 4; `README.md` Verdikt, „Otevřené“, „Co zbývá“, „Co ověřeno“ | ZAROVNANI odkazuje na oddíl README „Věta Z a Důsledek N\*“, který v README není. README stále tvrdí, že (N) je pro řetězce s výpůjčkami otevřená. To je nyní v rozporu s N\*. | Doplnit oddíl do README a opravit Verdikt. Uvést, že N\* potřebuje $\Gamma\ge\Gamma_0(C_0)$, tedy v řeči README $g\ge\Gamma_0(C_0)-2h-2n$. To je mnohem silnější než předpoklad Vět T a C. Příklady: $\Gamma_0=1001$ pro $n=1$, $q=(1,2)$; $5107$ pro $q=(1,2,2)$; $41128$ pro $q=(2,2,2,2)$. |
| 3 | kosmetické (reprodukovatelnost) | Poznámky, ř. 164 | Odkaz na `lowcost.py` je bez cesty. Skript leží v `exact/lowcost.py` (necommitovaný, objevil se během mé kontroly). Chybí příkaz, parametry a výstup. | Uvést cestu, příkaz, čas a výstupní soubor podle pravidla 4 v `CLAUDE.md`. Štítek `OBSERVATION`. |
| 4 | kosmetické | krok 5, ř. 92 | „součet $\ge3^f$, a tedy nenulovou cifru v $[f,f+\Lambda)$“: chybí půl věty. | Doplnit: nejvyšší nenulová cifra součtu je $\ge f$, protože součet je $\ge3^f$. Je $<\max f+\lambda_a\le\min f+\Lambda\le f+\Lambda$. |
| 5 | kosmetické | krok 8, ř. 135 | Z „obě strany jsou v absolutní hodnotě $<M$“ a kongruence modulo $N$ plyne rovnost až pro $2M\le N$. | Napsat $\lvert L-P\rvert\le3^{2h+w_*+1}<3^{\ell_1-\delta_1}$, protože $L\ge-1$ a $P\ge0$. Rezerva v $\Gamma_0$ to pokrývá. Odpadne s nálezem 1. |
| 6 | kosmetické | Poznámky „Proč (Q2)“ | „Levné pohlcení $a_k(3^{\ell_k}-1)+1=3^{2\ell_k}$“ je jev jednoho kroku, ne levný řetězec. $X_1=3^{2\ell_k}$ má cifru na $2\ell_k$, což je podle $(S_\Gamma)$ hluboko v mezeře $\Omega$. Podle kroku 4 to v řetězci s cenou $\le C$ nenastane, ať je $c_k$ jakékoli. | Přeformulovat, nebo s nálezem 1 vypustit. |
| 7 | kosmetické | krok 8, $w^{(t-1)}=\max(\cdot,w_1)$; aplikace Lemmatu U | $\max$ s $w_1$ není potřeba, protože kus $e-x\le e$. U Lemmatu U je $v_K$ součet tří kusů. Je třeba $\max w+1<\Gamma-\delta_1$, což text implicitně má („šířky $<\Gamma-\delta_1-1$“). | Jedna věta navíc. |

## Kontrola po částech

**Předpoklady.**
- $c_1=2R(q_1;n)\ge2$, $c_k\equiv1$, $c_1\equiv2\pmod3$, $c_{[r]}<3^h$. Správně.
- Rozprostření pro $m\ne m'\in\{0,1,2\}^r$: nejvyšší index $k$ s $m_k\ne m'_k$ dá rozdíl
  $\ge\ell_k-2\sum_{j<k}\ell_j\ge\Gamma$. Pro $k=1$ je rozdíl $\ge\ell_1\ge\Gamma$. Správně.
- Báze: $b_K-b_{K'}=\ell(K)-\ell(K')$ pro neprázdné $K,K'$. Dále $b_K-b_\emptyset\ge\ell_1-\delta_1\ge\Gamma-\delta_1$.
  Nepřekrývání pro $w\le\Gamma-\delta_1$ tedy platí.

**Lemma U.** Správně. Báze jsou navzájem různé a vzdálené aspoň $\Gamma-\delta_1$. Případ jediného nenulového $v_K$
je triviální.

**Lemma M.**
- Pro $M\ne\emptyset$ je $\ell(J)+b_M=b_{J\cup M}$ (protože $J\cap M=\emptyset$).
- Pro $M=\emptyset\ne J$ je $\ell(J)=b_J+\delta_1$. Pro $J=M=\emptyset$ je pozice 0.
- Okno $K$ určí dvojici: $J=K\cap R$, $M=K\setminus R$.
- Kus je $<3^{h+w+\delta_1}$.

Správně.

**Krok 1.** Teleskop i $Z_0=0$ sedí.

**Krok 2.** $\omega_\emptyset=3^h$ leží na pozici $h<w_0$, protože $n\ge1$. $\omega_K\le c_{[r]}U<3^h$. Okna jsou disjunktní a
každá mezera končí na $\ell(K')$, $K'\ne\emptyset$. Délka mezery je $\ge\Gamma-w_0$, což je víc než $\delta_1$, takže i víc
než $\delta_0$.

**Krok 3.**
- $v<2\cdot3^h<3^{h+1}$.
- Atomů je $\le2^r\sum_{t\ge2}\#\{e:x_{t,e}\ne0\}\le2^rC$.
- $s(\Xi)\le\sum s(v)\le N_a\cdot2(h+1)$ ze subaditivity.

Správně.

**Krok 4 (Lemma A).**
- Rekurence výpůjček i to, že od $j_0$ do $b_G$ jsou samé výpůjčky, je správně.
- $s(X_1)\ge\sum_{(j_0,b_G)}(2-\xi_j)\ge2(b_G-j_0-1)-B$. Odtud $j_0\ge b_G-1-(C+B)/2>b_G-\delta_0$.
- Důsledek: kus $X_1$ v okně $K$ leží v $[\ell(K)-\delta_0,\ell(K)+w_0)\subseteq[b_K,b_K+w_1)$.

Správně.

**Krok 5 (Lemma B).**
- Ve shluku je každý další $f$ menší než předchozí $f+\lambda_a$. Rozpětí je proto $\le(m-1)(\lambda_a-1)+\lambda_a\le N_a\lambda_a$.
- Součet shluku je $<N_a3^{\max f+h+1}\le3^{\max f+\lambda_a-1}$ a je dělitelný $3^{\min f}$.
- Rozpětí shluků jsou disjunktní, takže se cifry $\Xi$ skládají bez přenosů.
- Pro $f<b_G-\delta_1$ je nejvyšší cifra shluku na pozici $p\in[f,f+\Lambda)\subseteq[a_G,b_G-\delta_0)$. To je spor
  s Lemmatem A (doplnění viz nález 4).

Správně.

**Krok 6 (Lemma C).** $|\ell(K_J)-\ell(\mathbf1_{K_\emptyset}+\mathbf1_J)|<w_0+\delta_1<\Gamma$. Pro $K_J=\emptyset$ platí
nerovnost také, protože $[0,w_0)\subseteq[-\delta_1,w_0)$. Z rozprostření plyne $K_\emptyset\cap J=\emptyset$ a pro
$J=P_{t-1}$ dostaneme $K_\emptyset\subseteq S_{t-1}$. Správně.

**Krok 7.** Členů je $t\le p+1\le r+1$ a kusy jsou $<3^{w_1+h+\delta_1}$. Správně.

**Krok 8.**
- Identita: obě strany jsou $A_{P_t}D_t$.
- Kus $A_{P_{t-1}}X_t$ v okně $K\subseteq S_{t-1}$ je $c_{P_{t-1}}x_{t,K}$. Kus $A_{P_t}D_t$ tam je $c_{P_{t-1}}e_{t,K}$.
  Ověřeno přes Lemma M včetně posunu $3^{\delta_1}$.
- Případ $z\ge1$: Lemma U dá identitu po kusech a z ní $e_{t,K}\ge x_{t,K}$.
- Případ $z=0$: redukce modulo $3^{\ell_1-\delta_1}$ dává $c(x-e)=1$, což je pro $c\ge2$ spor (s doplněním z nálezu 5).
- Šířky: $w^{(t)}\le\max(n+p(h+\delta_1),\,w_1+(p-1)(h+\delta_1))\le w_*$.

Správně.

**Věta C′ proti README.** Prošel jsem důkaz Věty C v README po větách. Kromě obecných kroků (subaditivita, teleskop,
silná forma, (N) z ní) používá přesně tyto věci:
- nepřekrývání kusů $E_t$ a kusů samotného $D_t$ (vlastnost 1). Pozice jsou $\ell(L)-\delta_1$ nebo $\ell(L)$ pro okno
  $L=J\cup K$, s jedinou dvojicí na okno. Rozestup je $\ge\Gamma-\delta_1$, kusy $<3^{w+h}$;
- $3\mid B$, $B\ne1$ a „$+1$ nepřenese“ (vlastnost 2). Potřebuje $w+h\le\ell_1-\delta_1$;
- Lemma R a $s(c_JU)=n\prod\sigma_k$ (vlastnost 3).

$D_{p+1}=U$ má šířku $n\le w$. Jiný skrytý předpoklad jsem nenašel. Správně.

**Důsledek N\*.**
- $\sum_t\mathrm{def}(R_t)\le\sum_{k\ge2}\sigma_k$, protože index 1 je vždy minimem své skupiny. Mez (N) je tedy
  $\le C_0+1$.
- Věta Z se použije s $C=C_0$.
- Podmínky Věty C′ pro $w=w_*$: $\Gamma_0-\delta_1>w_*+h$ a $\ell_1-\delta_1\ge\Gamma_0-\delta_1>w_*+h+1$.
- Pro $r\ge2$ to dává spor.

Správně.

## Konstanty: kde se co používá

| Použití | Potřeba | Splněno z $\Gamma\ge\Gamma_0$? |
|---|---|---|
| okna $W_K$ disjunktní | $w_0<\Gamma$ | ano |
| Lemma A: výpůjčka do $a_G$ | $\Gamma-w_0>\delta_0$ | ano |
| Lemma B: $[b_G-\delta_1,b_G)$ uvnitř mezery | $\Gamma-w_0>\delta_1$ | ano |
| Lemma B: rozpětí shluku | $N_a3^{h+1}\le3^{\lambda_a-1}$ | ano (z definice $\lambda_a$) |
| Lemma C | $w_0+\delta_1<\Gamma$ | ano |
| jednoznačnost kusů (nejširší kus $A_{P_t}D_t$) | $w_*+h+\delta_1+1<\Gamma-\delta_1$ | ano, rezerva $h+\delta_1+\lceil\log_3(r+1)\rceil+3$ |
| jednoznačnost kusů $Z_t$ | $w_Z+1<\Gamma-\delta_1$ | ano |
| redukce mod $3^{\ell_1-\delta_1}$ | $2h+w_*+1<\ell_1-\delta_1$ | ano |
| Věta C′ | $\Gamma>w_*+h+\delta_1$, $\ell_1-\delta_1>w_*+h+1$ | ano |
| Lemma A: mez na $s(\Xi)$ | $B=2N_a(h+1)$ | ano |

Skryté předpoklady, které jsem zkontroloval:
- $X_t=0$: Lemma C platí naprázdno;
- $t=p+1$ s prázdným zbytkem: $S_p=\emptyset$ a $E_{p+1}=U$;
- $p=1$: $Z_1=X_1$;
- okno $K=\emptyset$ s bází $0$ místo $-\delta_1$: Lemma M i C to ošetřují správně;
- posun $3^{\delta_1}$ v Lemmatu M: konzistentní v krocích 7 a 8 i ve Větě C′;
- záporné kusy: Lemma U je připouští, v kroku 8 se nezápornost dokazuje;
- $D_t\ge1$: Věta Z ho nepotřebuje, Věta C′ ano ($N(D_t)\ge1$).

## Důkaz nálezu 1 (krok 8 bez (Q2))

Pro $t\ge2$ je $P_{t-1}\ne\emptyset$. V okně $K=P_{t-1}$ mají tři členy identity
$(Z_{t-1}-1)+A_{P_{t-1}}X_t=A_{P_t}D_t$ tyto kusy:
- $Z_{t-1}-1$: $z_{t-1,P_{t-1}}\ge0$ (okno není $\emptyset$, takže $-1$ se ho netýká);
- $A_{P_{t-1}}X_t$: $J=P_{t-1}$, $M=\emptyset$, tedy $c_\emptyset x_{t,\emptyset}3^{\delta_1}=3^{\delta_1}x_{t,\emptyset}$;
- $A_{P_t}D_t$: $J=P_{t-1}$, $M=\emptyset$, tedy $c_{R_t}d_{t,\emptyset}3^{\delta_1}=3^{\delta_1}e_{t,\emptyset}$.

Lemma U platí pro identitu bez ohledu na znaménko $z'_\emptyset$, takže $z_{t-1,P_{t-1}}=3^{\delta_1}(e_{t,\emptyset}-x_{t,\emptyset})$.
Odtud $e_{t,\emptyset}\ge x_{t,\emptyset}$.
- Pro $K\ne\emptyset$, $K\subseteq S_{t-1}$ dává okno $K$ jako dosud $c_{P_{t-1}}(e_{t,K}-x_{t,K})=z_{t-1,K}\ge0$.
- Všechny kusy $D_{t-1}$ jsou tedy nezáporné a Tvrzení($t-1$) platí. Případ $z_{t-1,\emptyset}=0$ ani (Q2) nejsou potřeba.
  (Pro $c_{P_{t-1}}=1$ a $z_{t-1,\emptyset}=0$ by vyšlo $e_{t,\emptyset}-x_{t,\emptyset}=-1$, a to je s tímto řádkem ve sporu.)
- Kroky 1–7 a Věta C′ (Q2) nepoužívají. Proto Důsledek N\* platí pro všechna $q$ s $r\ge2$.

Numerická kontrola identity v okně $P_{t-1}$ s praktickými okny ($\delta=5$) na všech řetězcích s cenou $\le\mathrm{need}+7$,
včetně $q=(1,1)$, $(1,1,1)$, $(1,1,2)$: 3046 případů, 0 selhání (`Z-q2fix.txt`). První běh s $\ell_1=16$ hlásil selhání.
Šlo o artefakt testu: moje testovací okno ($W=19>\ell_1-\delta$) se překrývalo s oknem $\{1\}$. S $\ell_1=30$ je 0 selhání.

## Numerická podpora dílčích lemmat

`Z-lemmas.py`, vyčerpávající výčet řetězců s cenou $\le\mathrm{need}+7$, 8 instancí včetně $q$ s jedničkami:
- cifry $X_1$ leží v $[\ell(K)-2,\ell(K)+w_0)$, posun pod oknem roste s cenou, ne s $\ell$ (Lemma A);
- žádná cifra $X_t$, $t\ge2$, neleží nejblíž oknu $K\not\subseteq S_{t-1}$ (Lemma C);
- případ $z_{t,\emptyset}=0$ nenastal ani jednou.

Výstup je v `Z-lemmas.txt`.

## Srovnání s fází 1

- (i) Rozpětí shluků: řešeno správně. Dolní konec shluku drží dělitelnost, horní konec mez $N_a3^{\max f+h+1}$.
- (ii) Výpůjčka shora dolů: řeší ji identita po kusech v kroku 8. Výpůjčka by vyžadovala $e_{t,K}<x_{t,K}$, a to vylučuje
  nezápornost kusů $Z_{t-1}$. Je to elegantnější, než jsem čekal: běh dvojek se nemusí sledovat.
- (iii) $\delta_1\ge\delta_0\ge(C+B)/2$ roste s $C$, jak numerika vyžaduje (posun asi $C/2$).
- (iv) (Q2): jak jsem tipoval, je jen technická. Nález 1 ji odstraňuje úplně.
- Riziko z bodu 3 fáze 1 (řád 3 modulo $a_1$) zabije Lemma A, jak jsem čekal.

## Co oponentura neověřuje

- Kontrola jednoho modelu, ručně. Nic v Leanu.
- $\Gamma_0$ je velké, takže numerika testuje jen kvalitativní obsah lemmat, ne konstanty.
- `exact/lowcost.py` ani `HLAVY.md` jsem nečetl, nejsou předmětem úkolu.
- Důsledek pro $K$ dál vyžaduje `prod_head` a `F_two_lower` pro $r$ seedů (ZAROVNANI to poctivě uvádí).

## Příkazy (adresář `red-team/`)

```
python3 Z-lemmas.py '[(1,(1,2),24),(1,(2,2),32),(2,(1,2),40),(1,(1,1),24),(2,(1,1),32),(1,(1,2,2),16),(1,(1,1,1),12),(1,(1,2,1),16)]' 7 > Z-lemmas.txt   # 12 s
python3 Z-q2fix.py '[(1,(1,2),24),(1,(1,1),24),(2,(1,1),32),(1,(1,1,1),24),(1,(1,2,2),30),(1,(1,1,2),30)]' 7 5 > Z-q2fix.txt                          # 41 s
```
Časy všech běhů obou fází jsou v `Z-times.txt`. Celkem asi 7 CPU-minut.
