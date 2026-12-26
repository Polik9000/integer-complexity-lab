# Oponentura Věty Z · fáze 1 (naslepo, před čtením `ZAROVNANI.md`)

Nezávislý oponent, čerstvý kontext. Přečteno: `README.md` (Značení, D-rekurence, Lemma R, Věta T, Lemma O, Věta C),
`NOTES.md` a zadání s formulací Věty Z a Důsledku N\*. `ZAROVNANI.md` jsem v této fázi neotevřel. Skripty autora jsem
nepoužil. Mimo `red-team/Z-*` nic neměním, nic necommituji.

## (a) Jak by Věta Z mohla být nepravdivá (úvaha předem)

Tvrzení: při ceně $\le C$ a dost velkém $\Gamma$ je každé $D_t$ čisté vůči $S_t$, s bázemi $\ell(K)-\delta_1$ a šířkou $w_*$
nezávislými na $\ell$.

1. **Výpůjčka při odčítání shora dolů.** $D_t=A_{R_{t+1}}D_{t+1}-X_{t+1}$. Má-li $X_{t+1}$ cifru v okně $K$, kde
   $A_{R_{t+1}}D_{t+1}$ nic nemá, vznikne v $D_t$ běh dvojek přes celou mezeru. Takový běh musí někde zaplatit. Jediné místo,
   které umí běh „spolknout“, je $+1$ v $X_1=A_{R_1}D_1+1$ a přenosy mezi kusy. Toto je hlavní riziko.
2. **Násobení umí snížit ciferný součet.** Například $2\cdot(3^L+1)/2=3^L+1$. Kus $c\cdot D$ tedy může být levný, i když
   $D$ je drahé. Čistý kus $3^{\ell(R)}D$ (koeficient 1) ale běh zachová, dokud se kusy nepřekrývají.
3. **Řád trojky modulo $a_k$.** $D_1=(3^M-1)/A_{R_1}$ dává $X_1=3^M$, cena 1. Na horní mez $\ell$ se věta nespoléhá, takže
   $M=\mathrm{ord}_{a_1}(3)$ může být menší než $\ell_2$. $D_1$ je pak pseudonáhodné a nečisté. Čekám, že to zabije identita
   $\Xi=\Omega-X_1$: $\Omega-3^M$ má běh dvojek dlouhý asi $M-\ell_1$, ale $s(\Xi)$ je omezené. Totéž plyne z toho, že $D_1$
   musí vzniknout shora jako $A_{R_2}D_2-X_2$.
4. **Proč (Q2).** Pro $c_k=1$ je $a_k(3^{\ell_k}-1)+1=3^{2\ell_k}$: běh dvojek délky $\ell_k$ zmizí jedním přenosem. Pro
   $c_P\ge2$ analog vyžaduje $c\,x\equiv-1\pmod{3^m}$, tedy periodické $x$ (pro $c=2$ je $x=11\dots1$), a čistá kopie
   $3^{\ell(R_1)}x$ je drahá. V řetězci ale uzel na úrovni $\ell_k$ s $k\notin S_1$ musí přijít shora, a to stojí nezávisle
   na $c_k$. **Odhad: (Q2) je spíš technická podmínka důkazu.**
5. **Rušení cifer v mezerách mezi více $X_t$.** Součet kladných čísel nemůže být nula. Nejnižší nenulová cifra shluku
   atomů leží nad nejnižším atomem shluku. Je-li rozpětí shluku omezené (počet atomů krát asi $h$), zůstane shluk hluboko
   v mezeře a vynutí běh v $X_1$. Čekám, že to projde, ale důkaz musí rozpětí shluku omezit i s přenosy.
6. **Posun pod okno.** Čekám cifry kousek *pod* $\ell(K)$: výpůjčka z okna do několika pozic pod ním. Posun o $d$ by měl
   stát asi $2d$. Proto $\delta_1$ musí záviset na $C$. Ve fázi 2 ověřím, že $\delta_1$ v důkazu je aspoň tak velké.

## (b) Program

`Z-enum.py` (vlastní kód). **Vyčerpávající** výčet všech relaxovaných řetězců s cenou $\le B$ pro dané pořadí.

- Teleskopem: $\sum_{t=1}^{p+1}A_{P_{t-1}}X_t=A_{[r]}U+1=\Omega$. Naopak každá $(p+1)$-tice nezáporných násobků 3 s touto
  identitou určí shora celá $D_t$ s $D_0=-1$. Je to řetězec, právě když $D_1,\dots,D_p\ge1$ (kontroluje se na konci).
- $X_1=\Omega-\sum_{t\ge2}A_{P_{t-1}}X_t$ je tedy určené. DFS jde po trojkových pozicích $g=0,1,\dots$ a volí cifry
  $X_2,\dots,X_{p+1}$ na pozici $g$. Cifra $X_1$ na pozici $g$ je pak už pevná (cifra $(\Omega-S)\bmod 3^{g+1}$).
- Průběžná cena je platná dolní mez. Větev se ořízne, když cena překročí $B$ nebo $S>\Omega$. Horní pozice $X_t$ jsou
  omezené $\Omega/A_{P_{t-1}}$ a $X_{p+1}<A_{R_{p+1}}U$. Žádná jiná heuristika.
- **Kontrola správnosti.** `Z-enum.py --selftest` (20 párů instance × pořadí, $r=2$) a `Z-selftest3.py` (70 párů,
  $r=2,3$, malé úrovně): hrubá síla přes všechna celá $D_t$. Shoda 90/90 (`Z-selftest.txt`, `Z-selftest3.txt`).
- **Čistota.** Pro každé $D_t$ ($1\le t\le p$) a každou nenulovou cifru počítám vzdálenost od oken
  $[\ell(K),\ell(K)+h+n)$, $K\subseteq S_t$, kde $K=\emptyset$ dává $[0,h+n)$. Maximum je „exkurze“ (0 = čisté
  v nejužším smyslu). Zvlášť hlásím cifry u oken $K\not\subseteq S_t$ a nejdelší běh dvojek.
- `Z-offsets.py` hlásí znaménkový posun cifer vůči nejbližší úrovni $\ell(K)$, $K\subseteq S_t$.

Úrovně: $\ell_1=G$, $\ell_k=2\sum_{j<k}\ell_j+G$ (přesně hranice rozprostření s $\Gamma=G$). Navíc nepravidelné úrovně.
Pro každou instanci se projdou **všechna** pořadí ($r=2$: 5, $r=3$: 25). Mez je $B=\mathrm{need}+E$, kde
$\mathrm{need}=n+2+\sum_t\mathrm{def}(R_t)$.

## Příkazy a časy (adresář `red-team/`, Python 3.13, 1 jádro na běh)

```
python3 Z-enum.py --selftest > Z-selftest.txt                                   # 0.2 s
python3 Z-selftest3.py > Z-selftest3.txt                                        # 5 s
python3 Z-enum.py --cases '[(1,(1,2),6),(1,(1,2),12),(1,(1,2),24),(1,(2,2),8),(1,(2,2),16),(1,(2,2),32),
   (2,(1,2),10),(2,(1,2),20),(2,(1,2),40),(1,(1,1),6),(1,(1,1),12),(1,(1,1),24),(2,(1,1),8),(2,(1,1),16),
   (2,(1,1),32)]' --extraB 11 --wextra 0 --tol 0 > Z-r2.txt                       # 7 s
python3 Z-enum.py --cases '[(1,(1,2,2),G)]' --extraB 9 --wextra 0 --tol 0 > Z-r3-122-G<G>.txt   # G=8,16,24: 15/33/65 s
python3 Z-enum.py --cases '[(1,(1,1,1),G)]' --extraB 9 --wextra 0 --tol 0 > Z-r3-111-G<G>.txt   # G=6,12: 9/22 s
python3 Z-enum.py --cases '[(1,(1,1,2),8),(1,(1,1,2),16)]' --extraB 8 --wextra 0 --tol 0 > Z-r3-112-G8-G16.txt   # 27 s
python3 Z-enum.py --cases '[(1,(1,2,1),8),(1,(1,2,1),16)]' --extraB 8 --wextra 0 --tol 0 > Z-r3-121-G8-G16.txt   # 27 s
python3 Z-enum.py --cases '[(2,(1,2,2),12)]' --extraB 5 --wextra 0 --tol 0 > Z-r3-n2-122-G12.txt                 # 2 s
python3 Z-enum.py --cases '[(2,(1,1,1),8),(2,(1,1,1),16)]' --extraB 7 --wextra 0 --tol 0 > Z-r3-n2-111-G8-G16.txt # 39 s
python3 Z-enum.py --cases '[(1,(1,2,2),0,(10,45,130)),(1,(1,2,2),0,(9,61,200))]' --extraB 7 --wextra 0 --tol 0 > Z-r3-122-irreg.txt
python3 Z-enum.py --cases '[(1,(1,1,1),0,(10,45,130)),(1,(1,1,1),0,(9,61,200))]' --extraB 7 --wextra 0 --tol 0 > Z-r3-111-irreg.txt
python3 Z-enum.py --cases '[(1,(1,2),0,(9,100)),(1,(2,2),0,(13,77)),(2,(1,2),0,(17,90)),(1,(1,1),0,(9,100))]' \
   --extraB 11 --wextra 0 --tol 0 > Z-r2-irreg.txt                               # 2 s
python3 Z-offsets.py '[(1,(1,2),24),(1,(2,2),32),(2,(1,2),40),(1,(1,1),24),(2,(1,1),32),(1,(1,2,2),16),(1,(1,1,1),12)]' 7 > Z-offsets.txt
```
Časy jsou v `Z-times.txt`. Celkem asi 5 CPU-minut.

Formát řádku `profile`: `cena:#řetězců/max. exkurze`. Hvězdička značí cifru u okna $K\not\subseteq S_t$.

## Výsledky

1. **Žádný protipříklad k jevu.** Ve všech instancích, s (Q2) i bez ní, závisí maximální exkurze jen na ceně, ne na $G$.
   Jakmile je $G$ aspoň malé (kolem 8–12), jsou profily pro $G$ a $2G$ (i $4G$) **identické**: stejný počet řetězců každé
   ceny a stejná maximální exkurze. Příklad $n=1$, $q=(1,2)$, pořadí `1/2`, $G=12$ i $24$:
   `4:2/0 6:2/0 8:4/1 10:6/2 12:14/3 14:30/4`.
2. **Tvar nečistoty.** Všechny cifry mimo okna leží **pod** úrovní $\ell(K)$, $K\subseteq S_t$. Posun roste asi jako
   $(\text{cena}-c_0)/2$: v $q=(1,2)$ je posun $-1,-2,-3,-4$ při ceně $8,10,12,14$ (`Z-offsets.txt`). Nad oknem je posun
   nejvýš $h+n-1$. To přesně odpovídá bázím $\ell(K)-\delta_1$ a znamená, že **$\delta_1$ musí růst s $C$**.
   Příklad (`1|2|3/`, $q=(1,2,2)$, $G=16$, cena 10): $D_2=3^{143}+1$, tedy uzel na $\ell_3-1$.
3. **Uzly mimo $S_t$ ani dlouhé běhy dvojek** se v levných řetězcích nevyskytly. Hvězdička se objevila jen u $q=(1,2)$,
   $G=6$, cena 14 (exkurze 8). To je efekt příliš malého $\Gamma$ vůči $C$, ten se u $G\ge12$ ztratí.
4. **(Q2) se numericky neprojevila.** Instance $q=(1,1)$, $(1,1,1)$, $(1,1,2)$ a $(1,2,1)$ se chovají stejně jako
   instance s (Q2). Trik $3^{2\ell_k}$ se v celém řetězci nerealizuje, protože uzel $\ell_k$ pro $k\notin S_1$ musí přijít
   shora. Pro tyto parametry je tedy (Q2) nejspíš jen technická podmínka důkazu (`OBSERVATION`).
5. **(N) platí** ve všech prošlých párech: minimální cena $\ge\mathrm{need}$ (kontrola v `Z-r*.txt`). Například
   $n=2$, $q=(1,2)$, `1|2/`: minimum 5, need 4. U $r=2$ to souhlasí s `exact_r2.txt` předchozí oponentury, kde je to stejné
   pro pořadí, která existují i tam.

## Co to neukazuje

- Konečný test malých instancí: $r\le3$, $n\le2$, $C\le16$, $\Gamma\le40$, jedna implementace (ověřená hrubou silou).
  Věta má $\Gamma_0$ obrovské. Test ukazuje jen *jev* (exkurze závisí na ceně, ne na $\ell$), ne konstanty.
- $r=3$ s $n=2$ jen s malou rezervou ($E=5$, resp. $7$). $r\ge4$ netestováno.
- Okno šířky $h+n$ je moje volba. Hlásím proto znaménkové posuny, ne jen ano/ne.

## Očekávání pro fázi 2

Nejvíc mě zajímá: (i) jak důkaz omezí rozpětí shluků s přenosy; (ii) jak řeší výpůjčku shora dolů (bod 1); (iii) zda
$\delta_1$ roste s $C$ (podle numeriky musí, posun je asi $C/2$); (iv) kde přesně se použije $c_P\ge2$, když numerika
(Q2) nepotřebuje.
