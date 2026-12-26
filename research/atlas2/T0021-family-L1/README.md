# T0021 · (L1) pro rodinu z T0007: protipříklad, nebo lineární nástup

Zadání `…/loop/tasks/T0021.md`. Rodina: $a=3^\ell+c_r$, $c_r=\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell_{r-1}<\ell$),
$b=(a+1)/3$, $N_k=a3^k+b$. Předpoklad (L1) z T0011 (Věta 7) žádá, aby afinní zákon $L_j(N_k)-3k=F(a,3^jb)$ platil pro
všechna $k\ge c_1(\Lambda_0+1)+c_0(\log_3(a+b)+1)$, kde $\Lambda_0=\delta_{st}(a)+s(b)$.

## 0. Co je vlastně otevřené

**Pozorování 0 (PROVEN, z R-0308).** Pro pevné $r$ je $\Lambda_0<2r+4$ omezené, takže práh Věty A
$\kappa(\Lambda_0,a,b)=2M(\Lambda_0)+V(\Lambda_0+1)+3\log_3(b+1)+\log_3(a+b)+3$ je lineární v $\ell$ s konstantou exponenciální
v $r$. Obsahem (L1) pro rodinu je tedy jen lineární závislost na $r$.

## 1. Identita poklesů pro libovolný rozklad $D\cdot R+1=3^M$ a prvočíselné $a$

**Věta 1 (PROVEN + FORMALLY VERIFIED, `lean/IntegerComplexity/Atlas2/DipsPrime.lean`).**
- (a) `F_prime`: má-li $a\ge1$ jen dělitele $1$ a $a$ a je-li $b<a$, pak $F(a,b)=C_*(a)+s(b)$. Důkaz indukcí po cestě
  (`Path`): krok `times` s $u\ne1$ by vyžadoval $u=a$, a tedy offset $\ge a$. To je spor, protože offsety podél cesty nerostou
  (`plus` je zmenšuje, `times` s $u=1$ je dělí mocninou 3), takže zůstávají pod $a$. Krok `plus` platí $C(x)\ge s(x)$ a krok `times` s $u=1$ zachová ciferný součet.
- (b) `dipG_factor`, `dipG_upper`: pro $D\cdot R+1=3^M$, $a3^j\le BD$ a $k=j+M2^q$ platí
  $N=a3^k+(BD-a3^j)=D\cdot\bigl(3^ja\,R\prod_{i<q}(3^{M2^i}+1)+B\bigr)$, a tedy
  $C(N)+3M\le C(D)+C(R)+C(B)+C(3^ja)+3M2^q+q+1$.
- (c) `dipG`: platí-li navíc $b:=BD-a3^j<a$, $a$ bez vlastních dělitelů a
  $C(D)+C(R)+C(B)+C(3^ja)+q+1<3M+C_*(a)+s(b)+3j$, pak $C(N_k)<3k+F(a,b)$.

Pro $D=3^m-1$, $R=B=1$ je to tvar z T0016 (R-0333). Novinkou je, že $D$ může být libovolný dělitel $3^M-1$ s levným
doplňkem, například lichý $D_t(y)=(3^{ty}-1)/(3^y-1)$. To je nutné, protože $N_k$ je v rodině vždy liché. Druhou novinkou je
přesná hodnota $F$ pro prvočíselné $a$ místo dolní meze $C_*(a)+s(b)/\sigma(a)$.

## 2. Protipříklad k (L1) v rodině bez omezení exponentů

**Věta 2 (PROVEN: Věta 1 + výpočetně ověřené předpoklady; `instance24.py`).** Nechť $m=24$, $E=(81^{24}-1)/80$,
$a=999E+11$ (47 číslic), $b=(a+1)/3$, $D=(9^{49}-1)/8$, $R=8$, $B=37$, $M=98$, $j=1$. Pak:
- $a$ je člen rodiny z T0007 s $\ell=98$, $r=72$ (exponenty $\ell_i$ s periodou 4) a $s(b)=74$;
- $3a+b=37D$ a $8D+1=3^{98}$;
- $a$ je prvočíslo (rekurzivní Pocklingtonův certifikát `cert_a24.json`, ověřený samostatným kontrolorem
  `pock_check.py` bez faktorizace a bez pravděpodobnostních testů);
- ceny výrazů přijatých striktním parserem: $C(D)\le295$, $C(R)\le6$, $C(B)\le11$, $C(3a)\le307$;
- $C_*(a)\ge295$ (Selfridgova mez $3^{C(n)}\ge n^3$ pro $n=3^Ka$).

Podle `dipG` je $C(N_k)<3k+F(a,b)=3k+C_*(a)+74$ pro všechna $k=1+98\cdot2^q$, $0\le q\le45$, tedy až do
$k\approx3{,}4\cdot10^{15}$. Už při $k=99$ je pokles aspoň 46 (výraz s 620 jedničkami proti $\ge666$).
Pro tuto dvojici je $\Lambda_0\le304-3\log_3a+74\le83{,}11$ a $\log_3(a+b)+1\le99{,}56$. **(L1) omezené na rodinu z T0007 tedy
neplatí pro žádné konstanty s $84{,}11\,c_1+99{,}56\,c_0\le3{,}4\cdot10^{15}$.** (Zaokrouhlení opraveno po oponentuře I; dříve
84,1. Bez rezervy $+1$ z `dipR_cost` vychází přesná podmínka až do $q\le46$, tedy $k\approx6{,}9\cdot10^{15}$; v RESULTS
ponecháváme hodnotu podloženou Leanem, $q\le45$.) Certifikáty horních mezí pro $k=99$ a $k=393$:
`certificates/atlas2/ATLAS2-T0021-N99.json` (620 jedniček proti $\ge666$) a `ATLAS2-T0021-N393.json` (1503 proti $\ge1548$). Pro libovolně velké konstanty by bylo potřeba nekonečně mnoho
prvočíselných $a_m=999E_m+11$. Miller–Rabin jich do $m<70$ dává jen dvě ($m=2$ a $m=24$). To, že prvočíselných $a_m$ je
nekonečně mnoho, je otevřené.

**Co to neříká.** Věta 7 z T0011 předpokládá $c_0\ge2$, $c_1\ge1$ a používá jen členy s $\ell=\lceil c_1(2r+5)+c_0(\ell_{r-1}+2)\rceil$
(kvůli (L2$_G$)), pro náš člen tedy aspoň $1\cdot149+2\cdot99=347>98$. Náš člen ($\ell_{r-1}=97$, $\ell=98$) mezi ně nepatří.
Věta 7 navíc potřebuje (L1) jen pro jedno $k$ u každého člena. Verze (L1), kterou Věta 7 skutečně potřebuje
(jen členy s mezerou), zůstává otevřená.

## 3. Částečná překážka pro členy s mezerou (jen případ $B<3^y$)

**Tvrzení 3 (PROVEN, elementární; ciferný argument).** Nechť $t\ge3$, $1\le B<3^y$ a $g:=\ell_{r-1}$ ($g:=2$ pro $r=1$).
Pokud $a3^j+b=B\cdot D_t(y)$, pak $j<\ell$ a $\ell\le3g+2j+3$.
*Důkaz.* Pro $B<3^y$ má $B\cdot D_t(y)$ trojkové cifry rovné $t$ kopiím cifer $B$ v oknech $[iy,(i+1)y)$, bez přenosů.
(i) Pro $j\ge\ell$ se $a3^j$ a $b$ nepřekrývají. Číslo pak má na pozici $j$ cifru 2 ($a\equiv2\pmod3$) a pod ní jen cifry
$b$, které jsou 0 nebo 1. Je-li $y\le j$, nejnižší okno je kopie $B$ s ciframi 0/1, ale nějaké okno obsahuje 2, spor.
Je-li $y>j\ge\ell$, nejvyšší pozice $\ell+j$ leží v okně $t-1$, takže $(t-1)y\le\ell+j<2y$, tedy $t<3$, spor.
(ii) Nechť $j<\ell$ a $\ell\ge3g+2j+4$. Pak $a3^j+b=3^{\ell+j}+3^{\ell-1}+L$ s $0<L=c3^j+(c+1)/3<3^{g+j+2}\le3^{\ell-1}$,
takže nosič (pozice nenulových cifer) leží v $[0,g+j+1]\cup\{\ell-1,\ell+j\}$. Nechť $v$ je jeho nejnižší pozice
($v\le g+j+1$). Pak $v$ je nejnižší pozice nosiče $B$ a všechna $v+iy$ ($i<t$) leží v nosiči. Nejvyšší pozice je
$\max\mathrm{supp}\,B+(t-1)y=\ell+j$ a $\max\mathrm{supp}\,B<y$, odkud $ty>\ell+j$ a $v+(t-1)y>2(\ell+j)/3>g+j+1$. Tedy
$v+(t-1)y\in\{\ell-1,\ell+j\}$, a v obou případech $y\le(\ell+j)/2$.
- Je-li $v+(t-1)y=\ell-1$, pak $v+(t-2)y=\ell-1-y\ge(\ell-1)/2>g+j+1$ a $v+(t-2)y<\ell-1$, takže v nosiči neleží, spor.
- Je-li $v+(t-1)y=\ell+j$, pak $v+(t-2)y=\ell+j-y\ge(\ell+j)/2>g+j+1$, takže musí být $\ell-1$, a tedy $y=j+1$. Pro $t=3$
  z toho plyne $\ell=v+j+2\le g+2j+3$, spor. Pro $t\ge4$ leží $v+(t-3)y=\ell-j-2$ v intervalu $(g+j+1,\ell-1)$, spor. ∎
(Opraveno ještě před zápisem výsledku: první verze předpokládala $v=0$, což pro $j=0$ neplatí, protože $a+b\equiv0\pmod3$.)

Pro člena s $\ell\ge3g+4$ to vylučuje identitu s $B<3^y$ pro všechna $j\le(\ell-3g-4)/2$ a pro všechna $j\ge\ell$, ne však
pro $j$ mezi nimi. Případ
$B\ge3^y$ (přenosy) důkaz nepokrývá, a právě ten nastává ve všech nalezených případech. Prohledávání (`hitmargin.py`: $B<3^8$,
$t\in\{3,5,7,9,27,81\}$, $y<40$) našlo 104 členů rodiny s identitou $a3^j+b=B\cdot D_t(y)$ a **všichni mají $B\ge3^y$**, takže
se na ně Tvrzení 3 nevztahuje (instance z §2 má $y=2$, $B=37$). Kontrola `check_prop3.py` nenašla žádné řešení s $B<3^y$, je tedy
prázdná. Žádný z 104 členů s mezerou $\ell\ge2\ell_{r-1}+2$ nemá kladnou rezervu; všechny členy s kladnou rezervou jsou husté
a periodické (`OBSERVATION`). Oponent I uvádí silnější mez $\ell\le2g+j$ (nepřezkoumáno). Otevřený zůstává případ
$B\ge3^y$ pro členy s mezerou.

## 4. Data: poklesy za hranicí tabulky (EXP-0014, H-0011 T1)

Mechanismus poklesů v tabulce je řetězec malých dělitelů a odečtení 1 (`tree.py`). Například pro $r=2$, $\ell=6$, $k=13$:
$N-1=3\cdot4\cdot X$ a dál opakovaně $\cdot3$, $\cdot2$, $+1$. Prohledávání `ubsearch.py` hledá právě takové rozklady až
k tabulce, s prořezáváním podle Selfridgovy meze. Na známých poklesech najde přesnou cenu v 93–95 % případů, i když tabulku
zkrátíme na $4\cdot10^3$ až $4\cdot10^7$. Výsledek testu T1 (`experiments/EXP-0014-family-onset-scan/`, 797 členů s $r\le4$, $k\le40$, asi 3 CPU-h): žádný
pokles při $k\ge2\ell+2r+2$. Největší poslední pokles leží 3 pod tímto prahem (pro $r=4$ až $k=2\ell+7$), v rozsahu
tedy nástup asi $2\ell+O(r)$ (`OBSERVATION`). H-0011 tím zachráněná není, protože ji vyvrací konstrukce z §2 s $r=72$. Ta
potřebuje velké $r$ ($s(b)=r+2$ musí převýšit cenu levných činitelů), kam sken nedosáhne.

## Verdikt

**Outcome A** (pro bod 1 a pro rodinu bez omezení exponentů): obecná identita poklesů s lichými děliteli a přesné $F$ pro
prvočíselné $a$ (obojí v Leanu) a explicitní člen rodiny, na kterém (L1) padá pro všechny prakticky představitelné konstanty.
Otevřená zůstává verze pro členy s mezerou, kterou potřebuje Věta 7. Pro ni máme částečnou překážku (Tvrzení 3) a data.
