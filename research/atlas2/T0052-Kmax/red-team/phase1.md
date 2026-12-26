# T0052 · oponentura, fáze 1 (psáno před čtením README T0052)

Oponent: nezávislý kontext (AI, týž model). Podklady: jen T0040 (Věta 1, Věta 3, Důsledek 4), T0048 (Důsledek 3, Důsledek 4),
řádky R-0366 a R-0382 v `RESULTS.md`, a pro kontrolu $\gamma$ T0030 Lemma 4. README, PREREG ani skripty T0052 jsem v této fázi
nečetl.

Značení podle zadání: $F(d)=(d/e)\max(W_{\mathrm{neg}}(d)+1{,}06d+2{,}64,\ 2{,}34d+8)$, $D_m=5{,}142+E(m-1)$.

## Předběžné kontroly

**P1. Monotonie $W_{\mathrm{neg}}$.** Podmínka v definici je $\delta(H3^{K'}-c)<\min(\delta_{st}(H),d)-0{,}93$. Pravá strana je
v $d$ neklesající, takže množina přípustných trojic $(H,K',c)$ s rostoucím $d$ roste a supremum neklesá. Pro $d\le0{,}93$ je
množina prázdná ($\delta\ge0$), tedy $W_{\mathrm{neg}}=0$. **$W_{\mathrm{neg}}$ je neklesající.** Konečnost: T0048 Důsledek 3 (c),
$W_{\mathrm{neg}}(d)<2^{d-0{,}93}P(d)$.

**P2. Monotonie $F$.** Pro $d>0$ je $d/e$ kladné rostoucí a oba argumenty maxima jsou neklesající (P1, lineární členy
s kladnými koeficienty), maximum je tedy neklesající a kladné. Součin dvou kladných neklesajících funkcí je neklesající.
**$F$ je neklesající na $(0,\infty)$.**

**P3. Monotonie $K_{\max}$.** $K_{\max}(D)=\sup\{K(n):n\ne1,\ \delta_{st}(n)\le D\}$, množina roste s $D$. Neklesající, triviálně.
Pozor: v následujícím monotonii $F$ ani $K_{\max}$ vlastně nepotřebuji, stačí vložit $N_k$ přímo do množiny pro větší $D$.

**P4. $\Delta(a)\le\lfloor\delta(a)\rfloor$.** $C(3^ja)\ge3\log_3(3^ja)$, tedy $L_j(a)\ge3\log_3a$ pro všechna $j$ a $C_*(a)\ge3\log_3a$.
Proto $\Delta(a)=C(a)-C_*(a)\le\delta(a)$, a protože $\Delta(a)\in\mathbb Z$, je $\Delta(a)\le\lfloor\delta(a)\rfloor$.

**P5. $\gamma(a)=\infty$ pro prvočíslo $a$.** T0030 Lemma 4, případ (ii): první nemocninový násobitel $3^vd$ s $d\mid a$,
$1<d<a$, $3\nmid d$. Pro prvočíslo $a$ takové $d$ není, $\min\emptyset=+\infty$. Souhlasí s T0040.

**P6. $E(n)\le2\log_2n$.** $\lfloor\log_2n\rfloor\le\log_2n$ a $\mathrm{popcount}(n)\le\lfloor\log_2n\rfloor+1$, tedy
$E(n)\le2\lfloor\log_2n\rfloor\le2\log_2n$ ($n\ge2$). Pro $n=2^j$ je $E=j$.

**P7. Podmínka $s(A_m)\ge\lfloor\delta(a_m)\rfloor+3$ pro $m\ge5$.** Věta 3 (c): $\delta(a_m)<3{,}142+E(m-1)$, $E$ je celé, takže
$\lfloor\delta(a_m)\rfloor\le3+E(m-1)$. Stačí $2m\ge6+E(m-1)$. Pro $m=5$: $10\ge8$; obecně $E(m-1)\le2\log_2(m-1)\le2m-6$ pro
$m\ge5$ (rovnost v $m=5$ jen v hrubém odhadu, skutečně $E(4)=2$). **Platí pro všechna $m\ge5$**, nejen $m\ge6$ jako v T0040
Důsledku 4 (tam je $m\ge6$ kvůli hrubé konstantě 6,15; není to chyba, jen zbytečně silný předpoklad).

**P8. $D_m$.** Věta 1 dává $\delta_{st}(N_m)<\delta(a_m)+2<5{,}142+E(m-1)=D_m$. $D_m\ge5{,}142>e$, takže Důsledek 3 je použitelný.
$D_m\to\infty$, protože $E(m-1)\ge\lfloor\log_2(m-1)\rfloor$.

## (S1) — platí (relativně k závislostem)

Nechť $a$ je prvočíslo, $a\equiv-1\pmod{3^h}$, $h\ge1$, $A=(a+1)/3^h$, $s(A)\ge\lfloor\delta(a)\rfloor+3$.

1. *Podmínka ($*$) Věty 1.* Podle P4 a P5: $\Delta(a)+2\le\lfloor\delta(a)\rfloor+2<s(A)=\min(s(A),\gamma(a))$. Věta 1 nepožaduje
   $3\nmid A$ (v kroku (ii) se používá jen $s(3^jA)=s(A)$ a $x_j\le(a+1)/3<a$), takže (S1) platí i tehdy, když $a\equiv-1$
   modulo vyšší mocninou 3. Případ $a=2$ je prázdný ($h=1$, $A=1$, $s(A)=1<3$), $a=3$ podmínku $a\equiv-1\pmod3$ nesplňuje.
2. *Věta 1* dává pro dost velká $k$ číslo $N_k=a3^k+A\ge a\ge5$ (tedy $N_k\ne1$) s $K(N_k)\ge h$ a $\delta_{st}(N_k)<\delta(a)+2$.
   Proto $N_k$ leží v množině z definice $K_{\max}(\delta(a)+2)$ a $h\le K(N_k)\le K_{\max}(\delta(a)+2)$.
3. *Důsledek 3 (b')* s $d=\delta(a)+2\ge2>e$ dává $K_{\max}(d)\le F(d)$.

Závěr: **(S1) platí**, `PROVEN` relativně k: afinní rekurenci (Věta A, kvalitativně, Lean `column`), T0030 Lemmatu 4
(Lean `Path.gap_lower`) a T0048 Důsledku 3 (b'), který stojí na AZ2012 Thm 1.6 (`LITERATURE`, přes $t\le d/e$) a na T0048 Větě 2
(relativně k T0047 Větě 1). Nic z toho nepoužívá prvočíselnost $a_m$ ani H-0014, takže kruh tu není.

Poznámky:
- (S1) je formulováno s přesnou hodnotou $C(a)$ (v $\delta(a)$). Prakticky známe jen horní mez $U\ge C(a)$; pak je podmínka
  $s(A)\ge\lfloor U-3\log_3a\rfloor+3$ silnější a závěr zní $h\le K_{\max}(U-3\log_3a+2)$. Obě verze jsou v pořádku.
- Konečnost $K_{\max}$ a $F$: Důsledek 3 (c) a R-0358. Bez nich by (S1) bylo pravdivé, ale prázdné.

## (S3) — platí, a je to jen obměna T0040 Důsledku 4

Předpoklad: $K_{\max}(d)\le A_02^{\beta d}d^k$ pro všechna dost velká $d$ (konstantu značím $A_0$, aby se nepletla s $A_m$).
Bez újmy $\beta\ge0$, $k\ge0$ (zvětšení exponentů předpoklad oslabí), takže $g(d)=A_02^{\beta d}d^k$ je pro velká $d$ rostoucí.

- Pro prvočíslo $a_m$, $m\ge5$: P7 a (S1) dávají $3m-1\le K_{\max}(\delta(a_m)+2)\le K_{\max}(D_m)$ (P3 nebo přímo $\delta_{st}(N_m)<D_m$).
- $D_m\le5{,}142+2\log_2(m-1)$ (P6), tedy pro velká $m$:
  $3m-1\le g(D_m)\le A_02^{5{,}142\beta}(m-1)^{2\beta}(5{,}142+2\log_2(m-1))^k$.
- Pro $\beta<1/2$ je pravá strana $o(m)$, takže nerovnost selže pro všechna dost velká $m$. **Prvočísel $a_m$ je konečně mnoho.**
- Pro $m=2^j+1$: $E(2^j)=j$, $D_m=5{,}142+j$, $3\cdot2^j+2\le A_02^{5{,}142\beta}2^{\beta j}(5{,}142+j)^k=o(2^j)$ pro $\beta<1$.
  **Prvočísel $a_{2^j+1}$ je konečně mnoho.** (Podmínka $m\ge5$ znamená $j\ge2$.)

Status: `PROVEN` relativně k Větě 1 a Větě 3 z T0040 (tj. k afinní rekurenci a T0030 Lemmatu 4). Důsledek 3 z T0048 tu **není
potřeba**. Obsahově je první část přesně obměna (kontrapozice) T0040 Důsledku 4 / R-0366: „H-0014 ⇒ $K>3\cdot2^{(\delta_{st}-5{,}15)/2}$
podél posloupnosti“ je totéž jako „$K_{\max}(d)=O(2^{\beta d}d^k)$ s $\beta<1/2$ ⇒ ¬H-0014“. Druhá část je kontrapozice poznámky
T0040/T0048 „pro $m-1=2^t$ by se shodoval i základ 2“.

## (S2) — platí; plyne z (S3) a Důsledku 3 (b')

Je-li $W_{\mathrm{neg}}(d)\le A_02^{\beta d}d^k$ pro velká $d$ ($\beta,k\ge0$ bez újmy), pak
$F(d)\le(d/e)(A_02^{\beta d}d^k+3{,}4d+10{,}64)\le A_12^{\beta d}d^{k+1}+O(d^2)$, tedy $K_{\max}(d)\le A_22^{\beta d}d^{\max(k+1,2)}$
pro velká $d$. To je předpoklad (S3) se stejným $\beta$. Obě části (S2) tedy plynou z (S3).

Status: `PROVEN` relativně k závislostem (S1). Obsahově je první část (S2) **kontrapozice druhé odrážky T0048 Důsledku 4**
(„za H-0014 je $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$ podél posloupnosti“). Druhá část je její zpřesnění pro řídkou
podposloupnost $m-1=2^j$ (báze 2), které T0048 v bodě „Co zůstává otevřené 1“ zmiňuje slovně.

## Objekce a rizika pro fázi 2

1. **Novost.** (S2) i (S3) jsou kontrapozice už zapsaných podmíněných tvrzení (R-0366, T0048 Důsledek 4). Nový je nanejvýš
   explicitní tvar (S1) jako „bariéra“: horní mez pro $W_{\mathrm{neg}}$ ⇒ dolní mez pro $\delta$ levných prvočísel
   $\equiv-1\pmod{3^h}$ s velkým $s(A)$. Formulace typu „kvalitativně nové“ by byla přehnaná; „přeformulování / spojení“ je přesné.
2. **Žádný nepodmíněný důsledek.** Se známou mezí $W_{\mathrm{neg}}(d)<2^{d-0{,}93}P(d)$ (β = 1) dává (S1) pro $a_m$ jen
   $3m-1\le F(D_m)\approx(D_m/e)\,2^{D_m-0{,}93}P(D_m)$, a $2^{D_m}\ge2^{5{,}14}(m-1)$, takže žádný spor ani pro $m-1=2^j$
   (tam $F\approx 2^{j+4{,}2}\mathrm{poly}(j)\gg3\cdot2^j$). Bariéra je tedy čistě podmíněná.
3. **Mezera v bázích.** Pro $\beta\in[1/2,1)$ (S2) o obecném $m$ nic neříká; konečnost platí jen pro podposloupnost $m-1=2^j$.
   H-0014 (nekonečně mnoho prvočísel mezi všemi $a_m$) je tedy slučitelné s každou mezí $W_{\mathrm{neg}}$ s $\beta\ge1/2$.
   Jestli README tvrdí něco jako „každé zlepšení báze 2 vyvrací H-0014“, je to chyba: zlepšení na $\beta<1$ vylučuje jen
   nekonečnost v podposloupnosti $2^j+1$.
4. **Heuristika vs. tvrzení.** Že prvočísel $a_{2^j+1}$ je heuristicky konečně mnoho (T0048), znamená, že druhá část (S2) by
   byla heuristicky „pravdivá, ale prázdná“: její závěr se čeká tak jako tak, takže nic netestuje. Naopak první část má
   heuristicky nepravdivý závěr (H-0014 heuristicky platí), takže heuristika předpovídá $\beta\ge1/2$ pro $W_{\mathrm{neg}}$
   i $K_{\max}$, podél posloupnosti.
5. **Kruhovost.** Nevidím. Věta 1 stojí na Větě A, jejíž případ $b=0$ používá Lemma 2.2′ (zdroj horní meze R-0358), ale
   (S1)–(S3) používají R-0358 nanejvýš pro konečnost $K_{\max}$, ne jako předpoklad o $W_{\mathrm{neg}}$.
6. **Hypotézy závislostí.** $m\ge5$ (Věta 3 (c); P7 ukazuje, že podmínka na $s(A_m)$ platí už od $m=5$), $d\ge e$
   (Důsledek 3; zde $d\ge2$), $n\ne1$ ($N_k\ge a\ge5$). Všechny splněny.
7. **Konstanty.** $\delta(a_m)<3{,}142+E(m-1)$ (Věta 3 (c), $m\ge5$), $D_m=5{,}142+E(m-1)$, $E(m-1)\le2\log_2(m-1)$ — všechny sedí.
   Zaokrouhlení 5,15 v T0040 Důsledku 4 je horní zaokrouhlení 5,142, v pořádku.
