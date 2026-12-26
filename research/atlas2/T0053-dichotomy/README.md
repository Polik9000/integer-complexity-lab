# T0053 · Podmínka (ii) bez omezeného $\Delta$: dichotomie a prvočíselné hlavy

Zadání `…/loop/tasks/T0053.md` (recenzent): cesta k $\#U(X)\ge X^c$ potřebuje vedle prahu (Q) i podmínku (ii), tedy
polynomiální podíl členů blokové rodiny s omezeným $\Delta(a)$ a s podmínkou z Důsledku 2 v T0039.
1. Horní mez $\Delta(a)\le B$ pro většinu členů.
2. Stačí podíl $\ge X^{-\varepsilon}$.
3. Předregistrovaný test na nových členech dřív, než se dokazuje; oponentura v novém kontextu.

**Značení** (T0039, T0041, T0047):
- $C=\|\cdot\|$, $\delta(n)=C(n)-3\log_3n$, $C_*(n)=\min_{j\ge0}(C(3^jn)-3j)$, $\Delta(n)=C(n)-C_*(n)\ge0$;
- $U$ je množina nestabilních čísel ($K(n)\ge1$) a $\#U(X)=|U\cap[1,X]|$;
- $s$ je trojkový ciferný součet, $\ell=\ell_a$ splňuje $3^\ell\le a<3^{\ell+1}$, pro $a\equiv2\pmod3$ je $b=(a+1)/3$;
- $\mu(a)$, $\gamma(a)$ a $F(a,b)$ jsou jako v T0039 Větě 1;
- (Q)$(a;t,T)$ je jako v T0047 a $\psi(d)=1+\log_2\bigl((d+2)^2(14{,}5+2{,}53\log_2(d+2))\bigr)$ (Věta W, R-0356);
- $T_0:=2^{3+2\psi(2)}\approx2^{21{,}6}$.

## Oprava zadání

- **Bod 1 není potřeba.** Člen s $\Delta(a)\ge1$ je sám nestabilní číslo (Lemma D). Omezené $\Delta$ proto stačí vyžadovat jen
  od členů s $\Delta(a)=0$, a tam platí triviálně. Podmínka „$\Delta(a)\le c_0$“ z T0041 Důsledku 7 a T0050 Tvrzení 2 z cesty
  k $X^c$ úplně vypadává (Věta 1).
- **Bod 1 v původním znění je mimo dosah dnešních metod.** Horní mez $\Delta(a)\le B$ je dolní mez $C_*(a)\ge C(a)-B$, tedy
  úloha typu (L1\*) (T0039 Tvrzení 3). Předregistrovaný test navíc ukazuje, že na nových členech je $\Delta(a)\ge3$
  (certifikováno výrazy). „$\Delta\le2$ pro všechny členy“ tedy neplatí. Že maximum certifikovaného poklesu s $\ell$ roste, je jen
  `OBSERVATION`.
- Rodinu není nutné brát blokovou. S prvočíselnými hlavami odpadá i aritmetická část podmínky (ii) ($\mu=\gamma=\infty$) a počet
  hlav dává věta o prvočíslech v aritmetických posloupnostech místo síta.

## Verdikt

**Outcome A pro účel úkolu, hraniční.** Díru (ii) na cestě k $X^c$ jsme obešli, nedokázali. Výhrady (z oponentury):
- **Obejití, ne důkaz.** Bod 1 zadání (omezené $\Delta$ pro většinu členů) zůstává nedokázaný. Ukazujeme jen, že na cestě
  k $X^c$ není potřeba. Argument je elementární (dichotomie) a podmíněný výsledek se tím nepodmíněným nestává.
- **Co zbývá.** Cesta k $\#U(X)\ge X^c$ stojí jen na hypotéze $(\mathrm Q_{\mathrm{lin}})$: (Q) s lineárním prahem pro
  *polynomiální podíl* prvočíselných hlav $\mathcal P_\ell$, přičemž nestabilní prvočísla se počítají přímo (Důsledek 2).
  Dál je relativní k Větě W (`LITERATURE`, Altman 2015) a k papírovým důkazům T0041 Věty 4 a T0047 Vět 1 a 6′.
- **(Q) je stará překážka.** Je to přesně ta překážka, kvůli které T0047 doporučil cestu opustit (T0041, T0047, T0050).
  Pro obecná prvočísla jde navíc o *husté* hlavy ($s(a)\approx\ell$, $\delta(a)$ lineární v $\ell$). U těch T0041 a R-0371
  viděly sdílení, takže $(\mathrm Q_{\mathrm{lin}})$ pro prvočísla není zjevně slabší než (Q) pro řídké hlavy rodiny.
- **Bloková rodina.** Pro ni (ii) neodpadá úplně: zbývá podíl členů s $\mu\ge2$, a ten dokázaný není (Důsledek 3).

Bez těchto výhrad by šlo o Outcome B.

1. **Lemma D (dichotomie, `PROVEN`, triviální).** Pro každé $n\ge1$ platí: buď $n\in U$, nebo $\Delta(n)=0$. V Leanu je to
   přímo definice `Unstable n := 0 < n ∧ star n < C n`.
2. **Věta 1 (počet bez podmínky na $\Delta$).** `PROVEN` relativně k T0047 Větě 6′ a T0039 Větě 1 (R-0363). Lean verze T0039
   Věty 1 (`F_mu_lower`, R-0367) kryje jen $\gamma\ge1$; případ $\mu\ge2$, $\gamma=0$ je jen papírový.
   - Nechť $\mathcal A$ je konečná množina čísel $a\equiv2\pmod3$, $\ell_a\ge4$, a ke každému $a$ je dáno $k_a$.
   - Předpokládejme, že každé *stabilní* $a\in\mathcal A$ splňuje:
     - $s(b)\ge3$;
     - $\mu(a)+\gamma(a)\ge2$;
     - (Q)$(a;2,T_a)$ s $T_a\ge T_0$;
     - $k_a\ge5\ell_a+7+\lceil2(\delta(a)+2)/3\rceil+T_a$.
   - Pak všechna nestabilní $a\in\mathcal A$ a všechna čísla $N_a=a3^{k_a}+b$ pro stabilní $a\in\mathcal A$ jsou nestabilní.
     Čísla $N_a$ jsou navzájem různá a nestabilních čísel do $\max(\max\mathcal A,\max_a N_a)$ je aspoň $|\mathcal A|/2$.
3. **Důsledek 2 (prvočíselné hlavy).** `PROVEN` relativně k Větě 1 (pro prvočísla stačí místo T0039 Věty 1 rovnost
   $F(a,b)=C_*(a)+s(b)$, R-0338, Lean `F_prime`) a k explicitní verzi věty o prvočíslech v aritmetických posloupnostech
   (`LITERATURE`: Bennett, Martin, O'Bryant, Rechnitzer, Illinois J. Math. 62 (2018), arXiv:1802.00085, abstrakt; viz
   `BIBLIOGRAPHY.md`, BMOR2018).
   - $\mathcal P_\ell$ je množina prvočísel $a\equiv2\pmod3$ v $[3^\ell,3^{\ell+1})$ se $s(b)\ge3$.
   - Hypotéza $(\mathrm Q_{\mathrm{lin}})$: existují $A_1,B_1$ a polynom $q$ takové, že pro všechna velká $\ell$ je aspoň $|\mathcal P_\ell|/q(\ell)$
     prvočísel z $\mathcal P_\ell$ nestabilních, nebo splňuje (Q)$(a;2,A_1\ell+B_1)$.
   - Za $(\mathrm Q_{\mathrm{lin}})$ je $\#U(X)\ge X^c$ pro každé $c<1/(22/3+A_1)$ a všechna velká $X$.
   - S prahem $A_1\ell^e+B_1$ místo lineárního je $\#U(X)\ge\exp(c(\log X)^{1/e})$.
   - Podmínka (ii) i omezené $\Delta$ tu odpadají úplně.
4. **Důsledek 3 (bloková rodina).** `PROVEN` relativně k T0047 Větě 6′, T0039 Větě 1 a `l1star_count_sub` (R-0364,
   `FORMALLY VERIFIED`). Počítací část (dichotomie nad `l1star_count_sub`) je `FORMALLY VERIFIED` jako `dichotomy_count_sub`
   (dodatek 25. 12., R-0389). T0041 Důsledek 7 a T0050 Tvrzení 2 platí s množinou `good` bez podmínky na $\Delta$: stabilní členy
   s $\mu(a)+\gamma(a)\ge2$ a (Q)$(a;2,\bar T)$. Nestabilní členy se počítají samy.
   - Kdyby (Q) platilo pro všechny (nebo skoro všechny) stabilní členy s $\mu\ge2$, stačil by polynomiální podíl členů
     s $\mu(a)\ge2$, tedy aritmetická podmínka ($\mu(a)\ge2$ právě když $\gcd(a,\prod_{m\le\ell}(3^m-1))=1$, T0039 Lemma 2b).
   - Dokázaná není ani ta: jde o síto s modulem rostoucím s $\ell$ a T0039 Tvrzení 4 je jen pro pevný modul.
5. **Předregistrovaný test (`PREREG.md`, nové členy `fama`, $\ell=18,19$).**
   - P1, P3 a P4 platí.
   - **P2 neplatí:** 6 členů má certifikovaný pokles $D(a)=3$ (`COMPUTATIONALLY VERIFIED`: $C(a)$ z tabulky, $C(3a)$ výrazem
     přijatým striktním parserem).
   - P5 platí pro $\ell=18$ a neplatí pro $\ell=19$. Důvod je pokrytí: u 62,5 % členů $\ell=19$ tabulka nedovolí ani $j=1$.
     V předregistraci jsme to špatně odhadli.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: chceme ukázat, že „nestabilních“ čísel (taková, která se po vynásobení trojkou zlevní) je hodně, aspoň
mocnina $X^c$ mezi čísly do $X$. Dosavadní plán vyráběl z každého vhodného čísla $a$ jedno velké nestabilní číslo. Chtěl ale,
aby se samo $a$ vynásobením trojkou zlevnilo jen málo, a to dokázat neumíme. Všimli jsme si, že to vůbec není potřeba. Když se
$a$ zlevní, je samo nestabilní, takže ho započítáme přímo. Když se nezlevní, plán funguje. Navíc lze místo uměle sestrojených
čísel brát prvočísla, kterých je dost a u kterých odpadá i druhá technická podmínka. Ze tří podmínek tak zbývá jedna. Je to ale ta nejtěžší, hypotéza (Q), na které tahle cesta uvízla už v dřívějších úkolech; nepodmíněný výsledek tedy zatím nemáme.

**Nové v repozitáři** (v přečtených zdrojích jsme tento argument nenašli; novost netvrdíme):
- dichotomie, která podmínku na $\Delta$ ruší (sama je triviální, v Leanu je to definice `Unstable`; nové je jen její použití
  na cestě k $X^c$, `grep` v `research/` jiné použití nenašel);
- převod cesty k $X^c$ na jedinou hypotézu $(\mathrm Q_{\mathrm{lin}})$ pro polynomiální podíl prvočíselných hlav, s explicitním exponentem;
- data o $\Delta$ na nových členech;
- pozorování, že porušení (Q) z T0050 se hromadí u nestabilních hlav (oddíl Data).

## Lemma D a Věta 1

**Lemma D.** $\Delta(n)\ge1\iff n\in U$.

*Důkaz.* $n\in U$ znamená, že $C(3^jn)<C(n)+3j$ pro nějaké $j\ge1$. To je ekvivalentní s $C_*(n)<C(n)$, protože pro $j=0$ je
$C(3^0n)-0=C(n)$. Hodnoty jsou celočíselné. ∎

**Lemma E ((L1\*) dává nestabilitu).** Je-li $a\equiv2\pmod3$, $b=(a+1)/3$ a $C(a3^k+b)\ge3k+C(a)+3$, je $N=a3^k+b\in U$.

*Důkaz.* $3N=a(3^{k+1}+1)+1$, tedy $C(3N)\le C(a)+C(3^{k+1})+C(1)+C(1)=C(a)+3k+5\le C(N)+2<C(N)+3$. ∎

Lemma E není nové: pro libovolné $a$ je to R-0350 (T0028), v Leanu `l1star_unstable` (pro členy rodiny). Uvádíme ho jen kvůli
úplnosti.

**Důkaz Věty 1.**
- Nestabilní $a\in\mathcal A$ leží v $U$ podle Lemmatu D.
- Stabilní $a$: $\Delta(a)=0$, tedy $t_0=\Delta(a)+2=2$ a $2^{t_0+2\psi(t_0)+1}=T_0\le T_a$. Ověříme předpoklady Věty 6′ (T0047):
  - (i′) je (Q)$(a;2,T_a)$;
  - (ii): podle T0039 Věty 1 je $F(a,b)\ge C_*(a)+\min(s(b),1+\mu(a)+\gamma(a))\ge C_*(a)+3=C_*(a)+\Delta(a)+3$;
  - (iii) je předpoklad na $k_a$;
  - rozsah: $1\le b<3^\ell$, protože $a\le3^{\ell+1}-2$ (pro $a=3^{\ell+1}-1$ je $b=3^\ell$ a $s(b)=1$).

  Věta 6′ dává $C(N_a)\ge3k_a+C(a)+3$ a Lemma E dává $N_a\in U$.
- *Různost.* V trojkové soustavě má $N_a$ číslice $a$ na pozicích $[k_a,k_a+\ell_a]$, nuly na $[\ell_a,k_a)$ a číslice $b<3^{\ell_a}$
  pod nimi.
  - Při $k_a=k_{a'}$ plyne z $N_a=N_{a'}$ a $b,b'<3^{k_a}$ rovnost $a=a'$.
  - Nechť $N_a=N_{a'}$ a $k_a>k_{a'}$. Obě čísla mají stejnou délku, takže $\ell_{a'}=\ell_a+k_a-k_{a'}>\ell_a$.
  - Nejnižší číslice $a'$ je $2$ (protože $a'\equiv2\pmod3$) a leží na pozici $k_{a'}$, protože $b'<3^{k_{a'}}$.
  - Přitom $\ell_a<\ell_{a'}<k_{a'}<k_a$, takže v $N_a$ je na pozici $k_{a'}$ nula. To je spor.

  Předpoklad „$k_a$ závisí jen na $\ell_a$“ tedy není potřeba. Nestabilní $a$ a čísla $N_{a'}$ se mohou překrývat, proto jen
  $\ge\max(|\mathcal A_U|,|\mathcal A_S|)\ge|\mathcal A|/2$, a to do $\max(\max\mathcal A,\max_aN_a)$. ∎

*Poznámky.*
- Podmínka na $\Delta$ z T0041 Důsledku 7 sloužila jen k tomu, aby byl práh $T(t_0)$ konstantní. U stabilních členů je
  $t_0=2$ vždy, u nestabilních práh nepotřebujeme.
- V Lemmatu E nejde použít levnější $C_*(a)$ místo $C(a)$. Horní odhad pro $3N$ vede přes $a$ samo, ne přes $3^ja$. Proto
  musí Věta 6′ dávat $C(N)\ge3k+C(a)+3$ s plným $C(a)$, a odtud se bere rezerva $t_0=\Delta(a)+2$.

## Důsledek 2: prvočíselné hlavy

Pro prvočíslo $a$ je $\mu(a)=\infty$ (z $a\mid3t-1$ plyne $t\ge b$) a $\gamma(a)=\infty$ (nemá dělitele $1<d<a$). Podmínka
$\mu+\gamma\ge2$ tedy platí vždy. Přímo: pro $a$ bez netriviálních dělitelů a $b<a$ je $F(a,b)=C_*(a)+s(b)$ (R-0338 (a), Lean
`F_prime`, `FORMALLY VERIFIED`), takže (ii) pro stabilní prvočíslo je *přesně* $s(b)\ge3$.

Pro prvočíselné $a$ mluví (Q) jen o jediné hlavě $H=a$. Pro stabilní $a$ je navíc $C(a3^K)=C(a)+3K$, takže (Q) zní celočíselně
(T0047 Tvrzení 3 (c)). Týká se rozkladů $xy$ s trojkově volnými částmi mimo $\{1,a\}$, v režimech délek z definice:
$$C(x)+C(y)\ge C(a3^K)+2\quad(a3^K-c=xy),\qquad C(x)+C(y)\ge C(a3^\beta)+3\quad(a3^\beta+L=xy).$$
Slovy: rozklad $xy$ čísla těsně pod $a3^K$ musí stát aspoň o 2 víc než $a3^K$, rozklad čísla těsně nad $a3^\beta$ aspoň o 3 víc.
Strana „nad“ je tedy přísnější.

*Důkaz Důsledku 2.*
- Položme $\bar T(\ell)=\max(A_1\ell+B_1,T_0)$ a $k(\ell)=5\ell+7+\lceil(4\ell+8)/3\rceil+\bar T(\ell)$.
  - Protože $\delta(a)\le s(a)\le2\ell+2$ (Horner), je $k(\ell)\ge5\ell+7+\lceil2(\delta(a)+2)/3\rceil+\bar T(\ell)$ pro každé $a\in\mathcal P_\ell$.
  - Protože (Q) je monotónní v $T$, plyne (Q)$(a;2,\bar T(\ell))$ z (Q)$(a;2,A_1\ell+B_1)$.
- Věta 1 pro množinu $\mathcal A_\ell\subseteq\mathcal P_\ell$ z hypotézy dává aspoň $|\mathcal P_\ell|/(2q(\ell))$ nestabilních čísel do
  $Y_\ell:=3^{\ell+2+k(\ell)}$ (je $N_a<3^{\ell+1+k}+3^\ell$).
- Počet hlav: podle BMOR2018 (abstrakt; $q=3$, $a=2$) je $|\theta(x;3,2)-x/2|<x/(160\ln x)$ pro $x\ge8\cdot10^9$.
  - Pro $\ell\ge21$ je proto $\theta(3^{\ell+1};3,2)-\theta(3^\ell;3,2)\ge3^\ell(1-0{,}002)$.
  - Každé prvočíslo přispívá nejvýš $(\ell+1)\ln3$, takže prvočísel $\equiv2\pmod3$ v $[3^\ell,3^{\ell+1})$ je aspoň $3^\ell/(2(\ell+1)\ln3)$.
  - Prvočísel se $s(b)\le2$ je $O(\ell^2)$, protože $b\le3^\ell$ je pak $3^i$, $2\cdot3^i$ nebo $3^i+3^j$.
  - Tedy $|\mathcal P_\ell|\ge3^\ell/(3(\ell+1)\ln3)$ pro velká $\ell$. Stačila by i slabší mez $3^\ell/\ell^{O(1)}$.
- Pro $Y_\ell\le X<Y_{\ell+1}$ je $\log_3X<\log_3Y_{\ell+1}=(22/3+A_1)\ell+O(1)$. Proto
  $\#U(X)\ge\#U(Y_\ell)\ge3^\ell/(6q(\ell)(\ell+1)\ln3)\ge X^{1/(22/3+A_1)}/(\log X)^{O(1)}$.
- S prahem $A_1\ell^e+B_1$ je $\log_3Y_\ell=\Theta(\ell^e)$ a vychází $\exp(c(\log X)^{1/e})$. ∎

*Číselná ilustrace (není tvrzení).* T0050 naměřil u prvočíselných hlav nejdelší porušení zhruba $4\delta(a)+O(1)\le8\ell+O(1)$.
Kdyby tento tvar platil s rezervou, bylo by $A_1\approx8$ a $c\approx1/15{,}3\approx0{,}065$. Data ale stejně dobře sedí na
$W^*\le2^{\delta}+O(1)$ (R-0384), a pak by práh lineární nebyl. U blokové rodiny vycházelo
$c\lesssim10^{-8}$, ale hlavně kvůli hrubému odhadu $P+\ell+1\le A(\ell+r)$ s $A\ge T_0$ v Leanu.

*Nepodmíněně nic nového.* T0050 Tvrzení 1 dává pro prvočíselné $a$ (Q) s prahem $2^{\delta(a)+O(\log\delta(a))}$. S dichotomií tedy každé
stabilní prvočíslo $a\equiv2\pmod3$ se $s(b)\ge3$ dává nestabilní $N_{a,k}$ pro všechna $k\ge O(\ell)+2^{\delta(a)+O(\log\delta(a))}$. Pro
počet by to chtělo mnoho prvočísel s malým $\delta$, a takový výsledek nemáme. Tvar $\exp(c(\log\log X)^2)$ (R-0351) vychází
jinou cestou.

## Důsledek 3: bloková rodina

`l1star_count_sub` (Lean) s množinou `good`$'$ = {$l\ge4$, $\Delta(a)=0$, $\mu(a)+\gamma(a)\ge2$, (Q)$(a;2,\bar T)$} dává $|\mathtt{good}'|$
nestabilních čísel do $X_n$. Nestabilních členů je $|U_n|$ a leží pod $3^{\ell+1}\le X_n$. Odtud
$\#U(X_n)\ge\tfrac12|\{\text{členy s }\mu+\gamma\ge2\text{ nestabilní nebo s (Q)}\}|$.
- Polynomiální podíl by stačil pro **aritmetickou** podmínku $\mu(a)\ge2$, ale jen pokud (Q) platí pro skoro všechny stabilní
  členy s $\mu\ge2$ (viz Verdikt, bod 4). Jinak je potřeba polynomiální podíl množiny $(\{\mu+\gamma\ge2\}\cap\{(\mathrm Q)\})\cup U$,
  a ta aritmetická není.
- Data: $\mu\ge2$ má 22,3 % všech nových členů `fama` ($\ell=18,19$). Sudé členy mají $\mu=1$ ($2\mid3^1-1$), takže mezi lichými
  členy je to 44,7 %. Bloková rodina T0039 (jiná populace, liché $n$) má 29–40 % (`OBSERVATION`).
- Důkaz podílu by znamenal síto modulo prvočísla s malým řádem trojky až do $3^\ell$ (T0039 Tvrzení 4 (c)), takže prvočíselná
  cesta (Důsledek 2) je jednodušší.
- **Lean (dodatek 25. 12.).** `dichotomy_count_sub` v `lean/IntegerComplexity/Atlas2/Dichotomy.lean` je `l1star_count_sub`
  s předpokladem „každý vybraný člen má nestabilní hlavu `fama es l`, nebo splňuje (L1*)“. Závěr: existuje seznam
  `lst` bez opakování, `|goodBlk| ≤ 2·|lst|` a každé číslo v `lst` je nestabilní a `≤ X`. Důkaz rozdělí výběr na dva
  filtry (`length_filter_split`). Stabilní hlavy jdou do `l1star_count_sub`; nestabilní hlavy jsou samy čísla `≤ X`
  (`fama < 3^(ℓ+1) ≤ X`) a jsou různé (`fama_inj`). `#print axioms`: `[propext, Classical.choice, Quot.sound]`, bez `sorry`
  a bez `native_decide`. Formalizována je jen počítací redukce. Odvození (L1*) pro stabilní hlavy z (Q) (T0047 Věta 6′,
  T0039 Věta 1) zůstává papírové.

## Data

**Předregistrovaný test** (`PREREG.md`, commit 573f31e v 08:03:35 UTC; skript `newmembers.py` napsán až potom; výstup
`newmembers.txt`, 5 s):

| | $\ell=18$ (32 768 členů) | $\ell=19$ (65 536 členů) |
|---|---|---|
| dostupná $j$ | $j\le1$: 20 480, $j\le2$: 12 288 | **žádné**: 40 960, $j\le1$: 24 576 |
| histogram $D$ | 0: 31 060, 1: 1601, 2: 103, **3: 4** | 0: 64 251, 1: 1205, 2: 78, **3: 2** |
| P1 podíl $D\ge1$ $\in[1,12]$ % | 5,21 % ✓ | 1,96 % ✓ |
| P2 $\max D\le2$ | **3 ✗** | **3 ✗** |
| P3 podíl $\mu\ge2$ $\in[21,25]$ % | 22,34 % ✓ | 22,34 % ✓ |
| P4 nestabilní: $\mu\ge2$ vs. $\mu<2$ | 7,72 % vs. 4,49 % ✓ | 2,92 % vs. 1,68 % ✓ |
| P5 „$\mu\ge2$ nebo $D\ge1$“ $\in[25,33]$ % | 25,82 % ✓ | **23,65 % ✗** |

- **P2 neplatí.** Pokles 3 certifikuje `drops3.py` (`drops3.txt`). Ve všech šesti případech je $j=1$ a $C(3a)=C(a)$: násobení trojkou je zadarmo.
  - $C(a)$ je přesná hodnota z tabulky EXP-0011, tedy dolní mez.
  - $C(3a)\le C(a)$ dokládá výraz rekonstruovaný z tabulky a přijatý striktním parserem (hodnota i počet jedniček).
  - Příklad: $a=393\,859\,055=3^{18}+3^{14}+3^{13}+3^{10}+3^7+3^3+11$ a $C(a)=C(3a)=62$.

  Maximum certifikovaného poklesu $D$ v rodině roste: 1 pro $\ell=10,12$, 2 pro $\ell=11$ a $13..17$ (T0039), 3 pro $\ell=18,19$
  (`OBSERVATION`; $D$ je jen dolní mez $\Delta$). To odpovídá tomu, že jediná dokázaná mez je $\Delta\le r-1$. Podíl členů s $D\ge3$
  je malý: 0,012 % pro $\ell=18$ a 0,006 % pro obě úrovně dohromady (6 z 98 304).
- **P5 pro $\ell=19$ neplatí kvůli pokrytí.** V předregistraci jsme napsali „pro $\ell=19$ jen $j\le1$“, ale u 62,5 % členů je
  $3a>4\cdot10^9$, takže nelze certifikovat nic. P1 tím také slábne. Je to chyba plánu, ne pozorování o rodině.
- **Průzkum (bez předpovědi):** prvočísla $a\equiv2\pmod3$ v $[3^{18},3^{18}+2\cdot10^7)$, celkem 504 914. Certifikovaně nestabilních
  je 18,47 % (histogram $D$: 0: 411 660, 1: 81 352, 2: 11 284, 3: 609, 4: 9). Větev „$a$ samo nestabilní“ v Lemmatu D je tedy
  u prvočíselných hlav $\equiv2\pmod3$ v datech velká (`OBSERVATION`).

**Dodatečné pozorování (po testu, nepředregistrované; data T0050 `explore_small.txt`, `side.txt`).** Prvočíselných hlav
$a<2187$ je 326, z nich 20 s $\Delta_{obs}\ge1$ (certifikovaně nestabilní). $\Delta_{obs}=0$ znamená jen „pokles v tabulce
nenalezen“, ne certifikovanou stabilitu.
- Ze 101 porušení (Q⁻) ve vedlejším režimu jich 61 leží u nestabilních hlav (13 z 20 nestabilních hlav, mezi nimi 107).
- 40 porušení leží u hlav s $\Delta_{obs}=0$ (24 z 306 hlav, nejmenší 59 a 89).
- Jen hlavy $a\equiv2\pmod3$ (ty se týkají Důsledku 2): 57 porušení u 11 ze 16 nestabilních hlav a 34 porušení u 19 ze 150 hlav
  s $\Delta_{obs}=0$. Hlavy $a\equiv1\pmod3$: 4 porušení u 2 ze 4 nestabilních a 6 u 5 ze 156 s $\Delta_{obs}=0$.

Podle Důsledku 2 se porušení u nestabilních hlav na cestu k $X^c$ nepočítají. Zbylá porušení ale ukazují, že (Q) ve vedlejším
režimu neplatí ani pro hlavy s $\Delta_{obs}=0$, takže práh $T$ v $(\mathrm Q_{\mathrm{lin}})$ je nutný (`OBSERVATION`).

## Jak reprodukovat

Tabulka EXP-0011 (`cost.bin`, 4 000 000 001 bajtů, SHA-256 jako v R-0303; viz `experiments/EXP-0011-*`), kořen repozitáře
`<repo>`, spouštěno z tohoto adresáře:
```
(time (python3 newmembers.py <cost.bin> fama 18; python3 newmembers.py <cost.bin> fama 19; \
       python3 newmembers.py <cost.bin> primes 387420489 20000000)) > newmembers.txt 2>&1   # 5 s
(time python3 drops3.py <cost.bin> <repo>) > drops3.txt 2>&1                                 # < 1 s
python3 side_status.py ../T0050-Q-long > side_status.txt                                     # < 1 s
```
- `newmembers.py` je z commitu 77968d1.
- Po oponentuře se změnily jen dva skripty: `drops3.py` vypisuje skutečný výsledek kontroly hodnoty místo pevného „value ok“
  (výsledek „certified“ ji zahrnoval už dřív) a `side_status.py` přidává rozdělení podle $a\bmod3$.
- Nezávislé skripty oponentury jsou v `red-team/`, příkazy v `red-team/phase2.md`.

Prostředí: Linux x86-64, Python 3.13, numpy 2.5, jedno jádro, celkem pod 1 CPU-min.

## Co ověřeno a co ne

- Lemma D a Lemma E: elementární, plně zde. Lemma E je R-0350, Lemma D je definice `Unstable` v Leanu.
- Věta 1: složení T0047 Věty 6′ a T0039 Věty 1.
  - Věta 6′ je papírový důkaz, relativní k T0041 Větě 4, T0047 Větě 1 a Větě W (`LITERATURE`, Altman 2015).
  - Věta 1 z T0039 je relativní ke kalkulu cest rukopisu (T0030 Lemma 4). V Leanu (`F_mu_lower`) je pro $\gamma\ge1$.
- Důsledek 2: pro (ii) stačí R-0338 (`FORMALLY VERIFIED`). Počet prvočísel je z BMOR2018: čten jen abstrakt na arXivu,
  číslo věty v článku jsme neověřili (`LITERATURE`).
- Lean: počítací část Důsledku 3 je od 25. 12. formalizovaná (`dichotomy_count_sub`, jen bloková rodina). Věta 1
  v počítací podobě pro libovolnou konečnou množinu hlav je formalizovaná jako `dichotomy_count` a `dichotomy_count_Q`
  (T0055, R-0391), včetně Lemmatu E (`unstable_of_margin`) a různosti čísel $N_a$ (`nval_inj`, stačí $a<3^{k_a}$). Krok
  (Q) ⇒ (L1*) (T0047 Věta 6′) je v `dichotomy_count_Q` předpoklad. Důsledek 2 formalizovaný není.
- Data:
  - Oponentura nezávisle přepočítala sken (`red-team/my_newmembers.py`, psaný jen podle PREREG): všechna čísla souhlasí.
  - Poklesy $D=3$ certifikovala oponentura druhou cestou bez tabulky EXP-0011 (`red-team/my_certify2.py`). Horní mez $C(3a)$ má
    tedy dva nezávislé výrazy, dolní mez $C(a)$ je z úplné tabulky (R-0303). $\Delta(a)\ge3$ je `COMPUTATIONALLY VERIFIED`.
  - Ostatní počty jsou konečná tvrzení z jedné tabulky, trendy jsou `OBSERVATION`.
  - Prvočíselné okno je podle oponentury reprezentativní: podíl s poklesem už v $j=1$ je 14,3 % v tomto okně a 14,5–14,7 % v oknech
    u $4{,}2\cdot10^8$ až $1{,}15\cdot10^9$.
  - Selhání P5 pro $\ell=19$ oponentura podpořila: mezi 24 576 členy s použitelným $j=1$ je podíl „$\mu\ge2$ nebo $D\ge1$“ 25,85 %.
    Pokrytá podmnožina je ale vychýlená k menším $a$, takže jde jen o podporu.
- **Neověřeno:** (Q) samo; $(\mathrm Q_{\mathrm{lin}})$ pro husté hlavy; podíl členů s $\mu\ge2$; novost.

## Návrh dalšího kroku

1. **(Q) pro stabilní prvočíselné hlavy s lineárním prahem** je teď jediná hypotéza na cestě k $X^c$. Stojí za to zaměřit na
   ni test s rozumnou silou. T0050 měl sílu téměř nulovou, protože okna předpovědí ležela za hranou tabulky. Možnost: certifikované
   horní meze pro nejlevnější most ($c=1$, $x=2$) pro malé stabilní hlavy a $K$ do 40 přes Hornerova schémata s periodou (rozbor
   v T0050), porovnané s podlahou $C(a3^K)+2$.
2. **Podíl prvočíselných hlav místo všech.** $(\mathrm Q_{\mathrm{lin}})$ stačí pro podíl $1/q(\ell)$ hlav. Lze hledat podrodinu
   prvočísel, pro kterou (Q) jde dokázat? Například hlavy $a\equiv2\pmod3$ s $s(b)$ velkým nebo s určitým koncem v trojkové soustavě.
3. Lean: dichotomie nad `l1star_count_sub` (malé, ale uzavřelo by to formálně verzi pro blokovou rodinu).

## Oponentura

Nezávislý kontext (stejný model), poznámky `red-team/phase1.md` (naslepo, před čtením README) a `red-team/phase2.md`.
- **Verdikt oponentury:** „správně s opravami“, žádný BLOCKER ani MAJOR.
- Oponentura přepočítala sken i poklesy $D=3$ (viz Co ověřeno). Ověřila, že Věta 6′ nepoužívá žádnou vlastnost blokové
  rodiny, která by pro obecná prvočísla selhala.
- Outcome A přijímá jen s výhradami 1–3 níže, jinak by navrhla B.

| # | Nález oponentury | Závažnost | Oprava |
|---|---|---|---|
| 1 | „Cesta k $X^c$ stojí jen na (Q)“ je příliš stručné | MINOR | Verdikt: (Q) pro polynomiální podíl, relativně k Větě W a papírovým větám; (Q) je stará překážka |
| 2 | Obecná prvočísla jsou husté hlavy | MINOR | Verdikt, bod 3; „Neověřeno“ |
| 3 | Důsledek 3 přehání „aritmetičnost“ a nemá štítek | MINOR | Štítek; podmínka „(Q) pro skoro všechny stabilní členy s $\mu\ge2$“; ani aritmetický podíl není dokázán |
| 4 | Věta o prvočíslech v AP bez přesné citace | MINOR | BMOR2018 (abstrakt čten), explicitní výpočet pro $\ell\ge21$, záznam v `BIBLIOGRAPHY.md` |
| 5 | Závislost pro (ii) uvedena špatně (T0037 Tvrzení 2(a)) | MINOR | R-0338 (`F_prime`) pro prvočísla; R-0367 jen pro $\gamma\ge1$ |
| 6 | Různost jen pro stejné $\ell$; mez „do $\max N_a$“ | MINOR | Důkaz pro libovolná $\ell$ bez předpokladu na $k_a$; mez $\max(\max\mathcal A,\max N_a)$ |
| 7 | Lemma D a E nejsou nové | NIT | Citace R-0350, `l1star_unstable`, definice `Unstable` |
| 8 | Slovní výklad (Q) odporuje vzorcům | NIT | Opraveno: strana „nad“ je přísnější |
| 9 | „Max $\Delta$ roste“ a 0,012 % | NIT | `OBSERVATION` o max. certifikovaném $D$; 0,012 % pro $\ell=18$, 0,006 % celkem |
| 10 | 22,3 % vs. 29–40 % míchá populace | NIT | 44,7 % mezi lichými členy; populace odlišeny |
| 11 | $\Delta_{obs}=0$ není certifikovaná stabilita | NIT | Přeformulováno; rozdělení podle $a\bmod3$ |
| 12 | Reprodukce: příkaz `side_status.py`, verze; pevné „value ok“ v `drops3.py` | NIT | Doplněno; výpis `drops3.py` opraven, výstup se nezměnil |
| 13 | Ilustrace $A_1\approx8$ bere jen lineární fit | NIT | Doplněno: $2^\delta$ sedí stejně dobře (R-0384) |
| 14 | Outcome A hraniční | komentář | Verdikt přejmenován na „hraniční“ s výhradami |
| 15 | RESULTS a log zatím neaktualizované | procedurální | Doplněno po oponentuře |
