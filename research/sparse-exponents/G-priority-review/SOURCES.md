# Co přesně plyne ze starších vět

[Verdikt](REPORT.md) · [Dva konečné testy](FINITE.md) · [Posuzovaný důkaz](../E-synthesis/PROOF.md) · [Původní rešerše E](../E-synthesis/SOURCES.md)

Rešerše G z 19. 12. 2026 porovnává sílu výroků. Citované výsledky mají v přehledu stav `LITERATURE`, vlastní elementární implikace `PROVEN` za uvedených předpokladů. Čísla G1 a G2 závisejí na `COMPUTATIONALLY VERIFIED` v [protokolu](FINITE.md). Odkazuji na konkrétní znění. Kde zdroj uvádí výpočet v důkazu či příloze bez čísla věty, uvádím místo tohoto výpočtu. U preprintů čísla patří k odkazované verzi.

## 1. Který starší výsledek by stačil

Pišme $C$ pro minimální počet jedniček ve stromu s operacemi $+,\times$, $M_k=2^k-1$, $A(k)=C(M_k)-2k$. Rovnoměrná vrstva $S(n,s)$ zahrnuje vedoucí jedničku. Pro $S_r=S(3r,r)$ je binární cena přebytku $4r-4$. **Stačí** najít pevné $D$ s lichým prvočinitelem a pro všechna $q\ge1,\ 0\le d<D$ cenu

$$
 A(Dq+d)\le A(q)+w(d),\qquad
 \rho_D:=\frac{\sum_{d<D}w(d)}{D\log_2D}<4/3. \tag{G}
$$

Označme $\alpha=\log_2 D$, $\mu=D^{-1}\sum w(d)$ a $J=\lfloor(n-1)/\alpha\rfloor$. Zůstane podíl $1\le h<2D$. Po iteraci máme $A(k)\le K_D+\sum_{j=1}^Jw(d_j)$ s pevnou konstantou $K_D$. Podle §3 je s výjimkou podílu $e^{-\Omega(n)}$ součet nejvýše $J(\mu+\varepsilon)$. Pro libovolné $\lambda>\rho_D$ berme $0<\varepsilon<\lambda\alpha-\mu$. Lineární rezerva pohltí $K_D+4$, takže pro velké $n$ platí ostře $A(k)<\lambda n-4$ mimo výjimky.

* Volba $\lambda=4/3$ dává cílovou vzácnost rovností. Volba mezi $\rho_D$ a $4/3$ dává lineární úsporu.
* Pro přesný silnější výrok E s $\lambda=1{,}3289$ je touto cestou potřeba $\rho_D<1{,}3289$. Samotná rovnost průměru s prahem nestačí.
* Pro vyloučení priority by stačila i cena od jistého $q_0$ výše. Stačí odebrat o pevný počet cifer méně a zvětšit $K_D$. Podobně se vyruší omezený rozdíl potenciálů. Liché prvočíslo v $D$ patří k tomuto konkrétnímu přenosu. Jiný důkaz E1 je stejně relevantní.

Dvě další cesty obcházejí (G).

1. Globální odhad $T(X)=O(X^\sigma)$ pro počet rovností při $\sigma<H_2(1/3)=\log_2 3-2/3=0{,}9182958\ldots$ by stačil. Stirlingův vzorec dává $\binom{3r-1}{r-1}=\binom{3r}{r}/3\asymp2^{3rH_2(1/3)}/\sqrt r$. Podíl je nejvýše $O(\sqrt r\,2^{-3r(H_2(1/3)-\sigma)})$. Exponent $299/300$ v [interním H-0004](../../../hypotheses/H-0004-rare-tight-exponents.md) je příliš vysoký. Celé sjednocení vrstev $S_r$ má do $X$ velikost $O(X^{H_2(1/3)})$ podle součtu geometrické řady. Vešlo by se do výjimek i při logaritmické hustotě nula.
2. Jediný ověřený protipříklad $C(2^m)<2m$ k domněnce o mocninách dvou by dokonce odstranil všechny dost velké rovnosti. Položme $x=2^m$, $k=mt+j$, $0\le j<m$. Identity v [G, §1](FINITE.md) dávají strom pro $R_t(x)$ s $t-1$ kopiemi $x$ a $O(\log t)$ dalšími jedničkami. Po vynásobení $M_m$ a $j$ následnících je $C(M_k)\le C(M_m)+(t-1)C(2^m)+O(\log t)+3j$. Záporná lineární odchylka od $2k$ převáží logaritmus. Kontrolované zdroje takový vstup nedodávají.

## 2. Celočíselná složitost a konstrukce

### Přímý předchůdce

**J. Iraids, K. Balodis, J. Čerņenoks, M. Opmanis, R. Opmanis a K. Podnieks.** [Integer Complexity: Experimental and Analytical Results](https://www.lu.lv/fileadmin/user_upload/lu_portal/apgads/PDF/LUR-787_Datorzinatne.pdf#page=162), sv. 787 (2012), s. 162–163, věta 8 a důsledek 2 výslovně připsaný Kasparsi Balodisovi. [arXiv:1203.6462, §3.1](https://arxiv.org/pdf/1203.6462#page=9) má větu **6** a důsledek **2**.

Jejich $B(q)=C(2^q+1)-2q\le1$ plyne ze stromu $2^q+1$. Věta po dosazení dává $A(2q)\le A(q)+1$, $A(3q)\le A(q)+2$ a $A(q+1)\le A(q)+1$. Z $A(2)=-1$, $A(3)\le0$ stačí za každý další bit $b$ zaplatit $1+b$. Pro $k>1$ tak vychází $A(k)\le\lfloor\log_2 k\rfloor+H(k)-3=n+s-4$. Všechny binární přípony zachovají předchozí úsporu. To je přímý důsledek známého výsledku. Samotné pravidlo nezaručuje ani jedinou úsporu na typické cestě. Při pevném pořadí dvojek a trojek jsou pod rovnoměrnou cifrou střední ceny na bit $3/2$ a $3/\log_2 3$, obě nad $4/3$. Volba pořadí podle cifry potřebuje vlastní test.

**J. Čerņenoks a kol.** [Integer Complexity: Experimental and Analytical Results II](https://arxiv.org/pdf/1409.0446#page=5), věta 1 a věta 2. První odvozuje z $C(p^n)\ge(3+\epsilon)n\log_3p$ dolní odhad $s_3(p^n)\ge\epsilon n\log_3p$. Po dosazení $p=2$ jde o číslice hodnoty $2^n$, zatímco v (G) se řídí cena cifer indexu $n$. Druhá věta dovoluje odčítání. Minimum s další operací je menší nebo rovno $C$, takže jeho horní mez není horní mezí pro požadované stromy.

### Pevná báze a volba pořadí

**J. Isbell, základ 24.** Historický údaj $265/(24\ln24)$ pro obecná čísla přebírám nepřímo z [Konyagina a Oganesyana, s. 2, odstavec před (2)](https://arxiv.org/pdf/2603.20876#page=2), kteří odkazují na Guye. Sám koeficient po dosazení $M_k$ dává $265\ln2/(24\ln24)>2$ u $k$. V [G2](FINITE.md) proto testuji zvlášť základ $24$ za cenu na exponentu. Už $(5+43/24)/\log_2 24>4/3$. Srovnání se týká volby základu, shodu optimalizačních pravidel s Isbellem nepředpokládám.

**J. Arias de Reyna a J. van de Lune.** [Algorithms for determining integer complexity](https://arxiv.org/pdf/1404.2183#page=16), tvrzení 8, 9 a 12, (9)–(15). Pro přírůstek $D(b,r)$ při konstrukci $bn+r$ z $n$ lze sečíst ceny cifer. Při $b=uv$, $r=ut+s$ stačí rozklad $u(vn+t)+s$ a cena $D(u,s)+D(v,t)$. (12)–(14) zahrnují i přímou možnost $C(b)+C(r)$. Aplikace na $A$ vyžaduje místo ní cenu stromu pro $2^{bn+r}-1$. Představu, že by stačilo dosadit $n=2^q-1$, vyvrací rozdíl $b(2^q-1)+r\ne2^{bq+r}-1$ už pro $b=2,q=2,r=0$.

**K. Cordwell a kol.** [On Algorithms to Calculate Integer Complexity](https://math.colgate.edu/~integers/t12/t12.pdf#page=6), *Integers* 19 (2019), A12, §2, (7)–(9) a tvrzení 1 v §3. Na s. 6 jsou součty $166991500$ a $2326006662$ pro $2^93^8$ a $2^{11}3^9$. Tvrzení 1 se týká vyváženosti cifer při obvyklém počítání. Ve specializaci na pořadí prvočinitelů má konstrukce pro $C$ pevnou část $2a+3b$ a pro $A$ jen $a+2b$. Při identifikaci s touto specializací jako u Amana na s. 29:8 je tedy třeba odečíst $D(a+b)$ od součtu přes všechny cifry. Vycházejí poměry přibližně $1{,}509$ a $1{,}492$. G2 ověřuje neúspěch přímo z definice přeceněného bloku i bez ztotožnění různých verzí rekurence.

**K. Amano.** [Integer Complexity and Mixed Binary-Ternary Representation](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29), ISAAC 2022, [věty 3–4, (7) a s. 29:7–8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf#page=7). Nejbližší předchozí konstrukce. Pro $D=2^a3^b5^c$ a minimum součtu cifer přes pořadí zachováváme proměnnou složku $E$. Pevná cena $2a+3b+5c$ přejde na $a+2b+3c$. Ve větě 3 jde o omezenou funkci $f$, ve větě 4 o $C$. Obě věty kvantifikují přirozenou hustotu mezi obecnými čísly.

| Místo | $(a,b,c)$ | Publikovaný čitatel $D E$ | Přeceněný poměr $(a+2b+3c+E)/\log_2D$ |
|---|---|---:|---:|
| Důkaz věty 3 | $(17,14,0)$ | 7 941 127 132 545 | 1,47149… |
| Důkaz věty 4 | $(15,14,1)$ | 9 111 121 836 916 | 1,45848… |

Bez desetinných logaritmů lze v obou případech ověřit $D<2^{40}$ a $a+2b+3c+E>160/3$. Publikované součty zde přebírám. [G2](FINITE.md) dokazuje nezávislé dolní odhady pro přeceněné ceny a pokrývá také všech 527 netriviálních dvojic $a+b\le31$. Amano uvádí i pokusy s $2,3,5,7$, bez úplného seznamu těchto čtveřic. Z jeho nejlepší konstanty pro jinou cenu nelze usoudit na optimum (G). Výběr množiny prvočísel ani minimum přes pořadí nejsou nové.

### Pravidla podle zbytku

**S. Steinerberger.** [A Short Note on Integer Complexity](https://cdm.ucalgary.ca/article/download/62145/46743#page=3), *Contributions to Discrete Mathematics* 9 (2014), 63–69, věta 1.1, algoritmus v §2. Věta má vlastní rozklad na konečné množiny. Následující kontrola používá přímo algoritmus, takže se neopírá o důkaz obecné hustoty. Pro dělitele $(3,3,2,3,2,2)$ podle zbytků $0,\ldots,5$ jsou přeceněné náklady $(2,3,1,2,1,2)$. Stacionární vektor $(1,2,4,0,3,3)/13$ z §5 Amanovy práce dává poměr $21/(10+3\log_2 3)>4/3$, neboť $\log_2 3<5/3$. Náhradní volby pro stejný modul pokrývá G1.

**C. E. Shriver a pravidlo D. Bevana.** [An Application of Markov Chain Analysis to Integer Complexity](https://arxiv.org/pdf/1511.07842#page=8), v2, tvrzení 4.4–4.5, věty 4.7 a 2.1, §5, tabulka 3 a [dodatek D](https://arxiv.org/pdf/1511.07842#page=17). Pro algoritmy splňující podmínku dosažitelnosti stavu 1 je koeficient pro logaritmickou hustotu jedna dán $\mathbb E_\pi C_{\rm krok}/\mathbb E_\pi\log_3\Lambda$ s libovolnou kladnou rezervou. Závěr věty 2.1 má koeficient $3{,}52$. Při změně na bity se koeficient dělí $\log_2 3$, ale také se mění čitatel po jednotlivých krocích. Například pro 2 odečítáme 1, pro 5 odečítáme 2. Z jediného publikovaného poměru nelze obnovit tyto jednotlivé četnosti. Modul 2310 a případ složeného dělitele 55 pokrývá [G1](FINITE.md).

**Amano, §5, věta 9, s. 29:11–12.** Při modulu $27720=2^3 3^2\cdot5\cdot7\cdot11$ dostává $\|n\|\le3{,}4713\log_3 n$ v logaritmické hustotě jedna. [Odkazovaný soubor](https://gitlab.com/KazAmano/integer-complexity2) se nepodařilo načíst. G1 má kvantifikátor přes všechny volby v daném modelu, takže na tomto souboru nezávisí. Ani ideální stacionární přecenění s uvedenými cenami není pod $4/3$. To nevylučuje lepší konstrukci s jinou cenou, s informací o dalších cifrách nebo s dodatečnou optimalizací uvnitř většího bloku. Oproti Shriverovi E potřebuje pouze simulovat konečnou historii uvnitř jedné rovnoměrné cifry, řídit překročení kvót a doplatit zbytek. Nevyžaduje logaritmickou hustotu na přesné vrstvě.

### Obecné meze a další zdánlivé zkratky

* **J. Zelinsky**, [Upper Bounds on Integer Complexity](https://arxiv.org/pdf/2211.02995#page=3), věta 1, a **S. Konyagin, K. Oganesyan**, [Upper and lower estimates for integer complexity](https://arxiv.org/pdf/2603.20876#page=2), v2, (2), věty 1–3. Při dosazení $M_k$ má člen $c\ln M_k$ koeficient $c\ln 2$ u $k$. Jak $c=41/\ln55296$, tak $c\simeq3{,}236$ dávají více než 2. Po odčtení $2k$ zbývá v mezi kladný lineární člen místo potřebného $O(\log k)$. V (2) je přesně tentýž Amanův čitatel $77D+9111121836916=69451528190836$. Věta 3 používá v závěru důkazu levnou rekonstrukci z $\lfloor n/u\rfloor$ za $C(u)+C(n\bmod u)=O(\log u)$. Při práci s indexem se za zbytek $j$ v našem pravidle platí $j$ a rozdíl může být řádu $u$. Přenos tohoto důkazu by potřeboval další nerovnost. Dolní věta 2 o téměř všech číslech nezaručuje nic na posloupnosti $M_k$, která má do $X$ jen $O(\log X)$ členů.
* **H. Altman**, [Integer complexity: algorithms and computational results](https://arxiv.org/pdf/1606.03635#page=4), věta 1.6, dává $C(2^a3^b)=2a+3b$ pro $a\le48$, $a+b>0$. Pro $b=0$ vylučuje druhou zkratku z §1 pouze v konečném rozsahu. **Q. He**, [Improved Algorithms for Integer Complexity](https://arxiv.org/pdf/2308.10301#page=9), věta 8 a příloha A.1, popisuje výpočet jedné hodnoty a hlásí neúspěšné hledání protipříkladu pro $2^i$ přes $i=126$ a $2^i+1$ přes $i=121$ s uvedenými výjimkami. Výpočetní dosah nepřidává asymptotickou větu.
* **H. Altman**, [Integer Complexity, Addition Chains, and Well-Ordering](https://hjaltman.github.io/thesis-FIXED.pdf#page=19), disertace, §1.1, domněnka 1.1.4 a následující diskuse hvězdicových řetězců. Podobný tvar $\ell(2^k-1)\le k+\ell(k)-1$ se týká délky sčítacího řetězce. Například $1,2,4,8$ má tři kroky díky opakovanému použití mezivýsledků. Rozbalením samotných součtů dostaneme osm listů. Takové řetězce přímo neúčtují stromy s placenými kopiemi ani cenu v (G).

## 3. Proč analytická část už má starší základ

**P. Shmerkin.** [On Furstenberg’s intersection conjecture, self-similar measures, and the $L^q$ norms of convolutions](https://doi.org/10.4007/annals.2019.189.2.1), *Annals of Mathematics* 189 (2019), 319–391. Rozhodující jsou [definice 1.9–1.10, věta 1.11, (1.6), s. 330–331](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p01-s.pdf#page=12). [Věta 7.2, (7.3)](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p01-s.pdf#page=58) ukazuje úzce související vzorec pro konvoluci. V ní samotné není vypsána potřebná stejnoměrnost v měnící se směrnici. Pro kontrolu jsem proto vyšel z (1.6), stejně jako [D2 a E](../E-synthesis/SOURCES.md).

**D. Glasscock, J. Moreira, F. K. Richter.** [Additive and geometric transversality of fractal sets in the integers](https://doi.org/10.1112/jlms.12902), *Journal of the London Mathematical Society* 109 (2024), e12902, [§2.3, věty 2.15–2.16 a lemma 2.17](https://arxiv.org/pdf/2007.05480#page=17). Věta 2.15 již explicitně dává pro projekci $(x,y)\mapsto x+ty$ a kompaktní množinu nenulových $t$ stejnoměrný odhad hmotnosti intervalu poloměru $u$ řádu $O(u^\gamma)$, kde $\gamma<\min(1,\dim\mu)$. Podle definice 2.13 v §2.2 má každá povolená cifra stejnou pravděpodobnost. Binární míra s vahami $(2/3,1/3)$ a nakloněná míra níže to nesplňují. Pouhá volba obou úplných abeced by dala dvě rovnoměrné míry a ztratila by zvýhodnění řídké vrstvy. Práce je proto přímý precedent pro způsob projekce a stejnoměrnost. Pro nestejné váhy lze použít Shmerkinovu obecnější větu.

### Odvození pro celá čísla přesné binární váhy

Následující výpočet je důsledek publikovaného vstupu. Ani jeden z uvedených článků zde necituji jako autora výroku o celočíselné složitosti. Značení $D,\alpha,\mu,J$ je z §1. Položme $N=n-1$. Pro $S_r$ lze po vedoucí jedničce vzít nezávislé bity s pevným parametrem $p=1/3$. Počet $r-1$ je jedním ze dvou modů $\mathrm{Bin}(3r-1,1/3)$, podmínění tak stojí nejvýše faktor $3r$. Pro obecnou vrstvu volme $p=(s-1)/N$. Pro $s/n$ v pevném kompaktním intervalu uvnitř $(0,1)$ leží $p$ pro velká $n$ v $[\delta,1-\delta]$, $\delta>0$.

1. Pro $f=\pm(w-\mu)$ a $\varepsilon>0$ zvolme malé $a>0$. Položme $Z=D^{-1}\sum_d e^{af(d)}$ a $v_d=e^{af(d)}/(DZ)$. Protože $\sum f=0$, máme $\ln Z\le a\varepsilon/2$ pro obě znaménka. Spojitostí v nule zajistíme také $-\log_2(1-\delta)-\log_D\max_d v_d>1$.
2. Vezměme nezávislé zlomky $X,Y$ s nezávislými ciframi, v základech $2,D$ se zákony $b=(1-p,p)$ a $v$. Pro $t\in[1/D,1)$ má $X-tY$ rozklad s kontrakcí $1/2$. Pro $t<1/2$ vyjmeme $B/2$ a přejdeme na $2t$. Jinak vyjmeme $B/2-tV/D$ a přejdeme na $2t/D$. Zde $B,V$ jsou první cifry. Na kružnici délky $\alpha$ je $\log_2 t$ posunováno o 1. Jelikož $D$ má lichý prvočinitel, $\alpha$ je iracionální. Rotace je jednoznačně ergodická. Míry jsou bez atomů, mají společný omezený nosič a jsou slabě spojité mimo spoj kružnice. Zákon přírůstku má nejvýše $2D$ atomů a pouze konečně mnoho možných nespojitostí.
3. Po $m$ krocích mají body tvar $u/2^m-tz/D^\ell$, $0\le\ell\le m$, kde $\ell$ je počet odebraných cifer $Y$. Dvojice slov dává jedinečnou dvojici celých čísel $(u,z)$. Pro shodné $z$ je rozdíl aspoň $2^{-m}$. Pro odlišné $z$ je absolutní směrnice rozdílu alespoň $D^{-m}$. Sjednocením přes všechna $\ell$ a dvojice má množina parametrů s některou vzdáleností pod $2^{-Rm}$ délku nejvýše $2(m+1)(2D)^{2m}D^m2^{-Rm}$. Pro velké pevné $R$ je součet přes $m$ konečný. Invariantní zákon má omezenou hustotu $1/(t\ln D)$. Tím platí separace z definice 1.10 skoro všude. Netvrdíme ji pro konkrétní racionální směrnici.
4. Druhý případ nastává na části $1/\alpha$ kružnice. Mimo konečné výjimky jsou jeho hmotnosti $b_i v_d$. Pro $H_q(b)=-\log_2(\sum b_i^q)/(q-1)$ dává (1.6) hodnotu $\min(1,H_q(b)+H_q(v)/\alpha)=1$ podle kroku 1 a $H_q(b)\ge-\log_2\max b_i$. Závěr je stejnoměrný ve **všech** $t$. Při pevném $\zeta>0$ zvolíme nejprve dost velké konečné $q$, potom velké $N$. Jednotlivá dyadická buňka má hmotnost nejvýše $2^{-(1-\zeta)N}$, protože její $q$-tá mocnina nepřekračuje součet a $(q-1)/q\to1$.
5. Teď vezměme $t=D^J/2^N$ a $k=2^N+u=hD^J+z$. Začátky $X$ délky $N$ s hodnotou $u$ a $Y$ délky $J$ s hodnotou $z$ vymezují obdélník uvnitř pásu $|X-tY-(ht-1)|\le2^{-N}$. Pro různá $k$ se obdélníky nepřekrývají až na nulové hranice. Máme $1\le h<2D$, každý pás vyžaduje nejvýše čtyři buňky. Při $\sum f(d_j)>\varepsilon J$ váží začátek $Y$ alespoň $D^{-J}e^{a\varepsilon J/2}$. Pro pravděpodobnost výjimky $P_p$ tedy

$$
 P_p\le8D\,2^{-(1-\zeta)N}D^J e^{-a\varepsilon J/2}
 \le 8D e^{a\varepsilon/2}\exp\left(N(\zeta\ln2-a\varepsilon/(2\alpha))\right).
$$

Volba $\zeta\ln2<a\varepsilon/(4\alpha)$ dává společnou kladnou exponenciální rychlost $c=a\varepsilon/(4\alpha)$, zatím s počátkem závislým na $p$. Kolem každého $p_0$ vezmeme okolí s oběma poměry $p/p_0,(1-p)/(1-p_0)\le e^{c/2}$. Hmotnost jakéhokoli binárního slova vzroste nanejvýš o $e^{cN/2}$. Konečné podpokrytí dá společný počátek. Po obou znaménkách a podmínění na modus za faktor nejvýše $N+1$ zůstává exponenciální odhad. To dává **celý A4**, včetně vrstvy a stejnoměrnosti. V tomto řetězci odvození nikde nevzniká (G).

### Další možné zkratky přes cifry

* **M. Hochman**, [A short proof of Host’s equidistribution theorem](https://arxiv.org/pdf/2103.08938), v2, věty 1.1, 2.1–2.2, lemma 3.2, §§4.2–4.5. Pro binární Bernoulliho míru s $0<p<1$ platí invariance, ergodicita a kladná entropie. Věta 1.1 tedy dává pro skoro každé $x$ rovnoměrné rozdělení posloupnosti $D^jx\bmod1$. Získáme limitní četnosti na jednotlivých intervalech délky $1/D$. Tím ještě není zaručena rychlost ani společný odhad pro konečné řádky s proměnnou směrnicí. V §4 E je blízká práce s podmíněnými Fourierovými koeficienty a rozdělením do tříd. Exponenciální moment a podmínění na modus jsou další kroky.
* **R. de la Bretèche, T. Stoll, G. Tenenbaum**, [Somme des chiffres et changement de base](https://www.numdam.org/item/10.5802/aif.3300.pdf#page=5), *Annales de l’Institut Fourier* 69 (2019), věta 1.1, především mezikrok §2.1, (2.5), (2.8) a střední diskrepance na s. 2515. Pro $b=2,a=D$ a pevný sklon Bernoulliho zákona $p$ jde očekávaná diskrepance k nule. Rozdělení do $D$ intervalů a Markovova nerovnost tedy stačí pro průměr $w$ v pravděpodobnosti. Vedoucí jednička stojí konstantu $1/p$. Při (G) a $p=1/3$ má tak dlouhá náhodná předpona s pravděpodobností jdoucí k jedné levnější strom, neboť její relativní váha konverguje k $p$. Na přesné vrstvě má pevná předpona délky $m$ a váhy $i$ pravděpodobnost $\binom{n-m}{s-i}/\binom{n-1}{s-1}\to p^{i-1}(1-p)^{m-i}$ pro $s/n\to p$. Těsnost celého slova vyžaduje těsnost předpony. Nejprve limsup v $n$ při pevném $m$, pak $m\to\infty$ dává nulu. Tato cesta sama nedává exponenciální rychlost. Přímé dělení neurčitého $o(1)$ pravděpodobností přesné váhy řádu $n^{-1/2}$ nestačí.
* **C. Mauduit, A. Sárközy**, [On the arithmetic structure of the integers whose sum of digits is fixed](https://doi.org/10.4064/aa-81-2-145-173), *Acta Arithmetica* 81 (1997), 145–173, [věta 2 na s. 151, (2.1), (2.22)–(2.25)](https://matwbn.icm.edu.pl/ksiazki/aa/aa81/aa8122.pdf#page=7). V základu $g=2$ musí být $m\ge2$ liché a $m<\exp(c_6\sqrt{\ell})$, kde $\ell=\min(r,\nu-r)$ pro váhu $r$. Pro $N=2^\nu-1$ a $\nu=3r,3r-1$ je $\ell=r$ a krajní číslo ze samých jedniček nepatří do váhy $r$. Uvažujme obě množiny slov s povolenými vedoucími nulami. Rozdílem dostaneme přesně $S_r$. Jejich velikosti jsou $3\#S_r$ a $2\#S_r$, takže po odečtení odhadů (2.25) dostaneme pro každé $h$ a všechna dost velká $r$

$$
\left|\Pr_{S_r}(k\equiv h\bmod m)-\frac1m\right|
\le \frac{5c_7}{m}\exp\left(-\frac{c_8r}{\ln m}\right).
$$

Pro pevný lichý modul je to skutečně exponenciální chyba na přesné vrstvě. Pro liché $D$ a $m=D^j$ však rozsah končí u $j=O(\sqrt r)$, zatímco A4 vyžaduje součet přes řádově $r$ pozic. Pro sudé $D$ se nedá použít ani $m=D$. Pravděpodobnost liché poslední cifry je pak $(r-1)/(3r-1)$.

* **C. Mauduit, C. Pomerance, A. Sárközy**, [On the distribution in residue classes of integers with a fixed sum of digits](https://math.dartmouth.edu/~carlp/PDF/sarkozy06252003.pdf), věty A, B, C, (2.5), (3.4), (4.1). Věta A cituje právě předchozí větu 2. V binárním případě vyžadují A a B lichý modul. C vyžaduje $m<2^{(\log N)^{1/4}}$ a odchylku váhy od $\nu/2$ nejvýše $\nu^{5/8}$ pro $\nu=\lfloor\log_2N\rfloor$. Pro $N=2^{3r}$ máme odchylku $r/2$ a pro $j$ řádu $r$ mají moduly $D^j$ exponenciální velikost. Obě omezení C tedy selžou i bez otázky parity.
* **M. Drmota a C. Mauduit**, [Weyl sums over integers with linear digit restrictions](https://dmg.tuwien.ac.at/drmota/drmota-mauduit-aif.pdf#page=3), příklad 1.5 a věty 1.6–1.7. Volba $x_0-2x_1=0$ skutečně dává cílový poměr. Věta 1.7 má pevné iracionální $\alpha$ a rovnoměrnost $n\alpha$ přes posloupnost. V E se pro jedno $k$ sčítá přes mnoho racionálních frekvencí $h/D^j$ a hledá se ocas rozdělení mezi $k$.
* **M. Drmota a L. Spiegelhofer**, [The joint distribution of binary and ternary digits sums](https://arxiv.org/pdf/2501.00850#page=2), v1, věty 1.1–1.2. Při $K=0,N=2^n$ je aditivní chyba po normalizaci celým rozsahem $o(1/n)$. Hmotnost $S_r$ je přitom $\asymp 2^{-n(1-H_2(1/3))}/\sqrt n$. Takový chybový člen i pro jeden pár součtů může převýšit celou vrstvu. Věta 1.2 zajišťuje existenci čísel s předepsanými srovnatelnými součty. Ani pár součtů neurčuje obecnou cenu cifer v základu $D$.
* **P. Jelinek**, [Ratio of sum of digits functions in two bases](https://arxiv.org/abs/2608.14241), 2026, věta 1.3, **pouze podle abstraktu a indexovaných úseků k větě a jejímu důkazu**. Pro multiplikativně nezávislé základy má být každý kladný racionální poměr součtů realizován nekonečněkrát. I po dosazení $2,D$ jde o existenci, která je slučitelná s exponenciálně malým relativním podílem. Úplný PDF text jsem nezískal, širší tvrzení o obsahu práce ponechávám `UNVERIFIED`.

## 4. Rozsah hledání a otevřená místa

Kontrola kombinovala webové a plnotextové hledání v arXiv, časopisecké verze a jejich seznamy literatury, databázi Dagstuhl, univerzitní archivy, [OEIS A005245](https://oeis.org/A005245), MathOverflow a bibliografické záznamy. Hledal jsem i pod označeními *Hamming weight*, *popcount*, *repunit*, *mixed radix*, *digit restrictions*, *Frostman exponent* a *addition chains*. Kontrolní dotazy pro zopakování jsou např.

```text
"integer complexity" "Mersenne" Balodis bound exponents 2^n - 1
"integer complexity" "2n − 1" Hamming weight Iraids
"Naturālo skaitļu sarežģītība" Iraids Balodis
"integer complexity" Amano Shriver mixed binary ternary 27720
"integer complexity" Konyagin Oganesyan Selfridge powers of two
"large deviations" "multiplicatively independent" Bernoulli digits
"uniform Frostman" multiplicatively independent projection Shmerkin
"sum of digits" different bases exact ratio fixed weight Jelinek
```

Za předchozí doklad počítám doložený výrok a kontrolovatelnou implikaci. Samotná dostupnost algoritmu, kterým by někdo mohl teprve vyhledat vhodné parametry, nestačí. Ani výsledek odvozený zde dodatečnou argumentací nelze vydávat za doslovný výrok citovaného autora. Databáze nemusejí pokrývat všechny publikace. Isbellův výsledek je citován nepřímo. Nedostupné zůstaly soubor voleb k Amanově větě 9 a plný text Jelinekova preprintu. Neproběhlo systematické prohledání předplacených MathSciNet ani zbMATH, kontrola všech repozitářů či korespondence s autory. Výsledky hledání nelze číst jako důkaz světového prvenství.
