# D2 · Původnost a druhé odvození věty o cifrách

19. prosince 2026 · [Oponentura](REPORT.md) · [Posuzované DIGITS.md](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/DIGITS.md)

**Závěr pro citování.** Exponenciální lemma D lze odvodit z publikované věty P. Shmerkina. Níže dávám redukci pro celou uniformitu formulovanou v A. Má proto smysl uvádět jako přínos A elementární důkaz tohoto odhadu a použití na ceny exponentů. Tvrzení o prvenství samotného odhadu by potřebovalo podstatně přesnější vymezení. V kontrolovaných zdrojích jsem nenašel hotovou větu o četnosti rovnosti u Mersennových čísel na $S_r$ ani potřebný levný pevný blok pro tyto exponenty. Světová priorita zůstává **OPEN**.

## 1. Exponenciální lemma D jako důsledek dřívější věty

**PROVED** s publikovaným vstupem. Toto je dodatečný důkaz pro posouzení originality. První důkaz z A byl zkontrolován zvlášť a tuto citaci nepotřebuje.

P. Shmerkin, [On Furstenberg’s intersection conjecture, self-similar measures, and the L^q norms of convolutions](https://doi.org/10.4007/annals.2019.189.2.1), Annals of Mathematics 189 (2019), [časopisecký text](https://annals.math.princeton.edu/wp-content/uploads/annals-v189-n2-p01-s.pdf#page=13), [arXiv:1609.07802v3](https://arxiv.org/abs/1609.07802v3), definice 1.9–1.10, věta 1.11, vzorec (1.6), dále lemma 7.1 a důkaz věty 7.2. Důležité je slovo **uniformly** v (1.6). Výrok pouze pro každou zvlášť fixovanou směrnici v (7.3) by nezajistil přechod k měnící se délce.

### 1.1 Míry a parametry

Položme $N=n-1$, $\alpha=\log_2D$, $J=\lfloor N/\alpha\rfloor$, $t=D^J/2^N\in[1/D,1)$. Zde $D$ je pevné celé s lichým prvočinitelem a $N\ge1$. Pro velká $n$ je $J>0$. Vedoucí bit je jedna. Zbývající bity mají nejprve součinový zákon s parametrem $p$ v pevném intervalu $[\delta,1-\delta]$, $0<\delta<1/2$. Položme $f(d)=\pm(w(d)-\mu)$, $\mu=D^{-1}\sum w(d)$. Ošetříme každé znaménko. Pro dané $\varepsilon>0$ zvolme malé $a>0$ a druhý zákon cifer

$$
 Z=D^{-1}\sum_{d<D}\exp(a f(d)),\qquad v_d=\exp(a f(d))/(DZ).
$$

Platí $\ln Z\le a\varepsilon/2$, protože derivace v nule je nula. Současně lze požadovat

$$
 -\log_2(1-\delta)-\log_D\max_d v_d>1,
$$

protože druhý sčítanec s vlastním záporným znaménkem jde k jedné. Volby nezávisí na $p,n$. Nechť $X$ má za čárkou v binárním zápisu nezávislé bity se zákonem $b=(1-p,p)$ a nezávislé $Y$ má za čárkou v základu $D$ nezávislé cifry se zákonem $v$. Označme $\nu_t$ zákon $X-tY$.

### 1.2 Proč lze použít Shmerkinovu větu uniformně v $t$

Použijeme vlastní parametrizaci modelu z §7.1 citované práce. Souřadnice $\log_2 t$ leží na kružnici $[-\alpha,0)$ s identifikovanými konci. Přírůstek je 1 modulo $\alpha$, tedy jde o jednoznačně ergodickou iracionální rotaci. V souřadnici $t$ dostáváme následující rozklad s kontrakcí $1/2$. Písmena $B,V$ jsou nezávislá s rozděleními $b,v$.

| Rozsah | $T(t)$ | Jednokrokový zákon $\Delta(t)$ |
|---|---|---|
| $t<1/2$ | $2t$ | zákon $B/2$ |
| $t\ge1/2$ | $2t/D$ | zákon $B/2-tV/D$ |

Rozvinutí první binární číslice a ve druhém řádku také první číslice $Y$ dává $\nu_t=\Delta(t)*S_{1/2}\nu_{T(t)}$, kde $S_c$ znamená násobení argumentu náhodné veličiny číslem $c$. Po iteraci jde přesně o (1.3). Zákony mají nosič v $[-1,1]$ a nemají atomy díky $X$. Závislost na parametru je slabě spojitá mimo spoj kružnice. Zákon $\Delta$ má nejvýše $2D$ atomů a je spojitý mimo konečně mnoho bodů včetně případných kolizí. To ověřuje definici 1.9 i podmínky na $\Delta$.

Ověřme definici 1.10 přímo. Po $m$ krocích máme atomy

$$
 u/2^m-tz/D^\ell,\quad 0\le u<2^m,\quad 0\le z<D^\ell,
$$

kde $\ell\le m$ je počet kroků druhého typu. Rozklad plyne také z $T^m(t)=2^mt/D^\ell$. Každá dvojice slov dává jediný pár $(u,z)$. U dvou různých párů se stejným $z$ je vzdálenost aspoň $2^{-m}$. Při různých $z$ má rozdíl jako funkce $t$ absolutní směrnici aspoň $D^{-m}$. Množina parametrů se vzdáleností pod $2^{-Rm}$ má délku nejvýše $2D^m2^{-Rm}$ pro každou dvojici. I po sjednocení přes $\ell=0,\ldots,m$ a nejvýše $(2D)^{2m}$ dvojic pro každé $\ell$ je řada přes $m$ konvergentní, zvolíme-li $R>2\log_2(2D)+\log_2D+1$. Invariantní míra má v souřadnici $t$ omezenou hustotu $1/(t\ln D)$. Pro skoro každý parametr nastává tedy separace pro všechna dost velká $m$. Hypotéza je mírová, výsledek věty 1.11 pak platí **pro všechny** parametry. Zejména není potřeba separace přímo pro racionální $t=D^J/2^N$.

### 1.3 Hmotnost krátkého intervalu a výjimky

Pro $q>1$ a vektor pravděpodobností $b$ pišme $H_q(b)=-\log_2(\sum b_i^q)/(q-1)$. Ve druhém řádku tabulky jsou mimo konečně mnoho parametrů hmotnosti součiny $b_i v_d$. Tento řádek má invariantní míru $1/\alpha$. Věta 1.11 pro dyadickou mřížku $\mathcal D_N$ délky $2^{-N}$ proto dává pro každé pevné $p,q$

$$
 \frac{-\log_2\sum_{I\in\mathcal D_N}\nu_t(I)^q}{(q-1)N}
 \longrightarrow \min\{1,H_q(b)+H_q(v)/\alpha\}=1
$$

stejnoměrně v $t$. Poslední rovnost plyne z $H_q(b)\ge-\log_2\max b_i$ a obdobně pro $v$. Pro libovolné $\zeta>0$ tak při dost velkém pevném $q$ a následně velkém $N$ má každý interval délky $2\cdot 2^{-N}$ hmotnost nejvýše $4\,2^{-(1-\zeta)N}$. Stačí vzít $q$-tou odmocninu součtu a pokrýt interval nejvýše čtyřmi buňkami.

Nyní $k=2^N+u=hD^J+z$, $0\le z<D^J$, $1\le h<2D$. Uvažujme obdélník, kde $X$ začíná $N$ bity čísla $u$ a $Y$ začíná $J$ ciframi čísla $z$ včetně počátečních nul. Hranice mají nulovou míru. Slova pro různé $k$ vedou k disjunktním obdélníkům a na každém platí

$$
 |X-tY-(ht-1)|\le 2^{-N}.
$$

Součet $f$ přes $J$ cifer se nemění obrácením pořadí. Pokud je větší než $\varepsilon J$, má příslušné slovo pro $Y$ pravděpodobnost alespoň $D^{-J}\exp(a\varepsilon J/2)$. Označme událost těchto $k$ v binárním pokusu jako $E$. Sečtením a pokrytím přes všechny $h$ dostaneme

$$
 \mathbb P_p(E)D^{-J}\exp(a\varepsilon J/2)
 \le 8D\,2^{-(1-\zeta)N}.
$$

Protože $D^J\le2^N$ a $J\ge N/\alpha-1$, stačí zvolit $\zeta\ln2<a\varepsilon/(4\alpha)$. Dostáváme $\mathbb P_p(E)\le C\exp(-cN)$, kde $c=a\varepsilon/(4\alpha)$ je společné pro všechny $p$, počátek platnosti zatím může záviset na $p$.

Pro každé $p_0$ z intervalu existuje okolí, na němž jsou oba poměry $p/p_0,(1-p)/(1-p_0)$ nejvýše $\exp(c/2)$. Každé slovo délky $N$ tak stojí nejvýše $\exp(cN/2)$-násobek hmotnosti pro $p_0$. Konečné podpokrytí dá společný počátek a exponent $c/2$. Použijeme obě znaménka a pro $p=(s-1)/N$ podmíníme na přesně $s-1$ jedniček s pravděpodobností aspoň $1/(N+1)$. Po zmenšení exponentu je to celé lemma D včetně stejnoměrnosti na uzavřeném intervalu uvnitř $(0,1)$.

**Důsledek pro hodnocení.** Věta 1.11 neobsahuje větu A o výrazech. Výše je explicitní převod od již publikovaného odhadu k lemmatu D, včetně změny pravděpodobností cifer. Případná novost elementárního argumentu v A je oddělená otázka. Citovat jen větu 1.2 o dimenzi průniku uzavřených invariantních množin by tuto redukci nenahradilo.

## 2. Konstrukce a výsledky o složitosti

Kontroloval jsem následující místa v primárních textech. Uvádím rozsah přenosu. Vlastní přepočty vyčíslených částí jsou v [reportu](REPORT.md).

- **Iraids, Balodis, Čerņenoks, M. Opmanis, R. Opmanis a Podnieks.** [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/abs/1203.6462v1), §3.1, věta 6 a důsledek 2, PDF s. 9–10, také [časopisecká verze](https://www.lu.lv/fileadmin/user_upload/lu_portal/apgads/PDF/LUR-787_Datorzinatne.pdf#page=162), §3.1. Jejich $B(q)$ znamená $C(2^q+1)-2q\le1$. Přímými důsledky jsou přírůstky nejvýše $1,2,1$ a Balodisova binární mez pro $k>1$. Vlastnost prefixů plyne hned z ceny binárního kroku. Četnost rovností z této horní meze samotné nezískáme.
- **Arias de Reyna a van de Lune.** [Algorithms for Determining Integer Complexity](https://arxiv.org/abs/1404.2183v2), tvrzení 8, 9 a 12, s. 16–17. Skládání přechodů podle zbytků a odhad přes průměrnou cenu cifry mají předchůdce pro $C(n)$ při přirozené hustotě. Tady musí být každý krok přípustný pro přebytek $C(M_k)-2k$.
- **Amano.** [Integer Complexity and Mixed Binary-Ternary Representation](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29), [publikovaný text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf), věta 3 a (7), věta 4, s. 29:7–8, §5 a věta 9. Minimum přes pořadí smíšených základen je známé. Věta 3 dává odhad Hornerovy ceny samotného čísla. Pro exponent s děliteli 2,3 klesá fixní část ceny o jednu za krok. U 5 je zdejší přírůstek 3 místo 5. Věta 9 pro výběr podle zbytku míří na logaritmickou hustotu.
- **Shriver.** [An Application of Markov Chain Analysis to Integer Complexity](https://arxiv.org/abs/1511.07842v2), lemma 4.1, tvrzení 4.4–4.5, věta 4.7. Markovovo řízení podle zbytku a poměr stacionárních průměrů jsou známé. Věta 4.7 s podmínkou dosažitelnosti stavu 1 pracuje s logaritmickou hustotou. V A se řetězec realizuje jen do vyčerpání kvóty uvnitř jediné rovnoměrné cifry. Pro směšování je společným stavem 0. Koncový podíl je vždy kladný.
- **Konyagin a Oganesyan.** [Upper and lower estimates for integer complexity](https://arxiv.org/abs/2603.20876v2), věty 1–3, s. 2–3 a §2. V uniformní horní mezi po dosazení $M_k$ vyjde $C_{\rm avg}\ln2>2$ u $k$ ($C_{\rm avg}\approx3{,}236$). Dolní věta pro skoro všechna čísla nepokrývá automaticky Mersennovy hodnoty. U obecného pomocného dělitele by přímé zpracování zbytku na exponentu stálo až lineárně v děliteli.

**Kontrola Amanových dvou příkladů.** Ze zveřejněných součtů cifer a stromů pro exponent by vyšly tyto průměrné přebytky.

| Základ $D$ | Fixní část | Průměrná proměnná část |
|---|---:|---:|
| $2^{17}3^{14}$ | $17+28=45$ | $7941127132545/D$ |
| $2^{15}3^{14}5$ | $15+28+3=46$ | $9111121836916/D$ |

V obou řádcích je $D<2^{40}$ a součet obou částí je větší než $160/3$, tedy nad $(4/3)\log_2 D$. [audit_b.py](audit_b.py) ověřuje přesné srovnání. Převzaté dva obří součty jsem znovu negeneroval. **CONDITIONAL** je zde pouze numerická interpretace těchto příkladů při převzetí autorových součtů. Nejsou vstupem žádné z posuzovaných vět.

## 3. Změna základu, přesné váhy a rozsah rešerše

- **de la Bretèche, Stoll a Tenenbaum.** [Somme des chiffres et changement de base](https://www.numdam.org/item/10.5802/aif.3300.pdf#page=5), Annales de l’Institut Fourier 69 (2019), §2.1 s. 2510–2515, zejména (2.8) a střední diskrepance na s. 2515. Užitečný je mezikrok důkazu věty 1.1. Dává pro nezávislé cifry ze dvou krajů abecedy s pevným parametrem prostou normalitu v pravděpodobnosti v multiplikativně nezávislém základu. Parametry $b=2$, $a=D$, $\rho=1/3$ jsou přípustné. Vynucení vedoucí jedničky stojí faktor 3. Přenos přes pevné předpony v A §5 dává po nalezení bloku nulovou limitu. Publikovaný odhad střední diskrepance sám nezajišťuje exponenciální rychlost.
- **Hochman.** [A short proof of Host’s equidistribution theorem](https://arxiv.org/abs/2103.08938v2), věty 1.1, 2.1–2.2, lemma 3.2 a §4.2–4.5. Pro invariantní ergodickou míru s kladnou entropií při násobení dvěma jde o rovnoměrné rozdělení typické reálné orbity při násobení $D$ modulo jedna. Pro konečné řádky v A se mění měřítko s $n$. Z pouhého bodového tvrzení neplyne požadovaná rychlost. Rozdělení do tříd pro martingalové rozdíly, sladění měřítek a Fourierův odhad podmíněných měr mají blízkou předlohu. Srov. též přehled A. Algoma [Recent progress on pointwise normality of self-similar measures](https://arxiv.org/abs/2504.18192v1), věty 1.3, 2.1–2.2.
- **Mauduit a Sárközy.** [On the arithmetic structure of the integers whose sum of digits is fixed](https://matwbn.icm.edu.pl/ksiazki/aa/aa81/aa8122.pdf), Acta Arithmetica 81 (1997), věta 2, (2.22)–(2.25). V binární soustavě požaduje lichý modul do $\exp(O(\sqrt{\ell}))$, kde $\ell$ je menší vzdálenost váhy od krajů. $D^j$ v A je sudé a může být exponenciální v délce.
- **Mauduit, Pomerance a Sárközy.** [On the distribution in residue classes of integers with a fixed sum of digits](https://math.dartmouth.edu/~carlp/PDF/sarkozy06252003.pdf), autorská verze, věty B a C, (3.4), (4.1)–(4.2). Ve větě B zbývá nesoudělnost se základem. Ve větě C vadí vedle omezení modulu i podmínka vzdálenosti od středu do $\nu^{5/8}$ pro délkový parametr $\nu$. Váha $n/3$ je od středu lineárně daleko.
- **Drmota a Mauduit.** [Weyl sums over integers with linear digit restrictions](https://dmg.tuwien.ac.at/drmota/drmota-mauduit-aif.pdf), verze ze 16. 4. 2008, příklad 1.5 a věta 1.7. Poměr počtu nul k jedničkám $2:1$ je přímo v příkladu. Věta má pevnou iracionální frekvenci pro celou vybranou posloupnost. V A jsou frekvence racionální $h/D^j$ a sleduje se mnoho pozic téhož slova.
- **Drmota a Spiegelhofer.** [The joint distribution of binary and ternary digits sums](https://arxiv.org/abs/2501.00850v1), věty 1.1–1.2. Aditivní chyba $o(1/\log X)$ v normalizaci na celý rozsah po dosazení $X=2^n$ nedává relativní úsporu na exponenciálně řídké vrstvě. Ani údaj o jediném ciferném součtu obecně neurčuje cenu každé cifry smíšeného bloku.

**B.** Binární a ternární kroky mají uvedené předchůdce. Pravděpodobnost zániku jednorozměrné procházky, výběr bez vracení, druhý moment a ocenění $v_2(3^j-1)$ jsou standardní a v [reportu](REPORT.md) je odvozuji. V kontrolovaných zdrojích jsem nenašel konkrétní certifikát na 138 bitech ani překážku pro rozpočet měřený po poslední trojce. Obecné tvrzení o první publikaci rovnosti s limsup by vyžadovalo i rešerši podmíněných návratů náhodných procházek.

**Rozsah.** Kromě přímo uvedených primárních prací jsem hledal související výsledky na webu a v plnotextovém indexu arXivu pod kombinacemi výrazů pro Mersennova čísla a Balodisovu mez, smíšené zápisy, předepsaný ciferný součet, velké odchylky, bodovou normalitu, Furstenbergovy průniky a konvoluce. Závěry výše jsou o zkontrolovaných výrocích v uvedených verzích. Pouhá nepřítomnost shody ve vyhledávání nic nedokazuje. Bez samostatné předchozí publikace levného bloku pro exponent, rovnocenného výsledku nebo úplné dřívější věty nelze označit celé A za převzatou větu.
