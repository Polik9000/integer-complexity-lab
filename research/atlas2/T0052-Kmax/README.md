# T0052 · $K_{\max}(D)$: polynomiální, nebo exponenciální? Bariéra pro polynomiální horní mez

Zadání `…/loop/tasks/T0052.md` (recenzent): sevřít $D^3/54\lesssim K_{\max}(D)\le2^{D+O(\log D)}$.
1. Horní mez $W_{\mathrm{neg}}(d)\le\mathrm{poly}(d)$ by dala $K_{\max}=\mathrm{poly}(D)$.
2. Nebo superpolynomiální konstrukce z $r$ seedů.
3. Předregistrovat odhad růstu $W_{\mathrm{neg}}$ na datech; oponentura v novém kontextu.

**Značení** (T0040, T0048):
- $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $\delta_{st}(n)=C_*(n)-3\log_3n$;
- $K(n)$ je první index minima, $K_{\max}(D)=\sup\{K(n):n\ne1,\ \delta_{st}(n)\le D\}$;
- $s$ je trojkový ciferný součet a $E(n)=\lfloor\log_2n\rfloor+\mathrm{popcount}(n)-1$;
- $W_{\mathrm{neg}}(d)=\sup\{K'-\mathrm{len}_3c:\ H\ge2,\ 1\le c<3^{K'},\ \delta(H3^{K'}-c)<\min(\delta_{st}(H),d)-0{,}93\}$;
- $e=\delta(2)=2-3\log_32\approx0{,}107$;
- $F(d):=\frac de\max\bigl(W_{\mathrm{neg}}(d)+1{,}06d+2{,}64,\ 2{,}34d+8\bigr)$, takže $K_{\max}(d)\le F(d)$ pro $d\ge e$ (T0048 Důsledek 3 (b′), R-0382).

## Oprava zadání

- Zadání tvrdí, že $K_{\max}$ je s $W_{\mathrm{neg}}$ „polynomiálně ekvivalentní“. Dokázaný je jen jeden směr, $K_{\max}\le F$. Oponentura
  T0048 to opravila (R-0382). Bod 1 tedy platí tak, jak je napsaný. Superpolynomiální $W_{\mathrm{neg}}$ by ale superpolynomiální
  $K_{\max}$ nedalo.
- Bod 2 „podmíněně H-0014“ je už hotový. R-0366 dává $K_{\max}(D)>3\cdot2^{(D-5{,}15)/2}$ a T0048 Důsledek 4 dává
  $W_{\mathrm{neg}}(d)\ge2^{d/2-O(\log d)}$, obojí podél posloupnosti a za H-0014. Smysl má jen nepodmíněná verze, a to je program
  T0049-self (hlavy z $r$ seedů).

## Verdikt

**Outcome B.** Ani bod 1, ani nepodmíněný bod 2 nedokazujeme. Místo toho ukazujeme, proč bod 1 bez teorie čísel nepůjde.
1. **Tvrzení 1 (bariéra; `PROVEN` relativně k T0040 Větě 1 a T0048 Důsledku 3).** Každé prvočíslo $a\equiv-1\pmod{3^h}$
   se $s\bigl((a+1)/3^h\bigr)\ge\lfloor\delta(a)\rfloor+3$ splňuje $h\le F(\delta(a)+2)$. Speciálně:
   - (a) Platí-li $W_{\mathrm{neg}}(d)\le A\,2^{\beta d}d^k$ s $\beta<1/2$ pro všechna velká $d$, je $a_m$ (R-0366) prvočíslo jen pro
     konečně mnoho $m$. To platí i pro každou polynomiální mez.
   - (b) Platí-li taková mez s $\beta<1$, je jen konečně mnoho prvočísel $a_{2^j+1}$.
   - Totéž platí s $K_{\max}$ místo $W_{\mathrm{neg}}$. To je obměna R-0366, rozšířená z polynomu na $2^{\beta D}$.
2. **Heuristika (ne tvrzení) a výpočet (`OBSERVATION`).** Bateman–Hornův odhad počtu prvočísel mezi $a_m$:
   - konstanta $\kappa\approx2{,}62$ z lokálních hustot pro prvočísla $\ell\le10^4$;
   - pro $5\le m\le1400$ čeká $3{,}4$ prvočísla, nalezeno je 5;
   - počet roste jako $\approx0{,}60\ln M$, tedy do nekonečna;
   - pro řídkou podposloupnost $m=2^j+1$ čeká celkem jen $0{,}26$.

   Bod 1 zadání tedy odporuje standardní heuristice. Jeho důkaz by musel ukázat, že všechna velká $a_m$ jsou složená. Takovou metodu
   pro řídké exponenciální posloupnosti neznáme (názor). Pro $1/2\le\beta<1$ je bariéra (b) heuristicky prázdná.
3. **Předregistrovaný test (`OBSERVATION`, `PREREG.md`).** Hlavy $729\le H<6561$, 5 553 684 bodů:
   - **P1 platí:** ve vedlejším režimu ($W\ge\mathrm{len}_3H+\mathrm{len}_3c+2$, 16 412 bodů) není žádný kandidát;
   - **P2 neplatí:** 8 stabilních kandidátů má $W\ge6$, nejdelší $W=7$ ($H=6029$, $K=9$, $c=7$, $\delta(Z)=4{,}23$);
   - **P3′ platí:** $W\le3(\delta(Z)+0{,}93)-4$ u všech 6 688 kandidátů. Původní P3 už porušoval trénink; opraveno dodatkem před testem.

   Délky bloků tedy v datech rostou s hlavou ($W^{obs}_{\mathrm{neg}}$: 4 v tréninku, 7 v testu, $d\lesssim5{,}3$). Polynom od
   exponenciály test neodliší, jak předregistrace předem uvedla.
4. **Struktura kandidátů (`OBSERVATION`, `gaps.txt`).** U všech 7 031 kandidátů ($H<6561$) platí
   $C(Z)-C^{obs}_*(H)-3K\in\{-1,-2,-3\}$:
   - $-1$ u 98,7 %;
   - $-2$ jen při $C(c)\ge2$;
   - $-3$ jen jednou, při $C(c)=14$.

   Shoduje se to s mezí $C(Z)\ge C_*(H)+3K-C(c)$ z T0050 Lemmatu 3: záporné sdílení v tabulce je vždy jen o jednu až dvě jedničky.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: některá čísla se zlevní, když je vynásobíme trojkou. $K$ říká, kolik trojek je potřeba, než se cena ustálí, a
$D$ měří, jak drahé číslo je. Víme, že $K$ roste nejméně jako $D^3$ a nejvýš jako $2^D$. Rozhodnout mezi polynomem a exponenciálou
je čistá otázka. Ukazujeme, že polynomiální horní mez nejde dokázat bez věty o prvočíslech. Musela by totiž vyloučit, že mezi čísly
$a_m$ (řada konkrétních obřích čísel) je nekonečně mnoho prvočísel, a to podle běžné heuristiky neplatí.

Kvalitativně nové proti R-0366 a T0048:
- bariéra platí pro *každé* prvočíslo s dlouhou koncovou řadou trojkových dvojek a levným zápisem (T0040 Věta 1), nejen pro $a_m$;
- přenáší se na $W_{\mathrm{neg}}$, tedy na bod 1 zadání;
- v exponentu je kvantitativní: báze pod $\sqrt2$ vyžaduje teorii čísel, kdežto mezi $\sqrt2$ a $2$ bariéra z $a_m$ heuristicky nepůsobí.

V přečtených zdrojích jsme takovou bariéru nenašli. Novost netvrdíme.

## Tvrzení 1 a důkaz

**Tvrzení 1.** Nechť $a\ge2$ je prvočíslo, $h\ge1$, $a\equiv-1\pmod{3^h}$, $A=(a+1)/3^h$ a $s(A)\ge\lfloor\delta(a)\rfloor+3$. Pak
$$h\ \le\ K_{\max}(\delta(a)+2)\ \le\ F(\delta(a)+2).$$

*Důkaz.*
- T0040 Věta 1 s $U=C(a)$ (`PROVEN` relativně k afinní rekurenci, Věta A, a T0030 Lemmatu 4): pro prvočíselné $a$ je $\gamma(a)=\infty$.
  Podmínka $(*)$ zní $\Delta(a)+2<s(A)$ a plyne z $\Delta(a)\le C(a)-3\log_3a=\delta(a)$ a z $s(A)\ge\lfloor\delta(a)\rfloor+3>\delta(a)+2$.
  Pro dost velká $k$ má tedy $N_k=a3^k+A$ hodnoty $K(N_k)\ge h$ a $\delta_{st}(N_k)<\delta(a)+2$.
- Z definice je $K_{\max}(\delta(a)+2)\ge K(N_k)\ge h$.
- Protože $\delta(a)+2\ge2>e$, dává T0048 Důsledek 3 (b′) $K_{\max}(\delta(a)+2)\le F(\delta(a)+2)$. ∎

**Důsledek (a).** R-0366 (`PROVEN` relativně k téže rekurenci; podmínka $(*)$ je ověřena v T0040 Větě 3): pro $m\ge5$ s
prvočíselným $a_m$ je $h=3m-1$ a $\delta(a_m)<3{,}142+E(m-1)$. Odtud pro $D_m:=5{,}142+E(m-1)$ (funkce $F$ je neklesající, protože
$W_{\mathrm{neg}}$ je neklesající)
$$3m-1\ \le\ F(D_m)=\frac{D_m}e\max\bigl(W_{\mathrm{neg}}(D_m)+1{,}06D_m+2{,}64,\ 2{,}34D_m+8\bigr).$$
Z $E(m-1)\le2\log_2(m-1)$ plyne $D_m\le5{,}15+2\log_2m$. Mez $W_{\mathrm{neg}}(d)\le A2^{\beta d}d^k$ dává
$F(D_m)=O\bigl(m^{2\beta}(\log m)^{k+1}\bigr)$. Pro $\beta<1/2$ je to $o(m)$, takže nerovnost selže pro všechna velká $m$ a
$a_m$ tam musí být složené. ∎

**Důsledek (b).** Pro $m=2^j+1$ je $E(m-1)=j$, tedy $D_m=5{,}142+\log_2(m-1)$ a $F(D_m)=O(m^\beta(\log m)^{k+1})$. Pro $\beta<1$
je to $o(m)$. ∎

**Obecný tvar.** $W_{\mathrm{neg}}\le\mathrm{poly}$ by znamenalo, že pro nějaký polynom $Q$ neexistuje prvočíslo
$a\equiv-1\pmod{3^h}$ s $h>Q(\delta(a))$ a $s((a+1)/3^h)\ge\lfloor\delta(a)\rfloor+3$. Šlo by o větu typu „levná čísla s dlouhým
koncem dvojek jsou skoro vždy složená“.

*Co Tvrzení 1 neříká.* Neříká, že bod 1 neplatí. Říká jen, že z něj plyne výrok o prvočíslech, který neumíme dokázat a který
heuristika považuje za nepravdivý. Kdyby H-0014 neplatilo, bariéra (a) by zmizela.

## Heuristika (výpočet `OBSERVATION`, závěr bez štítku)

`heur.py`: pro každé prvočíslo $\ell\le L$ podíl $\rho_\ell$ zbytků $m\bmod\mathrm{ord}_\ell(3)$ s $a_m\not\equiv0\pmod\ell$, a
$\kappa=\prod_\ell\rho_\ell/(1-1/\ell)$. Pro $\ell=2$ je $a_m$ liché a pro $\ell=3$ je $a_m\equiv-1$.

| $L$ | $\kappa$ | čekáno $m\le1400$ | čekáno $m\le10^4$ | čekáno $m\le10^6$ | čekáno $m=2^j+1$ |
|---|---|---|---|---|---|
| $10^3$ | 2,692 | 3,53 | 4,73 | 7,55 | 0,267 |
| $10^4$ | 2,620 | 3,43 | 4,61 | 7,35 | 0,260 |

Nalezeno 5 prvočísel pro $m\le1400$ ($m=5,7,18,155,295$; R-0366). To je s odhadem v souladu. Heuristika předpokládá nezávislost
lokálních podmínek a je to jen heuristika.

## Data (předregistrovaný test)

`negshare.py` počítá kandidáty $Z=H3^K-c$ s $\delta(Z)<\delta^{obs}_{st}(H)-0{,}93$, kde $\delta^{obs}_{st}$ je pozorované minimum
v tabulce EXP-0011 ($\le4\cdot10^9$). Protože $\delta^{obs}_{st}\ge\delta_{st}$, je kandidát jen kandidát. Kontrola stability (minimum
aspoň 3 posuny před hranou) prošla u všech 6 688 testovacích kandidátů.

| $d$ | 2 | 2,5 | 3 | 3,5 | 4 | 4,5 | 5 | 6 |
|---|---|---|---|---|---|---|---|---|
| $W^{obs}_{\mathrm{neg}}(d)$, trénink $H<729$ | 0 | 1 | 4 | 4 | 4 | 4 | 4 | 4 |
| $W^{obs}_{\mathrm{neg}}(d)$, test $729\le H<6561$ | – | 0 | 2 | 3 | 4 | 6 | 6 | 7 |

Nejdelší bloky v testu:
- $W=7$: $(6029,9,7)$;
- $W=6$: $(2087,8,7)$, $(3023,7,1)$, $(4703,8,8)$, $(4703,10,80)$, $(5939,7,1)$, $(6299,9,17)$, $(6463,10,29)$.

Žádný kandidát neleží ve vedlejším režimu a žádný u hrany tabulky ($c=1$). Ve vedlejším režimu tedy (Q⁻) z T0047 v tomto okně
platí i pro kandidátní hlavy.

**Co data nemohou ukázat.** Rozsah je $d\lesssim5{,}3$ a $W\le7$, kdežto nepodmíněná dolní mez $W_{\mathrm{neg}}\gtrsim d^2/504$
začíná až od $d\ge1190$. Test neodliší polynom od exponenciály.

## Rozbor: co zbývá z otázky „polynom, nebo exponenciála“

- **Horní strana.** Mez s bází pod $\sqrt2$ (pro $K_{\max}$ i $W_{\mathrm{neg}}$) vyžaduje větu o prvočíslech (Tvrzení 1).
  Mez s bází mezi $\sqrt2$ a $2$ bariéra (a) nevylučuje, a (b) jen heuristicky prázdnou podposloupností. Báze 2 stojí na Větě W, která
  je ostrá (T0031).
- **Dolní strana.** Nepodmíněně $D^3/54$ (T0046). Jediná známá cesta k nepodmíněné superpolynomiální mezi je program $r$ seedů
  (T0049-self). Uspěje-li pro všechna $r$ s $K\ge c_rD^{r+1}$, je $K_{\max}$ superpolynomiální bez hypotéz a bod 1 zadání neplatí.
- Otázku „polynom, nebo exponenciála“ tedy bez teorie čísel může rozhodnout jen dolní strana (T0049-self), a to ve směru „ne polynom“.

## Jak reprodukovat

Tabulka EXP-0011 (`cost.bin`, $4\cdot10^9$ bajtů, uint8; jak ji vytvořit, viz `experiments/EXP-0011-*`).
```
python3 negshare.py <cost.bin> 2 729       > train_negshare.txt   # 0,3 s
python3 negshare.py <cost.bin> 729 6561    > test_negshare.txt    # 5,5 s (test_negshare.time)
python3 gaps.py <cost.bin> 2 6561          > gaps.txt             # 2,6 s
python3 heur.py 1000; python3 heur.py 10000 > heur.txt            # 5,4 s, bez tabulky
python3 un.py <cost.bin>                   > un.txt               # < 1 s
```
SHA-256:
- `train_negshare.txt` 752928f3…40ce
- `test_negshare.txt` b0b207c3…3e54
- `gaps.txt` d469223d…b186
- `heur.txt` 769dc919…61a5

Pořadí commitů: PREREG 97ffc2b, dodatek 1218020, teprve potom test.

Prostředí: Linux x86-64, Python 3, numpy, jedno jádro. Celkem pod 1 CPU-min.

## Co ověřeno a co ne

- Tvrzení 1 je skládání dvou `PROVEN` výsledků (T0040 Věta 1, T0048 Důsledek 3). Obě stojí na afinní rekurenci (Věta A, R-0308)
  a T0040 Věta 1 i na T0030 Lemmatu 4. Kontrolu dělá jen AI (ruční důkaz, viz oponentura). Lean ne.
- Heuristika je heuristika. Čísla $\kappa$ a očekávané počty jsou výpočet, jedna implementace.
- Data: jedna implementace, $\delta_{st}$ jen pozorovaná, kandidáti nejsou dokázané uzly záporného sdílení.
- **Neověřeno:** že žádná metoda neumí složenost všech velkých $a_m$ (to je názor), a novost.

## Návrh dalšího kroku

1. **T0049-self (hlavy z $r$ seedů)** je jediná cesta, která bez teorie čísel rozhodne „ne polynom“. Překážkou jsou vnitřní vícečlenné
   běhy (typ '2|3|1'). Doporučuji pokračovat tam, ne v bodě 1.
2. **Báze mezi $\sqrt2$ a $2$ za heuristik.** Báze rodiny $a_m$ je $2^{1/\lambda}$, kde $\lambda$ je režie
   $C(u_n)-3(n-1)\approx\lambda\log_2n$ pro $u_n=(3^n-1)/2$.
   - Binární metoda dává $E(n)$, tedy $\lambda\le2$, typicky $1{,}5$.
   - V tabulce je $C(u_n)=3(n-1)+E(n)$ pro $2\le n\le20$ kromě $n=15$ (47 místo 48, $u_{15}=u_5\cdot(3^{10}+3^5+1)$; `un.txt`).
   - Menší $\lambda$ pro hustou množinu $n$ by za Bateman–Horna zvedla podmíněnou bázi směrem ke 2. Je to otázka o „řetězcích“ pro $u_n$.
3. Bod 1 zadání odkládám: bariéra (Tvrzení 1), ne jen chybějící metoda.

## Oponentura

Viz `red-team/` (nezávislá kontrola AI v novém kontextu, stejný model).
