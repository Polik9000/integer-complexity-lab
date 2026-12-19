# Co dává B a co plyne pro H-0004

[Závěry](REPORT.md) · [Hlavní důkaz](PROOF.md) · [Přenos B](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/TRANSFER.md) · [Překážka B](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/BARRIER.md) · [Audit D2, §§6–10](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/REPORT.md)

Přebytky $A(k)=C(M_k)-2k$, $B(k)=n+H(k)-4$ a vrstvy značíme jako v hlavním důkazu. Níže jsou obecné matematické kroky `PROVEN`, výsledky konečných průchodů `COMPUTATIONALLY VERIFIED` podle [protokolu](REPRODUCE.md). Části 1–4 a 5 jsou dvě samostatné cesty. Žádná z nich není předpokladem hlavní věty.

## 1. Dvě rodiny horních výrazů

Pro $i=0$ jsou počátky $2,3$ s přebytky $-1,0$. Pro $i=1$ přidáme jednotlivě ověřené stromy pro $20,\ldots,69$. Označme jejich přebytky $c_i(k)$ s hodnotou $+\infty$ mimo počátky. Minimum v příslušné gramatice splňuje

$$
 G_i(k)=\min\left(c_i(k),\min_{\substack{p=2,3\\ \lfloor k/p\rfloor\ge2}}
 [G_i(\lfloor k/p\rfloor)+p-1+(k\bmod p)]\right).
$$

To je rozklad podle posledního kroku. Každý strom je legální podle (2) hlavního důkazu. Zahrnutí rodin dává $A\le G_1\le G_0\le B$. V popisu EXP-0009 se samostatnými přírůstky lze po násobení $p$ nahradit $pq+p$ cestou $p(q+1)$ s úsporou $p-1$. Z 1 se začíná nejdříve ve 2 nebo 3 za cenu alespoň dostupného počátku. Dva přírůstky z 2 lze zlevnit zdvojením a 3 získat přírůstkem z 2. V archivu $c_1(v+1)\le c_1(v)+1$ pro $20\le v<69$ a $c_1(69)=B(69)$. Úvodní přírůstky proto pohltí další počátek, na konci archivu lze přejít na binární cestu. Opačný převod jen rozepíše cifry. Přepočet D2 porovnal varianty pro všechna $2\le k\le262143$.

| $r$ | $\#S_r$ | $G_0<B$ | $G_1<B$ | $G_1=B$, tedy horní mez pro $E_r$ |
|---:|---:|---:|---:|---:|
| 3 | 28 | 0 | 25 | 3 |
| 4 | 165 | 23 | 152 | 13 |
| 5 | 1 001 | 199 | 939 | 62 |
| 6 | 6 188 | 1 582 | 5 895 | 293 |

V $S_3$ zůstávají u $G_1$ čísla 262, 268, 274. Klesající podíly nevyřešených případů jsou `OBSERVATION`. U $131227$ dává nejvýše pět ztrojení přebytek 20 a šest už 19. Předpony 1030 a 1042 mají stejnou délku, váhu i zbytek modulo 3 a obě $G_1=B$. Připojením bitu 1 se u 2061 ušetří dva listy, u 2085 žádný. Rozhodnutí vyžaduje více informací o podílech. Minimum v těchto rodinách neposkytuje dolní mez na $C$.

## 2. Přenos přes předpony

Nechť $\nu$ je zákon vedoucí jedničky a dalších nezávislých bitů s pravděpodobností jedničky $1/3$. Pro libovolnou množinu slov uzavřenou na neprázdné předpony označme členství předpony délky $m$ událostí $F_m$, jejich průnik $F_\infty$ a váhu $r$ na $3r$ bitech událostí $J_r$. Patří sem rovnost $A=B$ i neúspěch každé z obou gramatik, přidáme-li slovo 1. Důvodem je přenos úspory na potomky.

Pro $m=3a,\ 1\le a\le r$ má konkrétní předpona s $j$ jedničkami poměr podmíněné a původní hmotnosti

$$
 R_j=\frac{\binom{3r-m}{r-j}3^{m-1}}{\binom{3r-1}{r-1}2^{m-j}},
 \qquad
 \frac{R_{j+1}}{R_j}=\frac{2(r-j)}{2r-m+j+1}
$$

na přípustných sousedních vahách. Nemožné váhy mají hmotnost nula. Maximum je při $j=a$, také když $r=a$. Rozepsáním faktoriálů dostáváme pro každou nadmnožinu $F_{3a}\subseteq L$ rozhodnutou prvními $3a$ bity

$$
 \nu(F_{3r}\mid J_r)\le R(r,a)\nu(L),\qquad
 R(r,a)=\prod_{x=r-a+1}^r f(x),\qquad
 f(x)=\frac{9x(2x-1)}{2(3x-1)(3x-2)}. \tag{B1}
$$

Rozdíl $f(x)-f(x+1)$ má po vynásobení oběma jmenovateli čitatel $162x^2+18x-36>0$ pro $x\ge1$. Pro pevné $a$ tedy $R(r,a)$ klesá k jedné. S $L=F_{3a}$ a pak $a\to\infty$ vychází horní směr

$$
 \limsup_{r\to\infty}\nu(F_{3r}\mid J_r)=\nu(F_\infty). \tag{B2}
$$

Pro druhý směr položme $p_r=\nu(J_r)$, $Z_N=\sum_{r\le N}\mathbf1_{J_r}$, $D_N=\mathbb E Z_N$, se součty od $1$. Při dané váze je pravděpodobnost jedničky na první pozici rovna $1/3$ i bez vynucení počátečního bitu. Proto $p_r$ je binomická hmotnost modu z $3r$ pokusů, alespoň $1/(3r+1)$. Tedy $D_N\to\infty$. Pro $s<r$ má společná událost hmotnost $p_sp_{r-s}$ nezávislostí nového úseku, takže $\mathbb E Z_N^2\le D_N+2D_N^2$.

Pro pevné $m$ jdou poměry hmotností každé předpony k jedné, přímo z binomického vzorce. Tedy $\mathbb E(\mathbf1_{F_m}Z_N)/D_N\to\nu(F_m)$ jako vážený průměr. Při náhradě $F_m$ průnikem je chyba nejvýše $\sqrt{(2+1/D_N)\nu(F_m\setminus F_\infty)}$ podle Cauchyovy nerovnosti. Pro $m\to\infty$ mizí stejnoměrně ve velkých $N$. Jelikož $F_\infty\subseteq F_{3r}$, je dolní limita průměrů $\sum_{r\le N}p_r\nu(F_{3r}\mid J_r)/D_N$ alespoň $\nu(F_\infty)$. Limsup jednotlivých podílů je alespoň stejná. To dokazuje (B2).

Obecné nahrazení limsup limitou je `REFUTED`. Podle Stirlingova vzorce $p_r=O(r^{-1/2})$. Vyberme rostoucí $r_i$ se $\sum_i p_{r_i}<1/2$. Odřízněme všechny předpony, které v délce $3r_i$ zasáhnou $J_{r_i}$, i jejich potomky. Zbývající strom má $\nu(F_\infty)>1/2$, ale podmíněný podíl je podél $r_i$ nulový.

## 3. Proč platí hranice 883

Pro předponu $v$ držíme přebytky $a_i$ konkrétních stromů na $q_i=\lfloor v/3^i\rfloor$, $0\le i\le J$, kde $q_J\ge2$. Inicializujeme $a_i=G_1(q_i)$ a ponecháme jen $a_0=B(v)$. Položme $t_i=q_i\bmod3$ a $g_i=a_{i+1}+2+t_i-a_i\ge0$ pro $i<J$. Při připojení bitu $x_0$ k $v$ dává dělení třemi

$$
 x_{i+1}=\lfloor(2t_i+x_i)/3\rfloor,\quad
 q'_i=2q_i+x_i,\quad t'_i=2t_i+x_i-3x_{i+1}.
$$

Každý $x_i$ je bit. Začneme $a'_J=a_J+1+x_J$. Směrem nahoru volíme levnější z binárního prodloužení $a_i+1+x_i$ a návratu přes trojku $a'_{i+1}+2+t'_i$. Rozdíl druhé ceny proti první při $s_i=a_i+1+x_i-a'_i$ je

$$
 e_i=g_i+t_i-2x_{i+1}-s_{i+1},\qquad
 s_J=0,\qquad (g'_i,s_i)=(\max(e_i,0),\max(-e_i,0)).
$$

Jen při $s_0>0$ máme přísné zlepšení celé nové předpony. Jinak znovu $a'_0=B(2v+x_0)$. Na rozhodnutí stačí zbytek modulo $3^J$ a vektor $g$. Po zkrácení na hloubku $j$ zůstanou každému reprezentantu jeho skutečné stromy na úrovních $0,\ldots,j$ včetně těch, které v minulosti využily hlubší podíly. Může ubýt příležitostí k budoucí úspoře. Sloučení s **celou** vahou proto dává nadmnožinu vhodnou pro (B1).

**Konečný vstup.** Začínáme u všech 18bitových předpon s $J=8$ a $q_8\ge19$. Zůstane 1 163 předpon o celkové hmotnosti $9488768/3^{17}$, s jednotlivými čitateli $2^{18-H(v)}$. V kroku $u=0,\ldots,120$ je jmenovatel $3^{17+u}$. Od hloubky 8 po 2 převedeme každý stav váhy $w$ s $2000000w<3^{17+u}$ o jednu úroveň výše. Před novým testem sečteme všechny příchody. Pro $u<120$ větvíme s čitateli $2w,w$ a kontrolujeme, že součet vyřazené a ponechané váhy je trojnásobek výchozí. [B](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/transfer.py) a [D2](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/audit_b.py) se shodují v 13 uložených bodech. D2 používá součty $\sum_{j<i}g_j$ a obnovuje změny z ternárních ciferných součtů. Po 2 479 710 přechodech zbývá 3 785 stavů s hmotností

$$
 P=W/3^{137},\qquad W=9037492703911616748410162715472499081323823867510512475908358016.
$$

Z (B1) plyne pro každé celé $r\ge46$ mez $E_r/\#S_r\le P R(r,46)$. [Přímá kontrola E](verify.py) dosazuje uvedené $W$ a nezávisle na součinu maximalizuje $P R_j$ přes všech 138 vah. V obou případech nastává maximum jen při $j=46$.

| $r$ | $\lfloor10^{12}P R(r,46)\rfloor$ | Porovnání s $1/25$ |
|---:|---:|---|
| 882 | 40 000 422 896 | nad |
| 883 | 39 999 177 210 | pod |
| 1 000 (D2) | 39 871 248 937 | pod |

Protože $R(r+1,46)/R(r,46)=f(r+1)/f(r-45)<1$, platí **$25E_r<\#S_r$ pro všechna celá $r\ge883$**. Jde o první úspěch této horní meze. O skutečném překročení hranice při 882 nevíme.

**Pokračování do nekonečna.** Při $J=1$ se $d=g_0$ mění jen při $t_0=1$, o $+1$ pro bit 0 a $-1$ pro bit 1. Z ostatních stavů se do 1 vstupuje s pravděpodobností alespoň $1/3$ na další krok, takže návštěv je skoro jistě nekonečně mnoho při pokračování bez zastavení. Jejich okamžiky určuje minulost před čtením aktuálního bitu. Opakovaným podmíněním mají vybrané bity původní nezávislý zákon. Pokus o přechod z 0 do $-1$ přesně odpovídá přísné úspoře $s_0=1$, po níž končíme. Pro $L>d$ má pravděpodobnost zasažení $-1$ před $L$ hodnotu $(2^{-d}-2^{-L})/(2-2^{-L})$ podle okrajů a rekurence $u_d=(2u_{d+1}+u_{d-1})/3$. Absorpci zaručí dost dlouhý běh nul v nezávislých skupinách bitů. Po $L\to\infty$ je pravděpodobnost úspěchu $2^{-d-1}$. Podle (B2) tedy s [koncovými daty](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/projection.json) vychází

$$
 \limsup_{r\to\infty}E_r/\#S_r\le
 \sum_{\text{stavy}} w(1-2^{-g_0-1})/3^{137}<38715/10^6 .
$$

Tento poslední faktor nelze bez dalšího použít na pevné vrstvě. Pro limsup je výsledek překonán hlavní větou, číselná hranice 883 si zachovává samostatný význam.

## 4. Kde záleží na okamžiku měření rozpočtu

**Druhé lemma výzkumu B o počtu ztrojení.** V obou gramatikách povolme všechny čistě binární cesty. U ostatních měřme $b$, počet ztrojení, při exponentu $v$ bezprostředně po posledním kroku se základem 3. Pro každé pevné celé $K\ge0$ povolme $b\le K+(H(v)-1)/10000$. Podíl exponentů na $S_r$ bez přísné povolené úspory má **kladnou limitu**. Toto zesílení výroku o liminf je již v závěru důkazu B. Pro menší rodiny s pevným stropem či stropem $o(H(v))$ tak dostáváme alespoň kladnou liminf, neboť lze zvětšit $K$ pro konečně mnoho malých vah.

**Kontrola důkazu.** Pro každý počátek $2\le s<128$ v §1 je $c_s\ge\lfloor\log_2s\rfloor-3$ a u mocnin dvou $c_s=B(s)$. Po $a$ dvojkách a $b$ trojkách je $s2^a3^b\le v<(s+1)2^a3^b$. Pro délku $L$ a součet přidaných cifer $D_*$ je přebytek alespoň $L-4+D_*$, jelikož $L-1\le\lfloor\log_2s\rfloor+a+2b$. Přísnost vyžaduje $D_*<H(v)$. Pro mocninu dvou je tak vyloučena, protože nulové cifry by vyžadovaly $b=0$ a počátek mocninu dvou. Koncové dvojkové kroky zachovávají rozdíl přesně.

Po vedoucí jedničce a $h\ge6$ nulách připojme $m$ bitů $W$, tedy $v=2^{h+m}+W$. Čistě binární cesty nešetří, protože počátky mají nejvýše sedm bitů. U cest končících trojkou jsou dvojkové cifry zprava
$z_i=\lfloor v/(2^i3^{j_i})\rfloor\bmod2$, kde $1\le j_0\le\cdots\le j_{a-1}\le b$ počítají trojky napravo. Pro $i\ge m$ příspěvek $W$ zmizí. V úseku se stejným $j$ čteme při klesajícím $i$ parity $\lfloor 2^{h+m-i}/3^j\rfloor$. Exponent je kladný z $s\ge2$ a $i<a$. Běh více než $2j$ nul by znamenal alespoň $2j$ zdvojení nenulového zbytku bez přenosu, což vylučuje $4^j>3^j$. Při $m\le M_0$ máme $b\le B_*=K+M_0+1$ a mezi $z_i$ nejvýše $M_0$ jedniček. V nejvýše $B_*$ úsecích tak pro $i\ge m$ dostaneme nejvýše $M_0+2B_*(M_0+B_*)$ bitů, zatímco $a-m\ge h-6-2B_*$. Po volbě $M_0$ lze tedy zvolit $h$ vylučující úspory pro všechny tyto krátké předpony.

Pro dlouhé předpony má $W$ nezávislé bity $x_i$ s parametrem $1/3$. Následující odhad platí i při $h=0$. Pro $m\ge\max(5000,10000K)$ je $b\le\beta=\lfloor m/5000\rfloor$. S $\ell=\min(a,m)\ge m-7-2\beta$ musí být $Y=\sum_{i<\ell}(z_i-x_i)\le7+2\beta$. Před čtením $W$ fixujeme $\ell$, posloupnost $j_i$ a všechny ternární cifry $y_\nu$ zprava doplněné nulami do $\beta$. Rozvinutím zápisu vzniká

$$
 W\equiv\sum_{\nu<\beta}2^{u_\nu}3^\nu y_\nu
       +\sum_{i<\ell}2^i3^{j_i}z_i\pmod{2^\ell},
 \qquad u_\nu=\#\{i<\ell:j_i\le\nu\}.
$$

Mocniny dvou u ternárních cifer lze oříznout na $\ell$, vyšší bity i počátek mizí. Volby včetně nadbytečných čítají nejvýše $3^\beta\binom{m+\beta}{\beta}<2^{16m/5000}$ sečtením neklesajících posloupností přes $\ell$. Stačí člen stupně $\beta$ v $(1+1/5000)^{m+\beta}$ a $(1+1/5000)^{5001}<4$.

* Liché $3^{j_i}$ určí $z_i$ odspodu. O změně $z_i=1-x_i$ rozhodují jen nižší bity a předem fixované údaje. Při změně je podmíněný průměr $(3/4)^{z_i-x_i}$ roven $17/18$, jinak jedné. Pro počet změn $F$ dostáváme $\mathbb E[(3/4)^Y(18/17)^F]=1$. Je-li $F\ge\ell/16$, pravděpodobnost současného splnění nutné meze na $Y$ je nejvýše $(4/3)^{7+2\beta}(17/18)^{\ell/16}$.
* Při $F<\ell/16$ fixujme pozice i znaménka změn. Známe $W-\sum2^iz_i$ modulo $2^\ell$, tedy i $\sum 2^i(3^{j_i}-1)z_i$ modulo $2^\ell$. Odečteme-li nižší úseky, každý úsek délky $d$ se stejným $j$ splňuje $(3^j-1)Z\equiv R\pmod{2^d}$ s nejvýše $2^{\min(d,v_2(3^j-1))}$ možnostmi. Každé $j$ se objeví nejvýše jednou. Rozklad rozdílu čtverců dává valuaci 1 pro liché $j$ a $2+v_2(j)$ pro sudé. Jejich součet do $\beta$ je nejvýše $3\beta$, neboť $\sum_{j\le\beta}v_2(j)=\sum_{d\ge1}\lfloor\beta/2^d\rfloor\le\beta$. Každé řešení určí dolní bity $W$ s hmotností nejvýše $(2/3)^\ell$. Celkem vyjde nejvýše $2^{3\beta}(2/3)^\ell\sum_{f\le\ell/16}\binom\ell f2^f\le2^{3\beta}[(3/4)2^{1/4}]^\ell$ použitím $16^{\ell/16}(1+2/16)^\ell$ na součet.

Po vynásobení počtem voleb dávají $(4/3)^2<2$, $(17/18)^{13}<1/2$ a $[(3/4)2^{1/4}]^8<1/2$ koeficienty u $m/5000$ v dvojkovém logaritmu nejvýše $17-4998/208<-7$ a $19-4998/8<-7$. Šance úspěchu končícího trojkou je tedy $O(2^{-7m/5000})$ stejnoměrně v $h$. Zvolíme $M_0$ tak, aby součet ocasu byl pod $1/2$, a teprve poté $h$ pro krátké předpony. Nekonečný neúspěch má v míře $\nu$ pravděpodobnost alespoň $(2/3)^h/2$.

Pro přenos na pevnou váhu použijeme odhad s $h=0,\ m=L-1$. Pro $L\le3r/2$ doplníme na délku $3a$, $a=\lceil L/3\rceil$. Poměr hmotností je nejvýše $R(r,a)\le\exp(2a/(r-a+1))$ podle $f(x)\le1+2/x$ pro $x\ge2$, tedy omezen společnou konstantou pro $r\ge4$. Pro delší předpony stačí faktor $3r+1$ za podmínění. První ocas od pevného $L_0$ mizí stejnoměrně s $L_0\to\infty$, druhý i s tímto faktorem mizí s $r\to\infty$. Čistě binární úspory jsou rozhodnuty do sedmi bitů. Konvergence na každém konečném začátku proto dává celou kladnou limitu.

**Dodatek D2 pro rozpočet až v cíli.** Při stropu $b\le g(r)$, $g(r)\to\infty$ na celém $k\in S_r$, má neúspěch stejnou limsup jako u neomezené $G_1$. Zdola zahrnuje každý její neúspěch. Shora pro pevné $m$ nakonec dovolí každého svědka do délky $m$ a jeho binární prodloužení. Necháme nejprve $r\to\infty$, potom $m\to\infty$ a použijeme (B2). Kladná mez z rozpočtu na předponě se tím na cíl nepřevádí.

**Podmíněný krok.** Skoro jistá úspora na nějaké předponě v $G_1$ by podle (B2) stačila k nulové limitě. Stačila by i divergence součtu pravděpodobností prvního zásahu v po sobě jdoucích disjunktních úsecích podmíněných dosavadním přežitím, protože součin pravděpodobností přežití je pak nulový. Tato premisa je otevřená. Pro všechny legální stromy je skoro jistá úspora podle (B2) ekvivalentní nulové limitě a [hlavní věta](PROOF.md) ji dokazuje. Používá i dělitele 5 a 7. Neúspěch omezené rodiny neposkytuje dolní mez na $E_r$.

## 5. H-0004 má vlastní důkaz

[H-0004 v #13](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/hypotheses/H-0004-rare-tight-exponents.md) požaduje $T(X)=\#\{2\le k\le X:A(k)=B(k)\}=O(X^{299/300})$. Kontrolujeme pouze tuto část R-0214. Pro $D=2^a3^b$ použijeme (5) z hlavního důkazu s děliteli 2 a 3. Při $D=96$ dává šest pozic trojky mezi pěti dvojkami histogram cen 7 až 14 s četnostmi $1,11,28,30,17,7,1,1$. Součet 945 a $2^{105}<96^{16}$ dávají průměr na bit pod $3/2$. Na úplné vrstvě mají koncové cifry součinový rovnoměrný zákon a rozptyl součtu roste nejvýše lineárně s délkou. Čebyševova nerovnost a analogický binární odhad pro $B$ s limitním poměrem $3/2$ proto dávají nulovou přirozenou hustotu rovností.

Pro přesnou mocninu vezměme $D_0=2^{16}3^3$, $z=6/5$, $v=7/8$, $c_0=293/200$ a $F=D_0^{-1}\sum_{d<D_0}z^{w_{D_0}(d)}$. [A](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/audit.py) i [D2](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/audit_b.py) reprodukovaly [moment a otisk](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/experiments/EXP-0009-mersenne-rank/density.json) a přesné nerovnosti

$$
 D_0^{293}>2^{6080},\quad D_0F^{300}<z^{9120},\quad
 4((1+v)/2)^{600}<v^{279}.
$$

Každá rovnost spadá alespoň do jedné z těchto množin.

* Při $A(k)\ge c_0\log_2 k$ a $D_0^t\le k<D_0^{t+1}$ musí $t$ koncových cifer stát aspoň $152t/5-O(1)$, protože vedoucí cifru zaplatíme pevnou konstantou. Součet exponenciálních vah všech koncovek je $(D_0 F)^t$. Vedoucí cifra má jen $D_0-1$ možností. Počet takových $k$ je $O((D_0 Fz^{-152/5})^t)=O(D_0^{299t/300})$.
* Při $B(k)\le c_0\log_2 k$ a $2^t\le k<2^{t+1}$ je v koncovce nejvýše $93t/200+O(1)$ jedniček. Protože $v<1$, každá taková koncovka má váhu alespoň $v^{93t/200+O(1)}$. Z celkové váhy $(1+v)^t$ vychází počet $O(((1+v)v^{-93/200})^t)=O(2^{299t/300})$.

Sečteme obě geometrické řady zvlášť až po poslední zasaženou vrstvu včetně. Tím je odhad H-0004 doložen s konečným vstupem, bez nezávislosti obou soustav.

**Logický rozdíl.** Sjednocení všech $S_r$ má do $X$ jen $O(X^{h_2(1/3)})$ prvků. Z binomické hmotnosti dostáváme $\#S_r=\binom{3r}r/3\le 2^{3rh_2(1/3)}$ a součet je geometrický. Zde $h_2(1/3)=\log_2 3-2/3<299/300$ už z $3^5<2^8$. Toto sjednocení přitom obsahuje každou vrstvu celou. H-0004 sama tedy nestačí.

Také cena konkrétního bloku $D_0$ má průměr na bit mezi $1{,}430$ a $1{,}431$ podle součtu $52526047$ a $\lfloor10000\log_2D_0\rfloor=207548$. Při prahu do $4/3$ zabere vysoká **cena návodu** asymptoticky celou $S_r$ podle (8), nad $4/3$ ji zabere nízká binární větev. Ladění stejného prahu důkaz nedokončí. Opačným směrem dává (1) na intervalu kolem $1/2$ spolu s binomickými ocasy globální mocninnou úsporu s neurčeným exponentem. Například pro $I=[2/5,3/5]$ mají vnější váhy nejvýše $(n+1)2^{n h_2(2/5)}$ slov podle binomické věty, vnitřní nejvýše $2^n e^{-\gamma_I n}$ rovností. Velikost $\gamma_I$ však nezaručuje konkrétní $299/300$.

**H-0003.** Pro $k=2^j$ je $n=j+1,\ H(k)=1$ a očekávaná rovnost $C(M_{2^j})=2^{j+1}+j-2$. Tyto exponenty unikají každému pevnému intervalu uvnitř $(0,1)$ a je jich do $X$ jen $O(\log X)$. Ani jeden odhad nevylučuje rovnost pro všechna $j\ge1$. Odpovídající dolní mez i případný jediný kratší strom zůstávají mimo dosah tohoto argumentu.
