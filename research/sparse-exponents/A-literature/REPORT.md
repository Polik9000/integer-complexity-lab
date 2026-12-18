# Kdy lze zkrátit binární zápis Mersennova čísla při pevné váze exponentu

**Větev A · 18. 12. 2026 · rozhodnutí PROMISING.** Předkládám úplný argument s malou výpočetní částí k nezávislé oponentuře. Na zadané vrstvě vychází **exponenciální pokles podílu rovností**. Navíc mimo výjimky ušetříme lineárně mnoho jedniček vzhledem k délce exponentu. Přímou publikovanou větu se stejným závěrem jsem v ověřených pramenech nenašel. Nepřisuzuji výsledku světové prvenství.

Rozhodující je převést dělení řízené zbytkem na **jeden pevný základ**. Potom lze analyzovat jednotlivé pozice v tomto základu při předepsaném počtu binárních jedniček. Odhad globální hustoty z H-0004 tento přenos sám neumožňuje.

## 1. Přesné tvrzení a stav důkazu

$C(m)$ je minimum počtu listů 1 ve stromu s vnitřními uzly $+$ a $\times$. Žádný podstrom se nesdílí. Označme

$$
 M_k=2^k-1,\qquad A(k)=C(M_k)-2k,\qquad
 S(n,s)=\{k\in\mathbb N:2^{n-1}\le k<2^n,\ s_2(k)=s\}.
$$

Zde $s_2$ je binární váha včetně vedoucí jedničky. Pro $n\ge2$ má binární konstrukce na $S(n,s)$ přebytek $B(k)=n+s-4$. Výraz *těsný* znamená $A(k)=B(k)$.

**Věta A.** Pro každý pevný uzavřený interval $I\subset(0,1)$ existují $\gamma_I>0$ a $n_I$ tak, že pro všechna celá $n\ge n_I$ a $s$ s $s/n\in I$ platí

$$
 \frac{\#\{k\in S(n,s): C(M_k)>2k+1329n/1000\}}
 {\binom{n-1}{s-1}}\le e^{-\gamma_I n}. \tag{A}
$$

Pokud $\min I>329/1000$, pak pro všechna dost velká $n$ stejná horní mez platí i pro podíl těsných exponentů. Mimo výjimky je úspora aspoň $s-329n/1000-4$ listů. Lze tedy vzít například $I=[33/100,2/3]$ a obecně libovolný kompaktní interval uvnitř $(329/1000,1)$.

**Odpověď na zadání.** Pro $S_r=S(3r,r)$ je binární cena $2k+4r-4$. Mimo výjimky z (A) stačí $2k+3987r/1000$ jedniček. Rozdíl je nejméně $13r/1000-4$, tedy pro dost velká $r$ kladný. Pro nějaké $c>0$ a všechna dost velká $r$ tak

$$
 \frac{\#\{k\in S_r:C(2^k-1)=2k+4r-4\}}{\binom{3r-1}{r-1}}
 \le e^{-cr}.
$$

| Část | Evidence a závislost |
|---|---|
| Binární cena a první tři operace | `LITERATURE`, [I], věta 6 a důsledek 2. Přímá rekonstrukce v §2. |
| Tabulka pro 20 160 stavů | `COMPUTATIONALLY VERIFIED`, dvě celočíselné kontroly v §6. |
| [Lemma B](BLOCK.md) o pevném základu | `PROVEN` jako implikace z explicitní konečné nerovnosti (2). Výpočetní vstup je oddělen. |
| [Lemma D](DIGITS.md) o koncentraci na vrstvě | `PROVEN`, samostatný důkaz bez tabulky. |
| (A) a důsledek pro $S_r$ | `PROVEN` jako implikace B + D v §4, s výše označeným výpočetním vstupem. Bez nedokázané hypotézy. Nejde o formální verifikaci. |

## 2. Co je známo a co se přenáší

**Nejsilnější přímo použitelná obecná mez z kontrolované literatury.** [Iraids a kol., arXiv v1, §3.1, věta 6 a důsledek 2](https://arxiv.org/pdf/1203.6462v1#page=9) dávají Balodisovu binární mez pro každý $k>1$. Zápisy

$$
 M_{2q}=M_q(1+2^q),\quad M_{3q}=M_q(1+2^q(1+2^q)),\quad
 M_{q+1}=(1+1)M_q+1
$$

zvyšují přebytek nejvýše o $1,2,1$. Každá mocnina dvojky zde znamená nový součin dvojic jedniček. Začneme $M_2=1+1+1$ s přebytkem $-1$. Pro vedoucí `11` připočteme jeden krok následníka. Každý další bit $b$ stojí $1+b$. Celkem $-1+(n-2)+(s-1)=n+s-4$. Rovnost u ceny tohoto návodu nic nevypovídá o minimalitě.

**Přenos přes prefix.** Pro $q\ge2$ platí $B(2q+b)=B(q)+1+b$. Přísná úspora pro $q$ tedy přežije libovolnou příponu. Kontrola [EXP-0009](../../../experiments/EXP-0009-mersenne-rank/README.md) v §6 vylučuje šestibitové prefixy 35 až 63. Na $S_r$ zbývají prefixy 32, 33, 34, takže tento test dává pro limsup podílu těsných exponentů horní mez

$$
 (2/3)^5+2(1/3)(2/3)^4=64/243.
$$

Výpočet používá limitu pevného počtu bitů při výběru bez vracení, viz §5. Tato kladná mez je ilustrací omezení konečného testu.

**Smíšené základy.** Pro $D=2^a3^b>1$ a $0\le d<D$ položme $w_1(0)=0$ a

$$
 w_D(d)=\min_{p\in\{2,3\},\ p\mid D}
 \{p-1+(d\bmod p)+w_{D/p}(\lfloor d/p\rfloor)\}.
$$

Z předchozích stromů indukcí $A(Dq+d)\le A(q)+w_D(d)$ pro $q\ge1$. Je to adaptace [Arias de Reyna a van de Lune, tvrzení 8, 9 a 12](https://arxiv.org/pdf/1404.2183v2#page=16) a [Amano, ISAAC 2022, věta 3, (7)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf#page=7). Při stejném pořadí dělitelů stojí Amanova Hornerova konstrukce pro hodnotu čísla o jednu jedničku více na každý krok s dělitelem 2 nebo 3 než náš přírůstek přebytku na exponentu. Pro Amanův blok $(17,14)$ je již $45+E_{17,14}>57$, kdežto $\frac43\log_2(2^{17}3^{14})<160/3$, neboť $2^{17}3^{14}<2^{40}$. Tento konkrétní přepočet nestačí.

[Shriverova věta 4.7](https://arxiv.org/pdf/1511.07842v2#page=11) a [Amanova věta 9](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf#page=11) dávají pro příslušné postupy logaritmickou hustotu. [Konyagin a Oganesyan, v2, věty 1–3](https://arxiv.org/pdf/2603.20876v2#page=2) pracují s obecnou celočíselnou složitostí. Přímé dosazení $M_k$ do jejich uniformní meze má koeficient u $k$ větší než 2. [SOURCES.md](SOURCES.md) uvádí ověřená místa, předpoklady a rozsah rešerše včetně prací o ciferných součtech.

## 3. Nezávislá kontrola H-0004 a mez globálního argumentu

**Vstup.** [PR #13](https://github.com/Polik9000/integer-complexity-lab/pull/13) byl při založení větve otevřený, nezměněný na [536c5ddab793c271b338a2e0a3aad023664e9319](https://github.com/Polik9000/integer-complexity-lab/commit/536c5ddab793c271b338a2e0a3aad023664e9319), šest commitů před `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`, bez divergence. Větev `research/sparse-exponents-a-literature` vznikla přesně z této revize. Základem PR je `research/mersenne-root-certificates`. Reviduji [§7.2–7.4](../../2026-12-18-mersenne-rank-cs.md) a [H-0004](../../../hypotheses/H-0004-rare-tight-exponents.md), bez změny centrálních statusů. Nové dolní certifikáty čísel $M_{67},M_{68},M_{69}$ nejsou premisou a neopakoval jsem velké exaktní běhy ani Lean z #13.

**Kontrola globální věty.** Pro $D=96$ dává šest pořadí trojky mezi dvojkami počty $1,11,28,30,17,7,1,1$ u cen 7 až 14. Součet 945 a $2^{105}<96^{16}$ zaručují průměr na bit pod $3/2$. Pro úplné délkové vrstvy v základu $D$ jsou koncové cifry rovnoměrné a nezávislé. Rozptyl součtu roste nejvýše lineárně s délkou, takže mimo podíl jdoucí k nule je cena na bit pod libovolnou pevnou hranicí mezi příslušným průměrem a $3/2$. V binárních vrstvách je naopak $B(k)/\log_2 k$ v pravděpodobnosti blízko $3/2$. Stačí sjednotit dvě výjimečné množiny.

Také kvantitativní verze **pro všechny exponenty dohromady** prochází. Zvolme $D_0=2^{16}3^3$, $z=6/5$, $v=7/8$, $F=D_0^{-1}\sum_{d<D_0} z^{w_{D_0}(d)}$, $c_0=293/200$. [Audit](audit.py) potvrzuje

$$
 D_0^{293}>2^{6080},\quad D_0 F^{300}<z^{9120},
 \quad 4((1+v)/2)^{600}<v^{279}.
$$

Těsnost implikuje $A(k)\ge c_0\log_2 k$ nebo $B(k)\le c_0\log_2 k$. V první větvi pro $D_0^t\le k<D_0^{t+1}$ musí součet cen $t$ koncových cifer dosáhnout alespoň $152t/5-O(1)$. Vedoucí cifru vždy lze vyjádřit s omezenou cenou. Součet vah $z$ umocněných na cenu přes všechny koncovky je $(D_0F)^t$, takže počet je $O((D_0Fz^{-152/5})^t)=O(D_0^{299t/300})$. Ve druhé větvi pro $2^t\le k<2^{t+1}$ je v koncovce nejvýše $93t/200+O(1)$ jedniček. Součet vah $v$ umocněných na jejich počet dává $O(((1+v)v^{-93/200})^t)=O(2^{299t/300})$. Sečteme dvě geometrické řady každou po poslední zasaženou vrstvu. Pro $T(X)=\#\{2\le k\le X:A(k)=B(k)\}$ tedy $T(X)=O(X^{299/300})$. Důkaz používá ověřenou konečnou aritmetiku, nezávislost soustav nepotřebuje.

**Ostré měřítko.** Pro $n=3r$ je

$$
 |S_r|=\binom{3r-1}{r-1}=\tfrac13\binom{3r}{r}
 =\Theta(2^{n h_2(1/3)}/\sqrt n),\quad
 h_2(x)=-x\log_2 x-(1-x)\log_2(1-x).
$$

Například poslední odhad plyne bez asymptotického vzorce pro faktoriály. Pro $Y\sim{\rm Bin}(n,1/3)$ je $r$ modus. Rozptyl $2n/9$ soustředí kladnou část hmoty do $O(\sqrt n)$ míst, takže pravděpodobnost modu je $\gg1/\sqrt n$. Pro $0\le j<\sqrt n$ je poměr pravděpodobností u $r+j+1$ a $r+j$ roven $(2r-j)/(2r+2j+2)\ge1-O(1/\sqrt n)$. Násobení nejvýše $\sqrt n$ poměrů ukazuje, že na tolika místech je alespoň konstantní násobek maxima, což dává opačnou nerovnost. Vydělení hmotností jednoho slova uzavírá odhad.

Globální mocnina by pro pouhé dělení počtů potřebovala exponent **pod** $h_2(1/3)=\log_2 3-2/3\approx0{,}918296$ nebo dostatečnou dodatečnou úsporu na hranici. Sjednocení všech $S_r$ až do $X$ má samo jen $O(X^{h_2(1/3)})$ prvků sečtením geometrické řady přes $3r\le\log_2 X+1$. Ostrá nerovnost $h_2(1/3)<299/300$ plyne už z $3^5<2^8$. A pro binární větev s prahem $c_0$ je skutečný exponent počtu $h_2(93/200)>h_2(1/3)$, protože do hranice $93t/200+O(1)$ dominuje poslední binomický člen až na konstantní faktor geometrické řady. Jeho exponent plyne stejně jako u modu výše se změnou parametru na $93/200$.

**Proč nepomůže jen ladění prahu.** Pro tabulku $D_0$ položme $\bar w=D_0^{-1}\sum_{d<D_0}w_{D_0}(d)$. Poměr $\bar w/\log_2D_0$ leží mezi $1{,}430$ a $1{,}431$ (přesná kontrola v §6). Při jakémkoli prahu $c\le4/3$ tedy výjimka definovaná vysokou **cenou tohoto návodu** zabere skoro celou úplnou vrstvu v základu $D_0$. Pro $c>4/3$ zahrne nízká binární větev celé $S_r$ pro velká $r$. Ani přesné optimalizování obou ocasů zvlášť zde nepomůže. Dokonce podle lemmatu D se normalizovaná cena téže blokové konstrukce na $S_r$ soustředí kolem hodnoty nad $1{,}430$, bez ohledu na závislost bitů. Tento negativní výsledek se týká konkrétního návodu a nevylučuje lepší výrazy.

## 4. Vlastní přídavek a důkaz věty A

Pro kvalitativní cíl díky přenosu z §5 stačí najít **jeden pevný základ** $D$ s lichým prvočinitelem a realizovatelnou cenou $w$ tak, že pro každé $q\ge1$ a $0\le d<D$ platí $A(Dq+d)\le A(q)+w(d)$ a $(D\log_2D)^{-1}\sum_{d<D}w(d)<4/3$. [Lemma B](BLOCK.md) tento mezikrok splňuje s rezervou.

- Násobení exponentu pěti a sedmi využívá kladné rozklady geometrických součtů s přebytkem 3 a 4. K dosavadním dělitelům 2 a 3 tak přibývají další dvě volby.
- Pro každý zbytek modulo 20 160 určuje konečná tabulka dělitele a korekční člen. Nerovnost (2) lemmatu B zajišťuje po započtení korekce střední úsporu alespoň $1/10000$ na krok proti $1{,}329\log_2 p$. Korekce se v součtu vyruší až na krajní hodnoty.
- Z četností použití dělitelů vytvoříme pevné počty faktorů s malou rezervou. Dokud zbývá požadovaný faktor, rovnoměrný zbytek v novém základu simuluje přesně příslušný krok řetězce. V důkazu B se započítávají i neúspěšné dráhy a nepoužité faktory. Řetězec se nikde nepředpokládá na vstupu z $S_r$.

**Dokončení.** Zafixujme $D$ z B, $\alpha=\log_2 D$, $\mu=D^{-1}\sum w_D(d)$ a $\lambda=1329/1000$. Potom $\Delta=\lambda\alpha-\mu>0$. Pro $n$-bitové $k$ položme $J=\lfloor(n-1)/\alpha\rfloor$ a označme jeho posledních $J$ cifer v základu $D$ odspodu $d_1,\ldots,d_J$. Vedoucí podíl $q=\lfloor k/D^J\rfloor$ splňuje $1\le q<2D$, takže jeho přebytek je shora omezen konstantou $K_D$, například cenou nejdražšího z příslušných binárních návodů včetně výjimky $M_1=1$.

[Lemma D](DIGITS.md) s $\varepsilon=\Delta/2$ pro každou vrstvu $S(n,s)$ z §1 vyloučí podíl nejvýše $e^{-\gamma_I n}$. Na zbytku opakované použití B dává

$$
 A(k)\le K_D+\sum_{j=1}^J w_D(d_j)
 \le K_D+J(\lambda\alpha-\Delta/2)
 \le \lambda n + K_D-J\Delta/2\le\lambda n
$$

pro dost velká $n$. Volba $D$ předchází volbě $n$ a celý odhad je stejnoměrný pro uvedené $s$. Tím je dokázáno (A). Argument nepotřebuje žádnou dolní mez na $C(M_k)$ ani hypotézu o přesnosti mocnin dvou.

## 5. Kratší přenos pouhé limity a kontrola změny míry

**Alternativní důkaz bez rychlosti.** Využijme jen B s poměrem pod $4/3$ a [de la Bretèche, Stoll, Tenenbaum, důkaz věty 1.1, §2.1, s. 2510–2515](https://www.numdam.org/item/10.5802/aif.3300.pdf#page=5). Pro pevné $p=1/3$ jejich odhad střední diskrepance s $b=2,\ a=D$ dává konvergenci četností všech $D$ cifer k $1/D$ v pravděpodobnosti při nezávislých binárních bitech s parametrem $p$. Základy jsou multiplikativně nezávislé. Podmínění na vedoucí jedničku zvětší pravděpodobnost výjimky nejvýše $1/p$-krát. Případná změna počtu sledovaných cifer o omezený počet nevadí. Binární váha dělená délkou přitom konverguje k $p$ podle odhadu rozptylu. Srovnáním cen jako v §4 je pravděpodobnost těsnosti $m$-bitového prefixu v tomto modelu $o(1)$ pro $m\to\infty$.

Teď nejprve **fixujme** $m\ge2$ a nechme $r\to\infty$. Na $S_r$ má každý konkrétní $m$-bitový prefix s $a$ jedničkami za vedoucím bitem pravděpodobnost

$$
 \frac{\binom{3r-m}{r-1-a}}{\binom{3r-1}{r-1}}
 =\frac{(r-1)_{\underline a}(2r)_{\underline{m-1-a}}}
 {(3r-1)_{\underline{m-1}}}
 \longrightarrow p^a(1-p)^{m-1-a},
$$

kde dolní index s čarou značí klesající faktoriál. Těsnost celého slova vyžaduje těsnost prefixu. Sečtením přes konečnou množinu těsných prefixů dostaneme limsup omezený jejich pravděpodobností v nezávislém modelu. Teprve teď necháme $m\to\infty$. Závěr je nula. Stejná úvaha platí pro $s/n\to p\in(0,1)$, je-li cena na bit ostře pod $1+p$.

**Co by bylo chybné.** Při přesné váze nejsou volné bity nezávislé. Pro dva různé nevedoucí bity je kovariance $-p_n(1-p_n)/(n-2)$, $p_n=(s-1)/(n-1)$, jak plyne z výběru bez vracení. Pouhé $o(1)$ v nezávislém modelu nestačí vydělit pravděpodobností přesné váhy, která je na $S_r$ řádu $1/\sqrt r$. Kratší důkaz se tomuto dělení vyhýbá. Pro exponenciální verzi lemma D nejprve dokazuje exponenciální odhad za nezávislosti pomocí oddělených skupin bitů, teprve poté podmiňuje na modus binomického zákona.

**Další přímé pokusy.** [Drmota a Mauduit, příklad 1.5 a věta 1.7](https://dmg.tuwien.ac.at/drmota/drmota-mauduit-aif.pdf#page=3) zachycují právě poměr dvou nul na jedničku. Jejich pevná iracionální frekvence se liší od potřebných proměnlivých racionálních frekvencí. [Drmota a Spiegelhofer, věta 1.1](https://arxiv.org/pdf/2501.00850v1#page=2) mají pro dvojici ciferných součtů aditivní chybu $o(1/\log N)$ po normalizaci. Při $N=2^n$ je celá naše vrstva relativně exponenciálně menší než $1/n$. Ani kongruenční věty [MS, věta 2] a [MPS, věty B–C] v [přehledu](SOURCES.md) nepokrývají potřebné moduly a odchylku váhy současně.

## 6. Reprodukce a konečné kontroly

**`COMPUTATIONALLY VERIFIED`.** Z kořene repozitáře s [kódem na 0ff705c](https://github.com/Polik9000/integer-complexity-lab/tree/0ff705cbb557befb4755b87d256c21201c911e9a/research/sparse-exponents/A-literature) spusťte v Bashi následující příkazy. První příkaz s Pythonem ověřuje celý konečný vstup do B. Zbývající kroky slouží k auditu. Závislosti tvoří standardní knihovna Pythonu a pro druhou implementaci Node.js.

```bash
set -e
A=research/sparse-exponents/A-literature
tmp=$(mktemp -d)
python3 "$A/certificate.py" --emit "$tmp/potential.csv"
python3 "$A/certificate.py" --check "$tmp/potential.csv"
python3 "$A/audit.py" "$tmp/potential.csv"
node --single-threaded --max-old-space-size=256 "$A/replay.mjs" < "$tmp/potential.csv"
sed -E 's/^-?[0-9]+,/0,/' "$tmp/potential.csv" > "$tmp/mutated.csv"
if node --single-threaded --max-old-space-size=256 "$A/replay.mjs" < "$tmp/mutated.csv" 2> "$tmp/negative.log"; then exit 1; fi
grep -F 'inequality failed for state 1' "$tmp/negative.log"
sha256sum "$tmp/potential.csv"
```

- [certificate.py](certificate.py) generuje dvojice $h(x),p(x)$ pro $x=0,\ldots,20159$ v pořadí podle stavu. CSV bez záhlaví má 153 704 bajtů a SHA-256 `e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa`. Dělitele 2, 3, 5 a 7 používá po řadě 15 498, 2 875, 1 317 a 470 stavů. Čtyři negativní kontroly odmítly nulový potenciál, chybějící řádek, dělitel 1 a poškození hodnoty v nule.
- [replay.mjs](replay.mjs) kontroluje stejný soubor nezávislou implementací přes `BigInt`. Nepoužívá mezikrok $1{,}33$ ani tabulku logaritmů. Pro každé $x$ ověřuje přímo $p[10000(a_p+(x\bmod p))+1-h(x)]+\sum_{j<p}h(y_j)\le\lfloor\log_2(p^{13290p})\rfloor$. Nejmenší celočíselná rezerva je 24, poprvé v $x=16667$. Vynulování potenciálu selže ve stavu 1. První pokus změnit pouze počáteční hodnotu na její už existující hodnotu nezměnil data a nepočítá se jako negativní test.
- [audit.py](audit.py) přes [striktní parser](../../../algorithms/expression.py) kontroluje 272 stromů pro $1\le q\le16$, všechny čtyři dělitele a všechny jejich zbytky. Dále kontroluje 93 svědků pro $35\le k\le127$. Pro 35–39 je sestaví přímo, 40–69 čte z EXP-0008 a následující vytvoří z prefixů. Přísná úspora vyšla v 87 případech. Pro $64,\ldots,69$ pouze ověřil cenu svědka shodnou s binární. Pro $127$ stojí cesta přes 63 celkem 260 listů a přes 42 celkem 259. Přepočet histogramů [EXP-0009](../../../experiments/EXP-0009-mersenne-rank/structures.json) pro $96,192,9216,1769472$ dal součty $945,2161,176545,52526047$. Shoduje se i hash největšího vektoru a racionální [moment](../../../experiments/EXP-0009-mersenne-rank/density.json). Pro ohraničení poměru v §3 stačí $\lfloor\log_2(D_0^{10000})\rfloor=207548$.
- **Další test provedený v této větvi.** Pro počáteční zbytky $0,1,105,110,210,637,10146,16667,20159$ a všechny vyšší části $0\le z<210$ ověřuje `audit.py` simulaci z lemmatu B. Povolí jednu kopii každého dělitele a zastaví před prvním opakováním. Všech 669 různých historií mělo v 1 890 vstupech přesnou předpovězenou násobnost $210/\prod p_i$. Po 1 až 4 děleních se zastavilo 765, 327, 193 a 605 vstupů. První zkušební výběr pokrýval jen délky 1–2, proto byly přidány případy s delší historií. Tento test nenahrazuje obecnou indukci.

**Provozní záznam.** Linux x86-64, Intel Xeon Platinum 8370C, CPU 0 přes `taskset`, limit virtuální paměti 2 GiB, Python 3.12.16 a Node 24.24.0. Časy jsou údaje z jednoho průchodu. U Node se CPU měří od startu procesu a uplynulý čas až po načtení modulů, takže se tyto dva údaje nedají přímo porovnat. Všechny matematické kontroly probíhají nad celými čísly nebo přesnými zlomky.

| Běh | CPU v sekundách | Uplynulý čas v sekundách | Maximum RSS v KiB |
|---|---:|---:|---:|
| Generování a ověření | 0,7358 | 0,7350 | 14 848 |
| Načtení a ověření | 0,0640 | 0,0651 | 16 760 |
| Stromy, histogramy, historie | 0,8991 | 0,9187 | 20 948 |
| Nezávislý přepočet v Node | 0,3163 | 0,0978 | 50 868 |

Při volbě modulu jsem zkoušel i jiné sady dělitelů a velikosti tabulky. Předběžné pokusy s cenami konstrukcí měly nejvýše 1 036 800 stavů pro výběr podle zbytku, pod 137 000 KiB RSS a dohromady méně než 15 CPU sekund. Nejsou vstupem žádné meze. Celkový výpočet včetně opakování zůstal s rezervou v limitu 15 CPU minut. Nebylo provedeno exaktní hledání $C(M_k)$. Místní prostředí nemá `pytest` ani jeho instalační balíček v cache, takže zde nelze tvrdit lokální průchod celorepozitářové sady. Výše uvedené kontroly běží samostatně.

## 7. Meze závěru a další rozhodnutí

**Podmínky a otevřené body.** Důkaz používá konstantní základ, pevný interval uvnitř $(0,1)$ a dost velké délky. Nedává praktický počátek platnosti, optimální exponent výjimek, přesné ceny jednotlivých čísel ani výsledek pro váhu jedna. H-0003 zůstává mimo závěr. Žádná heuristika o náhodnosti zbytků ani domněnka o optimálnosti stromů nevstupuje do důkazu.

**Proč PROMISING.** Z literatury pochází binární konstrukce, princip smíšených základen, volba dělitele podle zbytku a kvalitativní práce s vychýlenou mírou. Vlastní přídavek spočívá v konkrétní ceně na exponentu s kontrolou potenciálu, převodu na pevný blok a důkazu exponenciální koncentrace při přesné váze. Výsledkem je odhad pro vrstvu, na níž dřívější globální mocnina připouštěla i stoprocentní těsnost.

Doporučuji nezávisle oponovat především §4 lemmatu B a §4 lemmatu D. Pro rozhodnutí **KNOWN** by stačil dřívější ověřený zdroj se stejnou limitou nebo s realizovatelným pevným blokem o ceně na bit pod $4/3$ pro základ s lichým prvočinitelem, protože pak stačí §5. Pokud by selhala vazba skutečných dělení na řetězec, bylo by nutné znovu otevřít právě mezikrok z §4. Selhání pouze exponenciálního odhadu v D by samo nevyvrátilo kvalitativní argument přes prefixy.
