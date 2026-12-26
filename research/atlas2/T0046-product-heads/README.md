# T0046-self · Hlavy ze součinu dvou seedů: nepodmíněná kubická rodina pro K vs δ_st

> **Stav po PR #33.** Otázku polynomiální meze později rozhodl R-0399. Exponenciální dolní mez platí bez prvočíselné hypotézy. Existence limity růstové báze zůstává otevřená. Níže zachováváme postup a závěry k datu úkolu.

Zadání `…/loop/tasks/T0046-self.md` (vlastní úkol z „Návrhu dalšího kroku“ T0044). Cíl: obejít kvadratickou bariéru
T0044 (Tvrzení 3, R-0374) hlavou, která je součinem seedů. Konkrétně dokázat nepodmíněně $K\ge c\,\delta_{st}^3$ na nekonečné
rodině, nebo popsat, proč to nejde.

Značení jako v T0044: $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $\delta_{st}(n)=C_*(n)-3\log_3n$, $K(n)$ je první index
minima, $s$ je trojkový ciferný součet, $F(a,x)$ je rekurence cest (Lean `F`, `Path`) a `Gap a H` je okraj (každý netriviální
rozklad $a=df$ má $C_*(d)+C_*(f)>C_*(a)+H$).

## Verdikt

**Outcome A: kvadratická bariéra je nepodmíněně překonaná, na nekonečné rodině roste $K$ aspoň kubicky v $\delta_{st}$.
Superpolynomiální cíl splněn není.** (Po oponentuře zeslabena podmínka na $q_2$ a zlepšena konstanta, viz „Oprava po oponentuře“.)

1. **Věta 1 (`FORMALLY VERIFIED`, Lean `cubic_family`).** Pro všechna $n,q_1\ge1$ a $q_2$ s $2q_1+1\le q_2$ a
   $q_2+1\le2q_1n$ existují libovolně velká $N$ s
   $$K(N)\ \ge\ q_1q_2n,\qquad \delta_{st}(N)\ \le\ 2q_1+q_2+n+1$$
   (v Leanu celočíselně: $3^{C_*(N)}\le3^{2q_1+q_2+n+1}N^3$). Speciálně (`cubic_t`) pro $q_1=t$, $q_2=3t+1$, $n=3t$:
   $K(N)\ge9t^3+3t^2$ a $\delta_{st}(N)\le8t+2$. Po oponentuře (`cubic_t2`) i $q_1=t$, $q_2=2t+1$, $n=2t$:
   $K(N)\ge4t^3+2t^2$ a $\delta_{st}(N)\le6t+2$, tedy
   $$K(N)\ \ge\ \tfrac{1}{54}\bigl(\delta_{st}(N)-2\bigr)^3 .$$
   Žádné prvočíslo ani numerický certifikát se nepoužívá.
2. **Důsledek 2 (`FORMALLY VERIFIED`, `not_quadratic`, `not_quadratic_large`).** Pro každé $c$, $X$ a $Y$ existují $N\ge X$ a
   $D\ge Y$ s $\delta_{st}(N)\le D$ a $K(N)>c\,D^2$. Žádná mez $K\le c\cdot\delta_{st}^2$ tedy neplatí. Pro
   $K_{\max}^{st}(D):=\sup\{K(n):\delta_{st}(n)\le D\}$ to dává $K_{\max}^{st}(6t+2)\ge4t^3+2t^2$ (okamžitý důsledek `cubic_t2`). Při
   optimálním poměru ($2q_1\approx q_2\approx n\approx D/3$, AG nerovnost) vychází asymptoticky $K_{\max}^{st}(D)\gtrsim\tfrac{1}{54}D^3$
   (rozbor; pro $K=q_1q_2n$ proti $2q_1+q_2+n$ je to optimum; konstantu Lean nezapisuje).
3. **Proč to obchází Tvrzení 3 z T0044 (rozbor).** R-0374 omezuje jedno-obalové schéma na $K\lesssim\delta_{st}^2/8$ za
   předpokladu (ii) $\delta_{st}(a)\ge s(a\bmod3^h)-o(1)$. Součinová hlava $a=a_1a_2$ ho porušuje. Defekt je nejvýš součet
   ($C(a)\le C(a_1)+C(a_2)$, tedy $\delta_{st}(a)\lesssim2q_1+q_2$), kdežto obal vidí konec $a\bmod3^h=c_1c_2$ s vahou
   $s(c_1c_2)=2q_1q_2$, tedy součin. Přesně tento rozdíl mezi aditivním defektem a multiplikativní vahou Věta 1 využívá.
4. **Cena.** Hlavu je potřeba kontrolovat proti všem rozkladům. Jeden okraj nestačí, protože rozklad $a_1\cdot a_2$ je levný
   záměrně. Místo něj máme *relativní okraj* (`prod_head`: jiný rozklad než $\{a_1,a_2\}$ je dražší o $n+2$) a
   *dvouúrovňovou dolní mez* (`F_two_lower`): cesta smí odloupnout $a_1$ a pak $a_2$, nebo obráceně. Každé pořadí má vlastní
   ciferný argument (níže (δ1a)–(δ2b)) a z nich pocházejí podmínky $q_2\ge2q_1+1$ a $2q_1n\ge q_2+1$.
5. **Superpolynomiální cíl (rozbor, neověřeno).** Se $r$ faktory se zdá dosažitelné $K\gtrsim n\prod q_k$ při
   $\delta_{st}\lesssim\sum q_k+n$. Pokud se podmínky typu (δ1b) zobecní jako $q_{k+1}\ge3(q_1+\dots+q_k)+1$, dávalo by to
   kvazipolynomiální $K\ge\delta_{st}^{\,c\log\delta_{st}}$, tedy nepodmíněnou superpolynomiální mez (srov. H-0014). Překážkou je
   počet pořadí odloupnutí ($r!$) a obecný blokový argument. Je to návrh dalšího kroku, ne tvrzení.

## Proč by úspěch byl kvalitativně nový (stručně)

Pro středoškoláka: $C(n)$ je nejmenší počet jedniček, ze kterých jde $n$ složit sčítáním a násobením. Když $n$ násobíme
trojkou, cena roste nejvýš o 3. Od jistého počtu násobení $K(n)$ se už „průměrná cena za trojku“ nezlepšuje a $\delta_{st}$ měří,
o kolik je $n$ v tom ustáleném stavu dražší než ideál. T0044 ukázal, že $K$ může růst jako druhá mocnina $\delta_{st}$, a
dokázal, že jednoduchá konstrukce víc nedá (za předpokladů (i), (ii) z R-0374). Tady je hlava čísla součinem dvou „pěkných“ čísel. Její cena je jen *součet* cen
obou činitelů, ale „past“, ze které se musí výraz dostat (obal $3^hb=Ua+1$), vidí *součin* jejich ocásků. Uniknout z pasti
brzy je proto mnohem dražší, než kolik stojí samotná hlava, a $K$ roste jako třetí mocnina. V repozitáři je to první
nepodmíněná mez $K$ vs $\delta_{st}$ nad kvadratickou. V přečtených zdrojích jsme nepodmíněnou superkvadratickou dolní mez
pro $K$ vůči $\delta_{st}$ nenašli.

## Věta 1: konstrukce

Parametry $n,q_1\ge1$, $2q_1+1\le q_2$, $q_2+1\le2q_1n$; $h:=q_1q_2n$. Repunit v základu $3^L$ je
$R(q;L)=1+3^L+\dots+3^{(q-1)L}$ (Lean `rep L q`).

* $U=(3^n-1)/2$ ($s(U)=n$), $c_1=2R(q_1;n)$ ($s(c_1)=2q_1$, Lean `qTail n q₁`), $c_2=R(q_2;q_1n)$ ($s(c_2)=q_2$).
* $c_1c_2=2R(q_1q_2;n)=:c_0$ (`c0_eq`, `rep_mul`), tedy $Uc_0+1=3^h$ (`qTail_spec`) a $s(c_0)=2q_1q_2$.
* $a_1=3^{\ell_1}+c_1$ s $\ell_1$ za explicitním prahem seedu pro okraj $n+2+q_2$ (`seed_explicit`) a $\ell_1\ge2h+n$.
* $a_2=3^{\ell_2}+c_2$ s $\ell_2$ za prahem `prod_head` (závisí na $a_1$; **neexplicitní**, pochází z `Ev` ve
  `stable_bound`/`trajectory`), za explicitním prahem seedu pro okraj $n+1$ a $\ell_2\ge\ell_1+2h+2n+2$. Také $k$ v
  (D) je neexplicitní (jako v T0044).
* $a=a_1a_2$, $b=3^{\ell_2-h}(3^{\ell_1}U+c_1U)+3^{\ell_1-h}c_2U+1$, takže $3^hb=Ua+1$ a $s(b)=1+n+2q_1n+q_2n$.
* $N=3^ka+b$ pro velké $k$.

## Věta 1: důkaz (kroky odpovídají lemmatům v `Atlas2/Cubic.lean`)

Píšeme $S=C_*(a_1)+C_*(a_2)=3\ell_1+2q_1+3\ell_2+q_2$ (obě hlavy jsou stabilní seedy, $C=C_*$).

**(A) Hlava (`prod_head`).** Pro $\ell_2$ dost velké: (i) $C_*(a)\ge3\ell_2+C_*(a_1)=S-q_2$; (ii) každý rozklad $a=uc$
s $u,c\ne a_1$ (tedy jiný než $\{a_1,a_2\}$) má $C_*(u)+C_*(c)\ge S+n+2$. Důkaz je tentýž jako u `transfer` (Factors.lean):
$a=3^{\ell_2}a_1+c_2a_1$. Levný menší činitel $d$ podle `sep_mul` dělí $c_2a_1$ i $3^{\ell_2}a_1$, tedy $d\mid a_1$ (`cancel3`),
$a_1=di$, a pak $C_*(f)\ge3\ell_2+C_*(i)$ (`stable_bound`). Okraj $a_1$ ($n+2+q_2$) dá zbytek. Také $C(a)\le C(a_1)+C(a_2)=S$ (`cm`).

**(B) Horní mez ve sloupci $h$ (`wrap_upper`).** $F(a,3^hb)=F(a,Ua+1)\le C(a)+s(U)+1\le S+n+1$.

**(C) Dolní mez ve sloupcích $j<h$ (`cubic_lower`).** Ukážeme $F(a,3^jb)\ge S+n+2$. Podle `F_two_lower` (zobecnění
`F_gen_lower` z T0044) stačí pro $x=3^jb$, $3^ix=Ua+1$, $i=h-j\ge1$, šest ciferných nerovností:

| případ | první krok cesty z hlavy $a$ | potřeba |
|---|---|---|
| (α) | konec (`stop`) | $s(x)\ge n+2+q_2$ |
| (β) | odloupnutí celého $a$: $x=T+3^vay$ | $s(T)+s(y)\ge n+2+q_2$ |
| (δ1a) | odloupnutí $a_1$: $x=T+3^va_1y$ | $s(T)+s(y)\ge n+2$ |
| (δ1b) | … a pak $a_2$: $y=T_1+3^wa_2y'$ | $s(T)+s(T_1)+s(y')\ge n+2$ |
| (δ2a) | odloupnutí $a_2$: $x=T+3^va_2y$ | $s(T)+s(y)\ge n+2$ |
| (δ2b) | … a pak $a_1$: $y=T_1+3^wa_1y'$ | $s(T)+s(T_1)+s(y')\ge n+2$ |

Ostatní kroky pokrývá okraj: jiný rozklad hlavy podle (A)(ii), posun ($u=1$) a přičítání jako v T0044. Po odloupnutí
$a_1$ zbývá hlava $a_2$ s okrajem $n+1$ a na ni se použije `F_gen_lower` s cílem $G-s(T)$. Obráceně totéž s hlavou $a_1$. Tam, kde
cesta skončí v celé hlavě nebo ji celou odloupne, tedy v (α) a (β), se rozdíl $q_2$ mezi $S$ a dolní mezí $C_*(a)\ge S-q_2$
z (A)(i) doplácí ciferným součtem. V (δ1\*), (δ2\*) se platí přímo $C_*(a_1)+C_*(a_2)=S$ a cifry musí dodat jen $n+2$.

*Klíčové lemma (`zfull`).* Je-li $3^iZ=am+1$ s $1\le m\le U$ a $1\le i\le h$, pak
$Z=3^{\ell_2-i}(3^{\ell_1}m+c_1m)+3^{\ell_1-i}c_2m+W$ s $3^iW=c_0m+1$. Bloky se nepřekrývají, takže
$$s(Z)=s(m)+q_1\,s(2m)+q_2\,s(m)+s(W),\qquad s(W)\ge1 .$$
(Pro $c_1m=R(q_1;n)\cdot2m$ a $c_2m=R(q_2;q_1n)\cdot m$ je ciferný součet $q_1s(2m)$ a $q_2s(m)$ podle `rep_s_mul`.)
Odloupnutí celého $a$ z $x$ (`peel_m`) dá $3^iT=am+1$ s $1\le m<U$ a $n=s(U)\le s(m)+s(y)$.

* (α): $m=U$, $W=3^{h-i}$: $s(x)=1+n+2q_1n+q_2n\ge n+2+q_2$.
* (β): $s(T)+s(y)\ge(s(m)+s(y))+q_1+q_2+1\ge n+q_2+2$.
* (δ1a): $s(x)\le s(T)+s(a_1)s(y)=s(T)+(1+2q_1)s(y)$ (`sa`, `sm`). Pro $s(y)\le n+1$ je
  $s(T)+s(y)\ge s(x)-2q_1(n+1)\ge n+q_2n+1-2q_1\ge n+2$, protože $q_2n\ge2q_1+1$.
* (δ1b): $Z=T+3^va_1T_1$ splňuje $x=Z+3^{v+w}ay'$, takže na $Z$ platí `zfull` a
  $s(m)+q_1s(2m)+q_2s(m)+s(W)\le s(T)+(1+2q_1)s(T_1)$. Pro $s(T_1)\le s(m)+1$ vychází
  $s(T)+s(T_1)\ge s(m)+2q_1+q_2s(m)+1-2q_1(s(m)+1)=s(m)(q_2-2q_1+1)+1\ge s(m)+2$. Zde se použije $q_2\ge2q_1+1$ a
  $s(2m)\ge2$: platí $s(x)\equiv x\pmod2$ (protože $3\equiv1$), takže $s(2m)$ je sudé a nenulové (`s_mod2`,
  `two_le_s_two_mul`; původní verze měla $s(2m)\ge1$ a potřebovala $q_2\ge3q_1+1$). Spolu s $s(m)+s(y')\ge n$ to stačí.
* (δ2a): $s(x)\le s(T)+(1+q_2)s(y)$. Pro $s(y)\le n+1$ je $s(T)+s(y)\ge n+2q_1n+1-q_2\ge n+2$, protože $2q_1n\ge q_2+1$.
* (δ2b) (`blockA5`): $Z=T+a_2T_1'$ s $T_1'=3^vT_1$, $Z=3^eH+L$, $e=\ell_2-i$, $H=3^{\ell_1}m+c_1m<3^{\ell_1+n}$,
  $L=3^{\ell_1-i}c_2m+W<3^P$, $P=\ell_1+h+n$ a $e\ge P+n+2$. Protože $a_2=3^{i+e}+c_2$, je $3^iT_1'\le H$ a
  $D:=H-3^iT_1'$ splňuje $T+c_2T_1'=3^eD+L$.
  - $D=0$ nastat nemůže: dávalo by $3^iT=1$.
  - Je-li $c_2T_1'\le L$, pak $T=3^eD+(L-c_2T_1')$, kde $L-c_2T_1'\ne0$ (jinak $c_2\mid1$) a $L-c_2T_1'<3^e$ (z
    $L<3^P\le3^e$), takže bloky se nepřekrývají. Odtud $s(T)\ge s(D)+1$ a
    $s(H)\le s(D)+s(T_1)$, tedy $s(T)+s(T_1)\ge s(H)+1\ge s(m)+2$.
  - Je-li $c_2T_1'>L$ (výpůjčka), pak $T=3^e(D-1)+(3^e-(c_2T_1'-L))$. Protože $c_2T_1'\le c_2H<3^h\cdot3^{\ell_1+n}=3^P$
    (Lean `hT1R`, `hcR`), je $c_2T_1'-L<3^P$, takže dolní blok má nahoře aspoň $e-P$ dvojek (`full`).
    Tedy $s(T)\ge2(e-P)\ge2n+4$.

**(D) Sestavení (`K_of_columns`).** Sloupce $j<h$ stojí aspoň $S+n+2$, sloupec $h$ nejvýš $S+n+1$. Podle afinní rekurence
(`trajectory`) je proto $K(N)\ge h$ pro $N=3^ka+b$ s velkým $k$ a $C_*(N)\le3k+S+n+1$. Z $a\ge3^{\ell_1+\ell_2}$ plyne
$3^{C_*(N)}\le3^{2q_1+q_2+n+1}N^3$. ∎

Podmínky a kde se používají: $q_2\ge2q_1+1$ v (δ1b) (a v (δ1a) jen $q_2n\ge2q_1+1$), $2q_1n\ge q_2+1$ v (δ2a), $q_2\ge2$ pro
$c_2>1$ v (δ2b). Okraj $a_1$ musí být $\ge n+2+q_2$, protože v `prod_head` je pro levný kofaktor $f=(3^{\ell_2}+c_2)i$ zaručeno
jen $C_*(f)\ge3\ell_2+C_*(i)$ (`stable_bound`), tedy bez $s(c_2)=q_2$, které stojí samotné $a_2$. Okraj $a_1$ proto musí
zaplatit $q_2$ navíc k $G=n+2$ (předpoklad `G + s c2 ≤ H1`).

## Důsledek 2 (`FORMALLY VERIFIED`)

`not_quadratic`: pro každé $c$ a $X$ je $N\ge X$ a $D$ s $3^{C_*(N)}\le3^DN^3$ a $cD^2<K(N)$. Důkaz bere `cubic_t` s
$t=12c+12$, $D=8t+2$: $cD^2\le100ct^2<(108c+108)t^2\le9t^3\le K(N)$. `not_quadratic_large` (po oponentuře) totéž s
$t=12c+12+Y$, takže navíc $D\ge Y$.

## Srovnání s T0044 a s R-0374

| | hlava | obal vidí | $K\ge$ | $\delta_{st}\le$ | v $\delta=D$ |
|---|---|---|---|---|---|
| T0044 | seed $3^\ell+3^h+c_0$ | $s(c_0)=2q$ | $qn$ | $2q+n+2$ | $(D-2)^2/8$ |
| T0046 | $(3^{\ell_1}+c_1)(3^{\ell_2}+c_2)$ | $s(c_1c_2)=2q_1q_2$ | $q_1q_2n$ | $2q_1+q_2+n+1$ | $\approx\tfrac1{54}D^3$ |

R-0374 (lemma o přenášení) platí i tady: $s(T)+s(a')s(y)\ge2h+1$. Věta 1 ho neporušuje. Porušuje jen předpoklad (ii) jeho
důsledku: $\delta_{st}(a)\approx2q_1+q_2$ (nejvýš, `cm`), ale $s(a\bmod3^h)=s(c_0)=2q_1q_2$. Kubická rodina tak
ukazuje, že předpoklady (i), (ii) z R-0374 nelze vypustit oba. Předpoklad (ii) zde prokazatelně neplatí. Předpoklad (i) (minimum
sloupců nabyté jediným obalem s $3\nmid T$) pro tuto rodinu dokázaný nemáme. Je-li minimum nabyto obalem v kroku $h$, což je
pravděpodobné, ale nedokázané, je podstatný právě (ii). Zároveň rodina vyvrací obecnou verzi bez (ii) v podobě
„$K<(\delta_{st}+O(1))^2/8$“. Formulace CONJECTURE v R-0374 se Věty 1 netýká, protože součinová hlava nesplňuje její
předpoklad (stabilní hlava s okrajem $\ge s(b)$): rozklad $a_1\cdot a_2$ stojí nejvýš $C_*(a)+q_2$ (`prod_head`, část 2), kdežto
$s(b)=1+n+2q_1n+q_2n>q_2$. (Mimochodem $s(a)=1+2q_1+q_2+2q_1q_2$ přesně, takže $s(a)-\delta_{st}(a)\ge1+2q_1q_2$.)

Horní mez: podle R-0373/R-0358 je $K_{\max}^{st}(D)\le2^{D+O(\log D)}$ (`PROVEN` relativně k `LITERATURE`). Mezi
$\tfrac1{54}D^3$ a $2^D$ zůstává mezera (T0048 a návrh níže).

## Data a kontroly

`check_cubic.py` (standardní knihovna, < 1 s) numericky kontroluje identity konstrukce pro $n\le4$, $q_1\le2$ a všechna
přípustná $q_2$:
* $Uc_1c_2+1=3^h$, $c_1c_2=c_0$, $s(c_1)=2q_1$, $s(c_2)=q_2$, $s(c_1c_2)=2q_1q_2$;
* $3^hb=Ua+1$, $s(b)=1+n+2q_1n+q_2n$, $s(a_1)=1+2q_1$, $s(a_2)=1+q_2$;
* ciferný vzorec `zfull` pro všech 1475 dvojic $(m,i)$ s $3^i\mid am+1$, $1\le m\le U$, $1\le i\le h$.

Výstup je v `check_cubic.txt` (21 parametrických trojic, vše OK) i s porovnáním s nejlepší kvadratickou rodinou T0044 při
stejném $\delta_{st}$. Například $(n,q_1,q_2)=(4,2,15)$: $K\ge120$ při $\delta_{st}\le24$, T0044 dává při $\delta_{st}\le24$
nejvýš 60. Cestovou dolní mez numericky ověřit nejde: $\ell_1,\ell_2$ leží nad explicitními prahy seedu (řádově
$2\cdot3^{13(s(c)+H+4)}$), takže čísla jsou astronomická. Tu ověřuje jen Lean. Tato kontrola je
`COMPUTATIONALLY VERIFIED` jen pro uvedené identity a malá $n$. Je nezávislá na Leanu (jiný jazyk, přímý výpočet).
Oponent napsal druhou nezávislou implementaci `red-team/rt_cubic.py` (čísla stavěná z pozic cifer, ne z rekurencí). Ta
reprodukuje 1475 instancí a rozšiřuje kontrolu na $n\le5$, $q_1\le3$ (84 trojic, 15 636 instancí, vše OK). Záznam
v `experiments/` k tomu není (kontrola pod 1 s na úrovni poznámky, stejně jako v T0044).

## Lean

`lean/IntegerComplexity/Atlas2/Cubic.lean` (nový, importuje `Quadratic`):

* repunity: `rep`, `rep_s_mul`, `rep_s`, `rep_add`, `rep_mul`, `rep_lt`, `rep_mod`, `qTail_rep`, `c0_eq`;
* hlava: `prod_head` (relativní okraj a $C_*(a)\ge3\ell_2+C_*(a_1)$, z `sep_mul`, `cancel3`, `stable_bound`);
* cesty: `two_aux`, `F_two_lower` (dvouúrovňová dolní mez);
* aritmetika: `peel_m`, `zstruct`, `zsum`, `zfull`, `blockA5`;
* sloupce a rodina: `cubic_lower`, `cubic_family`, `cubic_t`, `not_quadratic`;
* po oponentuře: `s_mod2`, `two_le_s_two_mul`, `cubic_t2`, `not_quadratic_large` (a zeslabený předpoklad $2q_1+1\le q_2$ v
  `cubic_lower`, `cubic_family`).

`lake build` projde (42 jobů, asi 9 s). `#print axioms` všech 24 nových deklarací: jen `propext`, `Classical.choice`,
`Quot.sound`, některé jen podmnožina. Bez `sorry` a bez `native_decide`. Řádky jsou v `lean/scripts/CheckAxioms.lean`.
Nerovnost s $\tfrac1{54}$ (resp. $\tfrac9{512}$) a řádky pro $K_{\max}^{st}$ jsou okamžité důsledky, ne samostatné věty v Leanu.

## Jak reprodukovat

```bash
(cd lean && lake build && lake env lean scripts/CheckAxioms.lean | tail -24)
python3 research/atlas2/T0046-product-heads/check_cubic.py
python3 -I research/atlas2/T0046-product-heads/red-team/rt_cubic.py   # asi 1 min
```

(z kořene repozitáře). Kód: větev `research/loop`. Prostředí: 4vláknový Xeon 2,1 GHz, 15 GB RAM, Python 3.13, Lean 4.35.0
(`leanprover/lean4:v4.35.0`). Vše trvá sekundy.

## Co ověřeno a co ne

* `FORMALLY VERIFIED`: Věta 1 (`cubic_family`, `cubic_t`, `cubic_t2`), Důsledek 2 (`not_quadratic`, `not_quadratic_large`)
  a všechna pomocná lemmata.
* `COMPUTATIONALLY VERIFIED` (jen sanity check): identity konstrukce a vzorec `zfull` pro malé parametry.
* `PROVEN`, od 25. 12. i `FORMALLY VERIFIED` (T0057, R-0393: `cubic_head_lower`, `cubic_family_two`, `cubic_t2_two`, celočíselně
  $3^{2q_1+q_2}N^3\le2\cdot3^{C_*(N)}$, tj. dolní mez s $\log_32$ místo $o(1)$); zostřeno po oponentuře:
  $\delta_{st}(N)\in[2q_1+q_2-o(1),\,2q_1+q_2+n+1]$. Důkaz dolní meze:
  $\ell_2$ leží za prahem `trajectory` pro $(a_1,c_2a_1)$, takže $C_*(a)=3\ell_2+\min_jF(a_1,3^jc_2a_1)$. Je
  $s(c_2a_1)=q_2+2q_1q_2$ (kopie $c_1$ v oknech délky $q_1n$ a mocniny $3^{\ell_1+iq_1n}$ nad nimi se nepřekrývají). Pro každé
  odloupnutí $3^jc_2a_1=T+3^va_1y$ je $s(T)+s(y)\ge s(c_2a_1)-2q_1s(y)\ge q_2$ (pro $s(y)\le q_2$; jinak triviálně). Podle
  `F_gen_lower` s $G=q_2$ a okrajem $n+2+q_2$ je $F(a_1,\cdot)\ge C_*(a_1)+q_2$, tedy $C_*(a)=C_*(a_1)+C_*(a_2)=S$ (horní mez
  z `cm`). S `stable_bound` pak $C_*(N)\ge3k+S$ a $\delta_{st}(N)\ge2q_1+q_2-o(1)$. Na přímce $t$ tedy
  $\delta_{st}\ge5t+1-o(1)$ a rodina je kubická i ve skutečném $\delta_{st}$. „$\delta_{st}\to\infty$“ platí, když $q_1\to\infty$
  nebo $q_2\to\infty$; při pevných $q_1,q_2$ a $n\to\infty$ dolní mez neroste (tam $\delta_{st}\to\infty$ plyne jen z R-0358,
  protože $K\to\infty$). Konzistence s R-0344 (H-0008 pro $\delta_{st}<4{,}61$, tedy tam $K\le7$): všichni členové mají
  $\delta_{st}\ge2q_1+q_2-o(1)\ge5-o(1)>4{,}61$ ($o(1)$ je v $k$ a je tu menší než $0{,}01$), takže se na ně R-0344 nevztahuje. Argument navrhl oponent, autor ho přepočítal.
* Rozbor (ne tvrzení): konstanta $\tfrac1{54}$, zobecnění na $r$ faktorů, kvazipolynomiální odhad.
* Neověřujeme, že mez je pro tuto rodinu těsná ($K(N)$ může být větší než $h$).

## Návrh dalšího kroku

1. **$r$ faktorů (superpolynomiální cíl, H-0014 bez prvočísel).** Hlava $a=a_1\cdots a_r$ s konci ve vnořených základech
   ($c_k=R(q_k;q_1\cdots q_{k-1}n)$, $c_1=2R(q_1;n)$), takže $\prod c_k=2R(\prod q_k;n)$ a obal má váhu $2\prod q_k$.
   Potřeba: (a) relativní okraj pro $r$ faktorů (indukce přes `prod_head`); (b) $r$-úrovňová verze `F_two_lower`, kde cesta
   odlupuje faktory v libovolném pořadí; (c) uniformní ciferný argument pro každé pořadí. Pro (c) vypadá přirozeně indukce:
   vždy rozhoduje nejdražší dosud neodloupnutý faktor. Pokud vyjde podmínka typu $q_{k+1}\ge3(q_1+\dots+q_k)+1$, dostaneme
   $K\ge\delta_{st}^{\,c\log\delta_{st}}$.
2. **T0048** (horní mez $K\le g(\delta_{st})$) dostává s Větou 1 ostřejší dolní srovnání.
3. Případně těsnost: pro malé parametry spočítat $K(N)$ přímo nejde (čísla jsou obří). Smysl by měla jen varianta s menšími
   prahy, kde by se musel ověřit okraj numericky. To zatím nedoporučuji.

## Oponentura

Nezávislá AI kontrola v odděleném kontextu (tentýž model), `red-team/phase1.md` (psáno před čtením README) a
`red-team/phase2.md`. Verdikt: **správně, s opravami**. Žádný závažný nález. Lean sestavení, axiomy, věrnost formulací a ruční
rekonstrukce všech lemmat bez mezery. Druhá nezávislá implementace kontroly identit (`rt_cubic.py`, 15 636 instancí), mřížka
nerovností (α)–(δ2a) pro $n\le40$, $q_1\le15$ bez selhání a cílené hledání levných odloupnutí (asi $1{,}6\cdot10^6$ pokusů,
není vyčerpávající) bez porušení.

## Oprava po oponentuře

| nález | závažnost | oprava |
|---|---|---|
| 1 zdůvodnění slučitelnosti s domněnkou R-0374 | střední | opraveno: předpoklad domněnky (okraj $\ge s(b)$) součinová hlava nesplňuje; $s(a)$ přesně |
| 2 „(ii) je podstatný“ přehnané | střední | opraveno zde, v R-0377 a v článku: (i), (ii) nelze vypustit oba, (ii) zde neplatí, (i) nedokázáno |
| 3 podmínka $q_2\ge2q_1+1$ stačí | zlepšení | převzato do `Cubic.lean` (`s_mod2`, `two_le_s_two_mul`, `cubic_t2`); konstanta $\tfrac1{54}$ |
| 4 ostřejší dolní mez $\delta_{st}$ | zlepšení | převzato (`PROVEN`, neformalizováno), rozsah „$\to\infty$“ upřesněn |
| 5 důvod okraje $n+2+q_2$ | drobná | opraveno |
| 6 neexplicitní práh $\ell_2$, $k$ | drobná | doplněno |
| 7 libovolně velké $D$ | drobná | `not_quadratic_large` v `Cubic.lean` |
| 8 dvě meze v (δ2b) | drobná | doplněno |
| 9 „(β) a (δ\*)“ | drobná | opraveno na (α) a (β) |
| 10 blok reprodukce | drobná | opraveno (podslupka) |
| 11 axiomy jen 14 z 20 | drobná | `CheckAxioms.lean` teď tiskne všech 24 nových deklarací |
| 12 rozsah formulací | drobná | doplněno „na nekonečné rodině“ a „za předpokladů (i), (ii) z R-0374“ |
| 13 záznam kontroly | drobná | odkaz na `rt_cubic.py` jako druhou implementaci |
