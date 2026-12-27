# Atlas II C · nezávislá oponentura rozšíření z auditu Atlasu II

27. prosince 2026 · oponovaná revize [PR #33](https://github.com/Polik9000/integer-complexity-lab/pull/33),
SHA `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` (větev `research/atlas2-independent-audit`) · tato větev
`research/atlas2-audit-extensions` je odvozena přímo z této revize.

Jde o další AI oponenturu, nikoli o lidskou recenzi. Původní výzkum ani soubory auditu jsem neměnil. Vše nové je
v této složce. Výsledky PR #37 a #38 jsem v první fázi nečetl. Tento posudek byl uložen samostatným commitem dřív,
než jsem je otevřel. Jejich vliv popíše až samostatný dodatek `DODATEK-PR37-38.md` v pozdějším commitu.

Píšu $C(n)=\|n\|$, $L_j(n)=C(3^jn)-3j$, $C_*=\min_j L_j$, $K$ pro první index minima, $\Delta=C-C_*$,
$\delta(n)=C(n)-3\log_3 n$, $e=\delta(2)=2-3\log_32$, $s$ pro součet ternárních cifer, $U$ pro nestabilní čísla
a $F_1=\{n: C(3n)<C(n)+3\}$. $F(a,b)$ je cena cest z `Atlas/Affine.lean` (konstruktory `stop`, `plus`, `times`).

## Verdikty

| # | Oponované tvrzení | Verdikt | Status podle CLAUDE.md | Na čem závisí |
|---|---|---|---|---|
| 1 | $\#U(X)\ge\exp((1/\ln2-\varepsilon)(\ln\ln X)^2)$ pro každé $\varepsilon>0$ a velká $X$; totéž pro $F_1$ | **CORRECT** pro $U$. **CORRECT WITH MINOR CORRECTIONS** pro $F_1$: chyběl důkaz rovnosti $F(1,x)=s(x)$, doplnil jsem ho i v Leanu. | `PROVEN` (ruční důkaz, nyní dvakrát rekonstruovaný AI). Krok s Lemmatem P a $F(1,x)=s(x)$ jsou `FORMALLY VERIFIED`. Celek není formalizován. | Explicitní afinní práh (T0031 Důsl. 2, R-0308), věta W, pro $F_1$ i Lemma 2.2′. Přes W také `LITERATURE`: Altman 2015 Thm 4.10, Altman–Zelinsky 2012 Thm 1.6. Znění obou vět jsem ověřil v PDF se shodným otiskem. |
| 2 | $\sup_{\delta(n)<4{,}75}(\log_2s(n)-\delta(n))=c_5=7-243+3\log_3N_5$, dosaženo v $N_5$ | **CORRECT, CONDITIONAL** | `COMPUTATIONALLY VERIFIED` podmíněně: `LITERATURE` (tytéž dvě věty) a jediná implementace konstrukce pokrytí (`cover.py`). Mez vyhodnotily dvě nezávislé implementace. $C(N_5)\le243$ je `COMPUTATIONALLY VERIFIED` (`certificates/verify.py`). Dolní mez $C(N_5)\ge243$ plyne ze stejného výpočtu a má jeho status. | Úplnost pokrytí `alt5` nad tabulkou. Testováno do $10^8$, za ní ji zaručuje jen Altmanova věta a správnost `cover.py`. |
| 3 | Minima předepsaných vzorů (30 přesných, 4 jen prefix) | **CORRECT, nejde o nový výsledek** | Beze změny: `COMPUTATIONALLY VERIFIED` z dřívějších B-6 certifikátů (R-0312, R-0313, R-0327, R-0332, R-0335 až R-0337, R-0345). Audit a tato oponentura přidávají nezávislé křížové kontroly. | Pokrytí `alt5` jako v bodě 2 a tabulka do $4\cdot10^9$. Tu jsem potvrdil třetí implementací. |
| 4 | `AllHeads.lean`: $F(a,(a+1)/3)\ge C_*(a)+3$ pro $a=27t+11$, $t>0$, tedy pro všechny členy rodiny s libovolným počtem pozic | **CORRECT** | `FORMALLY VERIFIED` (znovu přeloženo, axiomy pouze `propext`, `Classical.choice`, `Quot.sound`). Ruční důkaz pro všechna $r$ už existoval (T0056, Důsledek P). | Lemma P (`Path.plus_three`) v původním stromu |
| 5 | Opravená redukce `DomainMargin` → mocninný počet $U$ (`repair.py`) | **CORRECT jako implikace**. Premisa je otevřená. | Implikace `FORMALLY VERIFIED`. Premisa není dokázána ani vyvrácena, nemá ani status `CONJECTURE`. Sourozenecké redukce s triviálním filtrem mají dál nesplnitelnou premisu (`FORMALLY VERIFIED` v [Siblings.lean](Siblings.lean)). | Žádná nová matematika. Význam je jen podmíněný. |

V žádném bodě jsem nenašel protipříklad k tvrzení v uvedeném rozsahu. Kladné verdikty neznamenají novost:
bod 3 je opakované potvrzení, bod 4 formalizuje existující ruční důkaz.

## 1. Počet nestabilních čísel s koeficientem $1/\ln2$

**Tvrzení.** Pro každé $\varepsilon>0$ a všechna dost velká $X$ platí
$$\#\{n\le X: n\in F_1\}\ \ge\ \exp\big((1/\ln2-\varepsilon)(\ln\ln X)^2\big),$$
a protože $F_1\subset U$, platí totéž pro $U$. Předchozí evidovaný koeficient (R-0350) byl $e/\ln2\approx0{,}1547$.
Nový koeficient je $1/\ln2\approx1{,}4427$, tedy přibližně $9{,}33$krát větší. Řád $\exp(\Theta((\ln\ln X)^2))$
zůstává stejný.

### Vlastní rekonstrukce

Postup jsem sestavil sám z definic a teprve potom porovnal s textem auditu (PROOF-CHECK, oddíl „Doplnění auditu
k náčrtu T0031 137–139“).

1. **Rodina.** Pro množinu $E$ s $r\ge1$ pozicemi v $[3,\ell]$ s maximem $\ell$ položím
   $a=\sum_{i\in E}3^i+11$ a $b=(a+1)/3$. Pak $a=27t+11$ s $t\ge1$ a $b=9t+4$. Platí $s(a)=r+3$ a $s(b)=r+2$.
2. **Cena hlavy.** Pro $n$ s nejvyšší cifrou 1 na pozici $\ell$ dává Hornerovo schéma
   $C(n)\le 3\ell+s(n)-1$, protože $C(3^\ell)=3\ell$. Proto $C(a)\le3\ell+r+2$. Konstanta $+2$ v auditu je tedy
   správná. Jako kontrolu příčetnosti jsem prošel 3980 náhodně vybraných hlav s $a\le4\cdot10^9$ a nenašel
   porušení. Nejde o důkaz, ten je výše.
3. **Rezerva cest.** $F(a,b)\ge C_*(a)+3$. Stačí ověřit předpoklady `Path.plus_three`: $3b=a+1$,
   $3\nmid b$, $b>2$ a $b-1=3(3t+1)$ není tvaru $3^\rho U$ s $U\le2$, protože $3\nmid 3t+1\ge4$. To je přesně
   `Audit.residue` a `Audit.allHeads`. Audit vede v textu ekvivalentní argument přes $\gcd(a,b)=1$.
   Stabilitu hlavy ani mezery mezi pozicemi tento krok nepotřebuje.
4. **Parametry.** $L=\lfloor\log_3X\rfloor$, $\ell=\lfloor L/8\rfloor$, $k=6\ell$, $r=\lfloor\theta\log_2L\rfloor$
   pro pevné $0<\theta<1$. Pak $N=a3^k+b<2\cdot3^{7\ell}+3^\ell<3^{7\ell+1}\le X$.
5. **Stabilní hlava.** Kdyby $C(N)\le3k+C(a)+2$, bylo by
   $\delta(N)\le C(a)+2-3\log_3a<r+4$, neboť $a>3^\ell$. Afinní věta s explicitním prahem při $\Lambda=r+4$
   vyžaduje
   $$k\ \ge\ 2\lceil2^{\Lambda+2}P(\Lambda)^2\rceil+V_W(\Lambda+1)+3\log_3(b+1)+\log_3(a+b)+3 .$$
   První dva členy jsou $2^{r+O(\log r)}=L^{\theta+o(1)}=o(\ell)$. Zbytek je nejvýše $3\ell+(\ell+1)+3$. Práh je
   tedy $4\ell+o(\ell)<6\ell=k$ a platí $C(N)=3k+F(a,b)\ge3k+C_*(a)+3=3k+C(a)+3$, spor. Proto
   $C(N)\ge3k+C(a)+3$. Zároveň
   $3N=a(3^{k+1}+1)+1$ stojí nejvýše $C(a)+3k+5<C(N)+3$, takže $N\in F_1$.
6. **Nestabilní hlava.** Počítám přímo $a\in U$, $a<3^{\ell+1}$.
7. **Prostost.** Obrazy z bodů 5 a 6 leží v disjunktních intervalech ($a<3^{\ell+1}\le3^{7\ell}\le N$).
   Z $N$ se získá $a=\lfloor N/3^k\rfloor$, protože $b<3^\ell<3^k$, a z $a$ se přečtou pozice. Různé množiny dávají
   různá čísla. Počet množin je $\binom{\ell-3}{r-1}$ a
   $$\ln\binom{\ell-3}{r-1}\ge(r-1)\ln\frac{\ell-3}{r-1}=\Big(\frac{\theta}{\ln2}+o(1)\Big)(\ln L)^2,\qquad \ln L=\ln\ln X+O(1).$$
   Volba $\theta$ blízko 1 dává tvrzení pro $U$.

**Varianta pro $F_1$.** Nestabilní hlavy z bodu 6 nemusí ležet v $F_1$. Audit proto vybírá menší pozice
v $[3,\lfloor\ell/10\rfloor]$ a dokazuje stabilitu hlavy $a=3^\ell+c$, kde $s(c)=r+2$ a $c<3^{\ell/10+1}$:

* Pro všechna $j$ je $\delta(3^ja)\le\delta(a)<s(c)=r+2$, a tedy $\delta_{st}(a)<r+2$.
  Lemma 2.2′ dává $K(a)\le V_W(r+2)=2^{r+O(\log r)}=o(\ell)$.
* Pro $j\le K(a)$ použiji afinní větu s hlavou 1, posunem $3^jc$ a exponentem $\ell+j$. Práh je nejvýše
  $4(\ell/10+j+2)+o(\ell)<\ell$. Proto $L_j(a)=3\ell+F(1,3^jc)$.
* **Doplněný krok.** Audit tvrdí $F(1,3^jc)=s(c)$ bez důkazu. Platí obecně $F(1,x)=s(x)$. Horní mez dává
  ciferná cesta (`pure`). Dolní mez se dokáže indukcí po cestě. Krok `plus` užívá $s(x+y)\le s(x)+s(y)$
  a $s(x)\le C(x)$ pro $x\ge1$ (`sa`, `sC`). Krok `times` má při hlavě 1 nutně $u=c=1$ a
  $s(3^\rho y)=s(y)$ (`sp`). Formálně jde o `Review.F_one` v [HeadOne.lean](HeadOne.lean), axiomy pouze
  `propext`, `Classical.choice`, `Quot.sound`.
* Tedy $L_j(a)=3\ell+s(c)$ pro všechna $j\le K(a)$. Kdyby $K(a)>0$, muselo by být $L_{K(a)}(a)<L_0(a)$.
  Proto je $a$ stabilní a bod 5 dává $N\in F_1$ pro každý člen podvýběru. Počet
  $\binom{\lfloor\ell/10\rfloor-2}{r-1}$ má stejný vedoucí člen.

### Závislosti a jejich stav

* Afinní věta s explicitním prahem je ruční důkaz (T0031 Důsl. 2, R-0308), rekonstruovaný v PR #33
  (PROOF-CHECK, „Afinní věta“). Formálně existuje jen eventuální verze `affine` bez prahu. Pro tento výsledek
  je explicitní práh nezbytný, protože $k$ musí být lineární v $\ell$ a $r$ roste.
* Věta W a $V_W$ jsou ruční důkazy postavené na Altman 2015 Thm 4.10 a Altman–Zelinsky 2012 Thm 1.6.
  Znění Thm 4.10, Thm 2.9 a Def. 2.8 jsem přečetl v arXiv:1310.2894 (SHA-256 `fd855da5…1dfe`) a Thm 1.6
  v arXiv:1207.4841 (`5ee225ff…4137`). Otisky souhlasí s BIBLIOGRAPHY. Celé důkazy v článcích jsem nepřepočítával.
* Lemma P a jeho důsledek pro rodinu jsou formální.

### Proč právě $1/\ln2$ a co z toho neplyne

Počet roste jako $\binom{\ell}{r}$ a $r$ omezuje práh $2^{r+O(\log r)}\le c\ell$. Odtud $r\lesssim\log_2L$
a koeficient $1/\ln2$. Báze 2 ve W je ostrá (R-0329). Překonat $1/\ln2$ by tedy vyžadovalo práh, který
nevychází z W, nebo jinou rodinu. Bariéra $1{,}524$ z T0028 (Tvrzení 6) se týká staršího prahu
$2^{\Lambda/e}$. Pro metodu s $\kappa_W$ ji nelze citovat jako horní mez. Obecná bariéra T0008 omezuje každou
metodu, která vynucuje $\delta=O(\ln\ln X)$, na $\exp(O((\ln\ln X)^2))$. Výsledek nic neříká o hustotě $U$.

**Návrh opravy textu auditu.** Do kroku stability doplnit $F(1,x)=s(x)$ s odkazem na `Review.F_one`.
U bodu 2 uvést vzorec $C(n)\le3\ell+s(n)-1$ výslovně.

## 2. Přesná konstanta H-0010 do defektu $4{,}75$

**Tvrzení.** Pro všechna $n$ s $\delta(n)<4{,}75$ platí $\log_2s(n)-\delta(n)\le c_5$. Rovnost nastává
v $N_5=2^{15}(3^{10}+1)(3^{20}+1)(3^{40}+1)=82024788684617382726280562119678361600$, kde $s(N_5)=128$ a
$C(N_5)=243$. Konstanta je $c_5=2{,}391885156050858991041524875182\ldots$

### Co jsem nezávisle ověřil

1. **Vstupy pokrytí.** Ze znění AZ Thm 1.6 a Altmanovy Def. 2.8 jsem nad vlastní tabulkou znovu spočítal
   $B_{0,95}$ (16 vůdců) a $T_{0,95}$ (19 čísel). Obě množiny přesně souhlasí s `cover.py`. Konstrukce pokrytí
   v `cover.py` odpovídá případům (1)–(5) důkazu Thm 4.10, včetně $i+j=k+2$ pro součiny. Úpravy `cover.py`
   (vyřazení konstant, které nejsou vůdci nebo mají špatnou cenu, a vyřazení samostatného součinu s faktorem 3)
   jsou bezpečné. Efektivní reprezentace vůdce konstantní dvojicí vyžaduje, aby konstanta byla tento vůdce,
   a součiny ve větě 2.9 mají za činitele jen vůdce.
2. **Úplnost pokrytí** ([covercheck.py](covercheck.py)). Pro každou dvojici jsem vyjmenoval všechny body
   do $X$. Každý vůdce $N\le X$ s $\delta(N)<k\alpha$ (přesný celočíselný test) dostal cenu rovnou $C(N)$
   z tabulky. Žádný bod nebyl levnější než tabulka. Pro $X=10^8$ a `alt5` jde o 85 516 920 bodů a 3 856 610 vůdců,
   bez jediného chybějícího. Totéž platí pro `alt2`–`alt5` při $10^6$ a pro `alt4`, `alt5` při $10^7$.
3. **Vyhodnocení meze** ([ubound.py](ubound.py)). Je napsáno ze znění, ne podle `sharp.py`. Větví vždy
   proměnnou s nejmenším počtem posunů. Kritická rozhodnutí počítá na 80 cifer a remízu s $c_k$ přijme jen
   přes celočíselnou identitu. Výsledek pro `alt5` je PASS: 3 332 898 uzlů, 12 remíz a 355 rozhodnutí ve vysoké
   přesnosti. Pro `alt2`–`alt4` zvlášť vychází $c_2,c_3,c_4$.
   **Negativní kontrola:** v režimu `strict`, který remízu nepřipustí, selže každý běh přesně v $N_k$ s cenami
   30, 61, 122 a 243.
4. **$C(N_5)=243$.** Horní mez je výraz s 243 jedničkami, který přijal `certificates/verify.py`
   ([N5-upper.json](N5-upper.json)). Pozměněnou kopii odmítl. Dolní mez plyne z bodu 3. Pokrytí obsahuje
   efektivní reprezentaci $N_5$, protože $3\nmid N_5$ a $\delta(N_5)\approx4{,}608<4{,}75$. Kdyby
   $C(N_5)\le242$, dala by tato reprezentace hodnotu o 1 větší než $c_5$ a běh by selhal.
   Dolní mez má proto stejný status jako celé tvrzení. Podle B-6 chybí ke statusu `COMPUTATIONALLY VERIFIED`
   kontrolor, který pokrytí sám znovu postaví. `ubound.py` tento soubor jen čte.
5. **Číselné hodnoty.** $c_5-c_4\approx2{,}25\cdot10^{-19}$ a $c_\infty-c_5\approx1{,}85\cdot10^{-38}$
   (R-0406). Extremální rodina $N_k$ zůstává extremální i v tomto rozsahu.

### Hodnocení

Výsledek je korektní za uvedených podmínek. Slabinou zůstává **jediná implementace konstrukce pokrytí
pro $k=5$**. Moje testy úplnosti dosahují jen do $10^8$, zatímco body $N_5$ mají 38 cifer. Druhá nezávislá
konstrukce pokrytí, třeba projektový `build.py` na úrovni s $\delta<4{,}75$, by výsledek posunula na
`COMPUTATIONALLY VERIFIED` ve smyslu B-6.

**Důsledky, které v auditu chybí, ale plynou elementárně:**
* H-0010 ($s\le2^{\delta+3}$) platí pro všechna $n<3^{107}$. Pro $\delta<4{,}75$ plyne z $c_5<3$. Jinak je
  $2^{\delta+3}\ge2^{7{,}75}>215>2\cdot107\ge s(n)$.
* Ostrá forma $s(n)\le2^{\delta(n)+c_5}$ platí pro všechna $n<3^{70}$, protože $2^{4{,}75+c_5}>141>140$.

Obojí je podmíněno stejně jako $c_5$. Dřívější R-0341 dává H-0010 pro $\delta<43e$, odtud pro $n<3^{97}$.
Zlepšení je tedy malé. Otázku konečnosti $\sup_n(\log_2s-\delta)$ (H-0010 pro neomezený defekt) výsledek neřeší.

## 3. Minima předepsaných vzorů

**Tvrzení auditu.** Pro 30 z 34 vzorů je nalezené minimum přesné. Pro vzory 12, 22, 31 a 111 jde jen o prefix.
Minima $K=1..8$ jsou 1, 3019, 1787, 10929, 3643, 38249, 249779, 217697 a minima $\Delta=2,3$ jsou 683 a 166571.
Minimum $\Delta=4$ leží v $[1081079,4721323]$.

### Srovnání s dřívějšími výsledky

Všechna tato čísla už v RESULTS.md jsou: R-0312, R-0313, R-0327, R-0332, R-0335, R-0336, R-0337 a R-0345.
Mají status `COMPUTATIONALLY VERIFIED` z B-6 certifikátů na úrovních 41–44 dvou implementací (T0020).
Audit je **znovu potvrdil jinou cestou**: doslovnou Altmanovou konstrukcí s $\alpha=0{,}95$ místo pravidel
`build.py` a novým algoritmem pro ocasy. Přímo nové jsou jen triviální jednoprvkové vzory (1), (2), (3).
Titulek „nově potvrzená minima“ je přesný jen ve smyslu „nezávisle znovu potvrzená“.

### Moje nezávislé kontroly

* [patscan.c](patscan.c), vlastní program nezávislý na `tails.py`. Pro všech 30 přesných vzorů, minima
  $K=1..8$ a tvrzení „$\Delta<d$ pod $X$“ prochází všechna $n$ do 93 019 847. Kontroluje, že u každého
  menšího $n$ jsou viditelné všechny potřebné sloupce, že žádné menší $n$ nemá viditelně tentýž vzor a že
  svědek ho má. Výsledek je 0 výjimek za 5,4 s. Minimalita přesných vzorů tedy plyne přímo z tabulky.
  Žádný menší kandidát nepotřebuje důkaz skrytého poklesu.
* [tailcert.py](tailcert.py), vlastní certifikát ocasu nad pokrytím `alt5`. Certifikoval 37 svědků
  ($C_*(n)\ge v$, násobky 3 normalizuje přes $C_*(3m)=C_*(m)+3$). Pro tvrzení o $\Delta$ certifikoval
  všech 720 719 normalizovaných cílů pod 683, 166 571 a 1 081 079, tedy $C_*(n)\ge C(n)-d+1$.
* **Negativní kontroly.** Na tabulce zkrácené na $10^6$ projdou pravdivé hodnoty (33 zásahů za tabulkou)
  a podvržené $C_*(38249)\ge34$ je odmítnuto nalezením levnějšího sloupce $3^6\cdot38249$. Cíl
  $1081079:44$ je odmítnut jako mimo rozsah pokrytí, protože potřebný defekt $5{,}04$ přesahuje $4{,}75$.
  To je přesně otevřený případ R-0345. Patscan odmítne podvržená minima `2:684` a `K:8:217698`.

**Verdikt:** CORRECT. Status zůstává beze změny. Kontroly ocasu jsou podmíněny pokrytím `alt5` jako v bodě 2.
Pro samotné vzory to není nová slabina, protože dřívější certifikáty stojí na jiných pokrytích.

## 4. Zobecnění formálního odhadu ceny cest T0056

`AllHeads.lean` dokazuje tři věty:

* `residue`: $a=27t+11$, $t>0$ ⇒ $C_*(a)+3\le F(a,(a+1)/3)$,
* `allHeads`: totéž pro každý člen rodiny s `Asc 3 es` a $3\le\ell$, tedy pro libovolné $r$ (pozice nemusí
  být menší než $\ell$, což je zde neškodné zobecnění),
* `dichotomy`: hlava je nestabilní, nebo existuje $k_0$, od kterého je $3^ka+b\in F_1$ pro všechna $k\ge k_0$.

Vše jsem znovu přeložil proti buildu PR #33 bez varování a bez `sorry`. Axiomy jsou pouze `propext`,
`Classical.choice` a `Quot.sound`. Výpočetní kontrola: dynamické programování pro $F$ (`fpath.py` z T0056) nad
mou tabulkou dává pro $t=1..400$ minimum $F-C_*=3$, dosažené 11krát. Pro $t=0$ ($a=11$) je hodnota 2, takže
podmínka $t>0$ je nutná a odhad je těsný.

**Význam a originalita.** Ruční důkaz pro všechna $r$ existoval (T0056, Důsledek P, `PROVEN`). Formálně byla
dosud jen $r\in\{1,2\}$. Nová je formalizace pro všechna $r$ a čistší formulace přes kongruenci
$a\equiv11\pmod{27}$. Matematicky jde o krátký důsledek `Path.plus_three`. `dichotomy` je bodová a neuniformní
($k_0$ závisí na $a$). Pro počítání tedy sama nestačí, potřebuje explicitní práh z bodu 1.

## 5. Opravené formální implikace a jejich skutečný význam

**Co je dokázáno.** `repair.py` vytvoří kopii `L1StarAt` s doplněnou podmínkou `3 ≤ l` (`DomainMargin`)
a stejné důkazy `domain_count` a `domain_power`. Ty jsem znovu přeložil (SHA-256 vygenerovaného souboru
`fb455602…b193`). Implikace zní: platí-li pro pevné $G\ge1$ a lineární $P(\ell,r)=c_1(r+1)+c_0(\ell+1)$
rezerva $C(N)\ge3k+C(a)+3$ v **jediném** bodě $k=P(\ell,r)$ pro **každý** člen rodiny s mezerami $\ge G$,
pak $\#U(X)\ge(X/B)^{1/A}$ pro konstanty $A,B$. Důkaz je správný a formální. Původní premisa byla
nesplnitelná kvůli členu $\ell=0$ ($a=12$, $b=4$). Oprava ji odstraňuje a call site používá
$\ell=G(3+2n)+1\ge4$.

**Co dokázáno není.** Premisa je otevřená a podstatně silnější než vše, co je v repozitáři dokázáno:

* Mocninný počet potřebuje $2^{\Theta(\ell)}$ členů, tedy $r\asymp\ell/G$ pozic. Při stabilní hlavě je pak
  $\delta(N)$ až řádu $r$ a dokázaný afinní práh je $2^{r+O(\log r)}$, exponenciální v $\ell$. Premisa
  vyžaduje lineární práh. Právě mezera mezi exponenciálním a lineárním prahem je otevřený problém, který
  formalizace přesouvá do předpokladu. Lineární práh je doložen jen pro $r\le2$ (T0056), podmíněně
  správností konečného pokrytí.
* U nestabilní hlavy premisa vyžaduje $F(a,b)\ge C(a)+3$. Lemma P dává jen $F(a,b)\ge C_*(a)+3$. Při
  $\Delta(a)\ge1$ je to silnější požadavek. Nestabilní hlavy přitom vůbec není potřeba pokrývat rezervou,
  stačí je započítat přímo. Formulace typu `Dichotomy` je proto přirozenější a slabší.
* Protipříklad jsem nenašel ([heads.py](heads.py), výstup [heads.txt](heads.txt)). Mezi 90 111 členy
  s $3a\le4\cdot10^9$ je 5019 viditelně nestabilních hlav. Nejmenší mezera mezi pozicemi je u nich 1 (4903×),
  2 (111×) nebo 3 (5×). Zda větší $G$ nestabilní hlavy vyloučí, z těchto dat nelze poznat. U deseti nejmenších s $a<217697$ vyšlo
  přesné $F-C(a)\in\{4,5,7\}\ge3$. Hlavy s $r=1$ pro $\ell=3..19$ jsou viditelně stabilní. Jejich rezerva
  klesá na 1 při $k=\ell-1$ ($\ell=7..10$) a na 2 i při $k\ge\ell+1$ pro malá $\ell$ (např. $\ell=3$, $k=5$;
  $\ell=7$, $k=8$), teprve potom se ustálí na 3. Premisa proto vyžaduje dost velké konstanty $c_0,c_1$.
  Pro $\ell\ge10$ tabulka už žádné $k\ge\ell+1$ neobsahuje.

**Sourozenecké redukce.** `l1star_count_sub` (SubCount.lean) a `dichotomy_count_sub` (Dichotomy.lean) mají
starou doménu bez `3 ≤ l`. S filtrem, který vždy vrací `true`, jsou jejich premisy nesplnitelné stejným
členem $\ell=0$. V Dichotomy navíc nepomůže disjunkce s nestabilitou, protože 12 je stabilní. Dokazují to
`Review.subcount_true_impossible` a `Review.dichotomy_true_impossible` v [Siblings.lean](Siblings.lean).
Samotné věty chybné nejsou. Uživatel ale musí volit filtr, který malá $\ell$ vylučuje.

**Návrh opravy.**
1. Doplnit `3 ≤ l` i do `L1StarOn` a do premisy `dichotomy_count_sub`, nebo kvantifikovat jen přes skutečně
   konstruované členy (`goodBlk`).
2. U všech tří redukcí v RESULTS uvést, že jde o podmíněné implikace s otevřenou premisou. Přidat i odkaz na
   to, že dokázaný práh je exponenciální v $r$.
3. Preferovat formulaci s nestabilní hlavou jako alternativou (`Dichotomy`). Je slabší a pro počet stačí.

## Originalita a publikační potenciál

* **Bod 1** je nejzajímavější. V projektu byl $1/\ln2$ už předjímán: T0028, Pozn. 5, jen podmíněně na H-0010,
  a T0031 jako nerecenzovaný náčrt. Audit ho dovedl k úplnému nepodmíněnému důkazu a zjednodušil přes Lemma P
  bez požadavku na mezery. V Altman–Arias de Reyna 2025 (arXiv:2111.00671v6, otisk souhlasí s BIBLIOGRAPHY)
  jsem kvantitativní počet nestabilních čísel nenašel. Jejich věty 1.18 a 1.20 se týkají stability čísel
  $b(a3^k+1)3^\ell$, ne počtu. Úplnou rešerši priority jsem nedělal. Publikační hodnota: vhodné jako věta
  v článku o počtech a úsecích nestability, který audit navrhuje jako druhý text. Samostatný článek by to
  neuneslo, protože řád $\exp(\Theta((\ln\ln X)^2))$ se nemění a hustota zůstává otevřená. Doporučuji uvést
  i variantu pro $F_1$ a vysvětlit, proč je $1/\ln2$ stropem metody.
* **Bod 2** je solidní, ale inkrementální rozšíření T0059. Hodí se jako tabulka a poznámka v textu o W
  a H-0010, ne jako samostatný výsledek. Publikovat jej doporučuji až s druhou implementací pokrytí.
* **Bod 3** není nový. Má hodnotu jako replikace.
* **Bod 4** je formalizační příspěvek, matematicky krátký.
* **Bod 5** je poctivá formální redukce. Publikovatelná je jen jako podmíněná věta s jasně označeným
  otevřeným předpokladem.

## Doporučené další kroky

1. Druhá nezávislá konstrukce pokrytí pro $\delta<4{,}75$, například projektový `build.py` na vyšší úrovni,
   a kontrolor, který pokrytí sám staví. Tím by bod 2 splnil B-6.
2. Formalizovat explicitní afinní práh, nebo aspoň jeho tvar pro hlavu 1. Spolu s `Review.F_one` a
   `allHeads` by tím byla formální celá konstrukce bodu 1 kromě W.
3. Opravit domény sourozeneckých redukcí podle bodu 5.
4. Otevřený konec u 1 081 079 by vyžadoval pokrytí s $\delta\ge5{,}04$, tedy úroveň $k=6$ při $\alpha=0{,}95$.
   To je mimo rozumný rozpočet. Podle CLAUDE.md by to vyžadovalo plán a souhlas.
