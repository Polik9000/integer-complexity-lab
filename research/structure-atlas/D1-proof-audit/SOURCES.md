# D1 · Kontrola primárních pramenů

Kontrolováno 21. prosince 2026 vůči [zdrojům Atlasu C](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/SOURCES.md). Níže uvádím konkrétní znění předpokladů vlastními slovy. Stav `LITERATURE` označuje výsledek čtený v uvedeném prameni. Kde se o něj opírá důkaz, rozlišuji kontrolu aplikace a případnou vlastní náhradu. Čísla stran patří vždy odkazované verzi.

## 1. Kterou otázku výsledek řeší

**H. Altman, Integer Complexity: Algorithms and Computational Results.** [Preprint v2, s. 2–3 a 8–9](https://arxiv.org/pdf/1606.03635v2#page=8), definice 1.1, 1.3, 1.4, věty 1.2 a 1.5, §2.4, otázka 2.5 a tabulka 1. [Časopisecká verze, Integers 18 (2018), A45](https://math.colgate.edu/~integers/s45/s45.pdf#page=10), definice 2–3, věta 2 a **otázka 2 na s. 10**, tabulka 1 na s. 11. Zkontrolována i sazba otázky v časopiseckém PDF.

- $K(n)$ je nejmenší nezáporný exponent, po němž je násobek stabilní. Stabilní cena používá libovolný takový exponent a odečet trojnásobku exponentu. $\Delta$ je běžná cena minus stabilní cena. Zdejší pokles $d_j$ je Altmanův rozdíl defektů s jeho indexem $k=j-1$. První přísný pokles sám neurčuje $K$.
- Autor odděluje přirozenou hustotu nestabilních čísel, explicitní horní mez pro $K$ nebo $\Delta$ a možnost libovolně velkých hodnot. Věta o vypočitatelnosti tyto tři části sama neřeší. V otázce není omezení na prvočísla ani podmínka optimálního řádu horní meze.
- Původní tabulka představuje empirické začátky s možností pozdějších poklesů. Starší kontext je i v [Altmanově disertaci](https://hjaltman.github.io/thesis-FIXED.pdf#page=133), otázka 5.1.11, tabulky 5.1 a 6.1. Výskyt každého předepsaného nekonečného průběhu s konečným nosičem má jiné kvantifikátory.

**Verdikt.** Definice souhlasí. Číslování 2.5 patří preprintu. [REPORT.md](REPORT.md) vyhodnocuje všechny tři části samostatně.

## 2. Které výsledky důkaz skutečně potřebuje

### A a E

**H. Altman a J. Zelinsky, [Numbers with Integer Complexity Close to the Lower Bound](https://arxiv.org/pdf/1207.4841), §§2–3.** Věta 2.5(1) dává pro každé kladné $m$ nějaké stabilní $3^K m$, část (2) stabilitu pro defekt ostře menší než 1. Definice 3.1–3.2 a 3.5 a tvrzení 3.3–3.4 vymezují aditivní nerozložitelnost, těsné součiny a přeskupování jejich faktorů. Tvrzení 3.9 o přenosu na podprodukt předpokládá těsný rozklad. Příklad 4838 na s. 9 připouští všechny tři binární řezy, ačkoli rozklad na tři prvočísla není optimální.

**Kontrola.** V [rekonstrukci §§1–4](PROOF-RECONSTRUCTION.md) jsou existence minima, přeskupování, logaritmická mez, ciferná nerovnost i explicitní uniformita dokázány přímo pro obě gramatiky. Z citované věty o existenci pro pevné $m$ se nikde neodvozuje jednotný index pro proměnná $m$. Žádná věta o low-defect polynomech ani malá počítačová klasifikace není axiomem A či E.

### E o počtu prvočíselných dělitelů a složené vstupy v C

**L. Euler, [Theoremata arithmetica nova methodo demonstrata](https://scholarlycommons.pacific.edu/euler-works/271/), E271, Novi Commentarii 8 (1763), 74–104.** Zkontrolován [text v překladu, věty 10 a 11, §§51 a 55](https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/Euler-Kreis%20Mainz/271.pdf#page=22). Řád $x$ modulo $N$ při $\gcd(x,N)=1$ dělí počet invertibilních tříd. Tedy $x^{\varphi(N)}\equiv1\pmod N$. Není potřebná rovnost řádu s $\varphi(N)$.

**Kontrola.** Používá se $x=3$ a $N=p^{1+\nu_p(N_{k_0})}$ nebo $N=p$, vždy $p\ne3$. Platí i pro nulovou počáteční valuaci a pro $p=2$. Samostatný důkaz permutací jednotek je v §9.

### B, C a neomezený rozdíl v D

**A. Selberg, [An Elementary Proof of the Prime-Number Theorem](https://www.math.lsu.edu/~mahlburg/teaching/handouts/2014-7230/Selberg-ElemPNT1949.pdf#page=2), Annals of Mathematics 50 (1949), 305–313, s. 305, (1.1)–(1.2), [DOI](https://doi.org/10.2307/1969455).** Pro $\vartheta(x)=\sum_{p\le x}\log p$ je $\vartheta(x)/x\to1$. Ověřeno i v sazbě článku.

**Kontrola.** Rozdíl na $3^m,3^{m-1}$ je $(2/3+o(1))3^m$. Podělením $m\log3$ získáme postačující dolní mez. Čtvrtý moment je v C dokázán na všech slovech, výjimky jsou odečteny absolutním počtem. Věta o prvočíslech v krátkých intervalech, v aritmetických posloupnostech či s předepsanými číslicemi ani výsledky o stabilních prvočíslech se nepoužívají.

### Malá čísla v TRANSFER a v protipříkladech

**Altman, [preprint, věta 8.2(1)–(2), s. 30–31](https://arxiv.org/pdf/1606.03635#page=30), [Integers, věta 9(1)–(2), s. 37–38](https://math.colgate.edu/~integers/s45/s45.pdf#page=37).** Mezi nestabilními čísly většími než 1 má 107 nejmenší hodnotu a také nejmenší **běžný** defekt. Část (3) se týká stabilního defektu a pro tuto aplikaci není vhodná.

**Kontrola.** První část pokrývá $2,\ldots,106$ v gramatice $C$. Výjimka 1 je podstatná. Pro 230 se použije právě část (2) s ostrým srovnáním $3^{17}107^3<3^{16}230^3$. Přechod ke gramatice $I$ je oprávněn u konkrétních čísel pouze s odpovídající horní konstrukcí nebo s doloženým $I(n)=C(n)$, protože $I_*(n)\ge C_*(n)$. V D pro 73 je přímý důkaz. Článek popisuje výpočet pokrytí a část enumerace neuvádí. V §12 proto nezávisle ověřuji přesně potřebné malé stability pomocí redukce na 512. Všeobecné minimum nestabilního defektu tím znovu nedokazuji.

## 3. Low-defect polynomy, případ 73 a priorita

**H. Altman, [Integer Complexity: Representing Numbers of Bounded Defect](https://arxiv.org/pdf/1603.06122), věta 1.5, tvrzení 2.8 a věta 4.9.** Pro každé reálné $s\ge0$ lze čísla s $\delta(n)<s$ reprezentovat konečně mnoha polynomy na nezáporných mocninách tří s možným vnějším faktorem $3^j$. Jejich koeficienty jsou nezáporné celé. V [algoritmickém článku](https://arxiv.org/pdf/1606.03635#page=16) definice 3.22 a věta 3.23 rozlišují pokrytí vedoucích členů a rozšířené polynomy pro všechna čísla pod mezí. Lemma 6.1 na s. 22 předpokládá pevný polynom s nezápornými celočíselnými koeficienty a nenulovým konstantním členem, základ větší než jedna a nezáporné celočíselné exponenty.

**Kontrola.** Pro pevné striktní omezení defektu stačí sečíst váhy koeficientů každého polynomu a vzít maximum. Pro neostré omezení zvětšíme práh. To již dává kvalitativní neomezenost defektu $3^k-1$, neboť váha je $2k$. Samo pokrytí neposkytuje zdejší úplný seznam všech těsných kořenů. Lemma 6.1 nelze aplikovat na neomezený vnější faktor tak, jako by rozšířený polynom měl nenulový konstantní člen.

**H. Altman a J. Arias de Reyna, [Integer Complexity: Stability and Self-Similarity](https://arxiv.org/pdf/2111.00671#page=6), v6, věty 1.18 a 1.20 a §5.1.** V 1.18(1) je $a$ stabilní u $a3^k+1$. V 1.18(2) se pro $b(a3^k+1)$ požaduje stabilní $ab$ a $C(ab)=C(a)+C(b)$. Obě části zahrnují všechny vnější exponenty. V 1.20(1) je $ab$ stabilní, $C(a)+C(b)=C(ab)+1$, $b>1$ a $a$ stabilní. Pro všechny vnější exponenty přibývá v části (2) stabilita $b$.

**Kontrola.** Tyto speciální věty se v C nepoužívají jako obecný výsledek o $a3^k+b$. Zejména nelze ztotožnit nestabilní koeficienty v indukci E se stabilním $a$ z 1.18(1). [Reference 8 na s. 38](https://arxiv.org/pdf/2111.00671#page=38) ohlašuje práci *The Complexity of q·3ᵏ+r*.

**J. Arias de Reyna, [Arithmetical Self-Similar Compact Sets](https://math.colgate.edu/~integers/y21/y21.pdf#page=13), Integers 24 (2024), A21.** Věta 2 identifikuje funkci na $K$ se stabilní běžnou složitostí. §4.2 na s. 13–14 popisuje modifikaci s přírůstky a součiny a uvádí ekvivalenci $H=K$ se shodou stabilních cen. Poznámka 2 uvádí konečný test pro $k=21$, vnější exponenty 0 až 54. [Preprint §5.2 a reference 12](https://arxiv.org/pdf/2302.06224#page=11) výslovně připisuje cenu $3k+19$ pro dost velká $k$ v běžné gramatice ohlášené práci.

**Kontrola.** Přijímám implikaci C7 za uvedené identifikace. Článek neobsahuje obdobně podrobnou konstrukci druhého kompaktu jako pro $K$. Samotná D neprokazuje všechny topologické axiomy. U čísla s $k=21$ výpočet do 54 neuzavírá konec. D také neudává tak nízký práh. Dříve oznámenou cenu u 73 nelze vydávat za zjištění priority C.

**Vymezení rešerše.** Ověřil jsem uvedené texty, hledal pod názvem ohlášené práce, podle autorů a spojení *integer complexity*, *stabilization length*, *unstable numbers*, *drop patterns* a *unbounded* včetně hledání v tělech preprintů. Nemám ověřené plné znění ohlášené práce k obecné afinní rodině. Rozsah možného překryvu je `UNVERIFIED`. Prioritu E ani A nepotvrzuji. Jejich zdejší důkaz na tomto rukopisu nezávisí.

## 4. Kontext a další důsledky

- J. Arias de Reyna a J. van de Lune, [The question “How many 1’s are needed?” revisited](https://arxiv.org/pdf/1404.1850#page=9), §4.2, domněnka 1. Jde o nekonečné horní limitní chování rozdílu $C(n-1)-C(n)$. Směr znaménka souhlasí. Přesná realizace v §5 je silnější.
- Stejní autoři, [Algorithms for Determining Integer Complexity](https://arxiv.org/pdf/1404.2183#page=7), tvrzení 5 a §2.8. Nejmenší sčítanec v minimalizujícím součtu je aditivně nerozložitelný v optimu. Tím není dána opačná existence pro každé $t$. Věta C ji dokazuje zvlášť.
- J. Iraids a kol., [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/pdf/1203.6462), věta 1 pro $n>1$, důsledek 2 pro exponent $n>1$, §§5.2–5.4. Ověřen údaj o Fullerově prvočísle 353 942 783, rozlišení ceny přírůstku a celkového minima i rozsah Observation 2. Formule pro $j=0$ by dávala 0 místo $C(1)=1$. V [H-0003](https://github.com/Polik9000/integer-complexity-lab/blob/3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8/hypotheses/H-0003-iraids-observation2-all-j.md) je relevantní $j\ge1$.
- J. Čerņenoks a kol., [Integer Complexity: Experimental and Analytical Results II](https://arxiv.org/pdf/1409.0446#page=5), §2.1, tvrzení 1 a věta 1 pracují se spodní mezí váhy mocnin prvočísel za podmínek na cenu. Q. He, [Improved Algorithms for Integer Complexity](https://arxiv.org/pdf/2308.10301), příloha A.1–A.3, a S. Konyagin a K. Oganesyan, [Upper and Lower Estimates for Integer Complexity](https://arxiv.org/pdf/2603.20876), věty 1–2, řeší jiné odhady či konečné výpočty. Žádný z těchto výsledků se nemusí přenášet na celou trajektorii.
- Primární definice OEIS jsem ověřil v pevné verzi exportu. [A189124](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq/A189/A189124.seq) vyžaduje ostré překonání přírůstku a všech součinů. Věta C s $t=6$ tedy dává nekonečnost i na složených číslech. [A189123](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq/A189/A189123.seq) je slabší, [A189125](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq/A189/A189125.seq) vyžaduje prvočísla. [A380464](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq/A380/A380464.seq) stačí levnější násobek, což plyne i s pevným násobitelem 2. [A244743](https://github.com/oeis/oeisdata/blob/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq/A244/A244743.seq) vybírá nejmenší svědky přesných rozdílů. §5 zaručuje existenci těchto minim, neurčuje jejich hodnoty.

Údaje OEIS slouží k překladu důsledků do definic posloupností. Žádný jejich tabulkový člen není předpokladem analytické věty.
