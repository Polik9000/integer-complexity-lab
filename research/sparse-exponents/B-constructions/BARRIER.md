# Kdy omezení počtu ztrojení znemožní pokrytí

Druhé pomocné lemma k [reportu](REPORT.md). Jde o výsledek pro přesně
vymezené cesty. Neudává dolní mez na $C(M_k)$.

## Lemma 2 · Rozpočet podle váhy předpony

Použijme začátky 2, 3 a případně ověřené výrazy pro 20 až 69.
Cesta má kroky $q\mapsto pq+d$ s přírůstkem přebytku $p-1+d$,
$p=2,3$, $0\le d<p$. Fixujme celé $K\ge0$. Povolme všechny čistě
binární cesty. Z ostatních cest odstraňme koncové binární kroky.
Nechť $n$ je takto získaná předpona končící krokem se základem 3
a $b$ počet všech trojkových kroků. Povolme cestu, pokud

$$
 b\le K+\frac{H(n)-1}{10000}.
$$

Označme $F_r(K)$ počet $k\in S_r$, kde žádná taková cesta nepodstřelí
$2k+B(k)$. Pak **pro každé pevné $K$** platí

$$
 \liminf_{r\to\infty}\frac{F_r(K)}{|S_r|}>0.
$$

Stejné omezení tedy postihuje každý pevný strop na počet trojek.
Platí i pro omezení $b\le f(H(n))$ s $f(u)=o(u)$, neboť se vejde
pod uvedený strop pro vhodné $K$. Odložené binární bity nesmějí
zpětně navyšovat rozpočet. Pro rozpočet měřený až na cílovém $k$
takový závěr z důkazu neplyne.

**Stav.** Níže je obecný důkaz, předložený k nezávislé revizi
(konzervativní štítek ICL `CONJECTURE` do revize). Používá jen dvě
snadno kontrolovatelné podmínky na začátky. Jejich kontrola pro
archiv je `COMPUTATIONALLY VERIFIED`. Případná chyba důkazu by
znovu otevřela odpovídající krok. Tvrzení by vyvrátilo pevné $K$
a posloupnost vrstev s podílem nerozhodnutých jdoucím k nule.

## Důkaz

### 1. Přísná cesta potřebuje malý součet cifer

Pišme $s$ pro začátek, $c_s$ pro jeho cenu po odečtení $2s$.
Všechny zdejší začátky mají $2\le s<128$,

$$
 c_s\ge\lfloor\log_2 s\rfloor-3,\qquad
 c_s=B(s)\quad\text{je-li }s\text{ mocnina dvou}.
$$

Kontrolu poskytuje [test](test_barrier.py). Po $a$ dvojkových a $b$
trojkových krocích má exponent $n$ délku $L$, součet všech připsaných
cifer je $D$ a

$$
 s2^a3^b\le n<(s+1)2^a3^b,\qquad
 L-1\le\lfloor\log_2 s\rfloor+a+2b.
$$

Druhá nerovnost plyne z $s+1\le2^{\lfloor\log_2 s\rfloor+1}$
a $3\le4$. Přebytek je $c_s+a+2b+D\ge L-4+D$.
Přísná úspora proti $L+H(n)-4$ proto vyžaduje

$$
 D<H(n). \tag{1}
$$

Při $H(n)=1$ by muselo být $D=0$, a tedy $b=0$ a $s$ mocnina
dvou. Pak však cena souhlasí s binární. Koncové dvojkové kroky
zachovávají rozdíl vůči binární ceně přesně. U cest s trojkami proto
stačí sledovat předpony $n$ končící trojkovým krokem.

### 2. Dlouhý začátek s nulami vyloučí každý pevný počáteční úsek

Zafixujme vedoucí bit 1 a za ním $h\ge6$ nul. Připojme $m$ bitů
tvořících $W$ včetně případných počátečních nul. Pak
$n=2^{h+m}+W$, $0\le W<2^m$. Samotný binární postup ze začátku
$s$ nemůže ušetřit, neboť každá z prvních nejvýše sedmi bitových
předpon je mocnina dvou.

Uvažujme nyní $b\ge1$ a poslední krok trojkový. Očíslujme dvojkové
kroky zprava od 0, označme jejich cifry $z_i$ a počty trojkových
kroků vpravo $j_i$. Je $1\le j_0\le\cdots\le j_{a-1}\le b$.
Po odstranění příslušného konce cesty celočíselným dělením dostáváme

$$
 z_i=\left\lfloor\frac{n}{2^i3^{j_i}}\right\rfloor\bmod 2.
$$

Pro $i\ge m$ se v čitateli po dělení $2^i$ objeví přesně
$2^{h+m-i}$. Při pevném $j_i=j$ jsou zde při čtení od vyššího $i$
k nižšímu po sobě jdoucí parity $\lfloor 2^v/3^j\rfloor$.
V takové řadě je nejvýše $2j$ nul za sebou. Zbytek je vždy aspoň
1 a při každém dalším nulovém bitu se zdvojnásobí bez přechodu přes
$3^j$. Po $2j$ takových zdvojeních by dosáhl aspoň $4^j>3^j$.

Pro pevné $M$ a všechna $m\le M$ máme $b\le B_*=K+M+1$.
Podle (1) je nejvýše $M$ jedniček mezi $z_i$. Nejvýše $B_*$
úseků s konstantním $j_i$ tak obsahuje pro $i\ge m$ nejvýše
$M+2B_*(M+B_*)$ bitů. Přitom $a-m\ge h-6-2B_*$. Volbou dost
velkého pevného $h$ vyloučíme úsporu pro všechna $m\le M$
současně a pro každé $W$.

### 3. Exponenciální odhad nezávislý na počtu počátečních nul

Nyní nechť bity $W$ jsou nezávislé s pravděpodobností jedničky $1/3$.
Pro $m\ge\max(5000,10000K)$ stačí uvažovat
$b\le\beta=\lfloor m/5000\rfloor$. Položme $\ell=\min(a,m)$.
Platí $m-7-2\beta\le\ell\le m$. Pišme $x_i$ pro bity $W$ zprava
až do pozice $\ell-1$. Z (1) je nutné

$$
 Y=\sum_{i<\ell}(z_i-x_i)\le m-\ell\le 7+2\beta. \tag{2}
$$

**Kolik možností musíme zkusit.** Pevně zvolme délku $\ell$,
neklesající $j_i\in[1,\beta]$ pro $i<\ell$ a trojkové cifry
$y_\nu\in\{0,1,2\}$ číslované zprava. Seznam cifer doplníme
nulami na $\beta$. Rozvinutím smíšeného zápisu modulo $2^\ell$
dostaneme

$$
 W\equiv P+\sum_{i<\ell} 2^i 3^{j_i} z_i\pmod{2^\ell},
 \qquad
 P=\sum_{\nu=0}^{\beta-1}2^{u_\nu}3^\nu y_\nu,\qquad
 u_\nu=\#\{i<\ell:j_i\le\nu\}.
 \tag{3}
$$

Zde $u_\nu$ je počet dvojkových kroků napravo od příslušné trojky,
omezený shora číslem $\ell$. Všechny vyšší příspěvky včetně začátku
jsou násobky $2^\ell$. Sjednocení může obsahovat i nerealizovatelné
volby, což hornímu odhadu nevadí. Celkový počet voleb je nejvýše

$$
 3^\beta\sum_{\ell=0}^m\binom{\ell+\beta-1}{\beta-1}
 =3^\beta\binom{m+\beta}{\beta}
 \le [15000(1+1/5000)^{5001}]^{m/5000}
 < 2^{16m/5000}.
$$

Stačí v binomickém rozvoji vzít člen řádu $\beta$ s proměnnou
$1/5000$ a použít $(1+1/5000)^{5001}<4$.

**Mnoho změněných bitů.** Pro každou pevnou volbu v (3) se $z_i$
určí zdola jednoznačně, neboť $3^{j_i}$ je liché. V pozici $i$
je $z_i=x_i$ nebo $z_i=1-x_i$. Zda nastává změna, je rozhodnuto
už z nižších bitů a pevné volby. Označme $F$ počet změn.
Při změně je podmíněná střední hodnota $(3/4)^{z_i-x_i}$ rovna
$(2/3)(3/4)+(1/3)(4/3)=17/18$. Jinak je rovna 1.
Postupným podmiňováním proto

$$
 \mathbb E[(3/4)^Y (18/17)^F]=1.
$$

Pravděpodobnost průniku (2) s $F\ge\ell/16$ je tedy nejvýše $(4/3)^{7+2\beta}(17/18)^{\ell/16}$.
Tento krok nepředpokládá nezávislost pozic změn.

**Málo změněných bitů.** Fixujme množinu $f$ změn a jejich znaménka,
čímž je známé $W-\sum_{i<\ell}2^iz_i$ modulo $2^\ell$.
Odečtením v (3) známe tedy i

$$
 \sum_{i<\ell}2^i(3^{j_i}-1)z_i\pmod{2^\ell}.
$$

Zpracujme postupně zdola úseky s konstantním $j_i=j$. Je-li úsek
dlouhý $d$, odečteme již určené nižší příspěvky a zkrátíme o příslušnou
mocninu dvou. Dostaneme jednu kongruenci $(3^j-1)Z\equiv R\pmod{2^d}$
pro číslo $Z$ z těchto $d$ bitů. Má nejvýše $2^{v_2(3^j-1)}$ možností.
Každé $j$ se objeví nejvýše v jednom úseku a

$$
 \sum_{j=1}^\beta v_2(3^j-1)\le3\beta.
$$

Pro liché $j$ je valuace 1, pro sudé $2+v_2(j)$. To plyne z rozkladu
rozdílu čtverců, neboť $3^u+1$ má pro liché $u$ valuaci 2 a pro sudé
$u$ valuaci 1. Dále $\sum_{j\le\beta}v_2(j)=
\sum_{d\ge1}\lfloor\beta/2^d\rfloor\le\beta$.

Každé řešení pro $z$ určuje podle (3) dolních $\ell$ bitů $W$,
s pravděpodobností nejvýše $(2/3)^\ell$. Pravděpodobnost malého
počtu změn je tedy nejvýše

$$
 2^{3\beta}(2/3)^\ell\sum_{f\le\ell/16}\binom\ell f 2^f
 \le 2^{3\beta}[(3/4)2^{1/4}]^\ell.
$$

Poslední krok používá $(1+2/16)^\ell$ a násobek $16^{\ell/16}$.

**Sečtení.** Oba odhady násobíme počtem voleb. Pro $u=m/5000$
je $\ell\ge4998u-7$. Protože $(17/18)^{13}<1/2$ a
$[(3/4)2^{1/4}]^8<1/2$, dostáváme celkem $O(2^{-7u})$.
Například u mnoha změn činí exponent v základu 2 nejvýše
$(16+1-4998/(16\cdot13))u+O(1)\le-7u+O(1)$.
Konstanty jsou nezávislé na $h$. Bylo důležité nejdřív fixovat
trojkové cifry. Pouhá parita podílu po dělení třemi při čtení
shora nemá tuto vlastnost předvídatelné změny.

### 4. Přenos na přesnou váhu

Zvolme $M$ tak velké, že součet exponenciálních odhadů pro $m>M$
je menší než $1/2$, a teprve poté $h$ z kroku 2. Pro nezávislé
bity za vedoucí jedničkou má množina nekonečných slov bez přísné
povolené předpony pravděpodobnost aspoň $(2/3)^h/2>0$.

Pro úplnost přeneseme i dolní odhad. Bez vynucených nul ($h=0$)
dává krok 3 pro libovolnou dost dlouhou předponu délky $L$ horní mez
$O(2^{-7(L-1)/5000})$ na existenci povolené přísné cesty končící
trojkou. Přísné čistě binární cesty stačí kontrolovat do délky 7.

Při podmínění na $S_r$ se pravděpodobnost události v prvních
$L\le 3r/2$ bitech zvýší nejvýše o konstantní faktor. Doplňme
předponu na $3a$ bitů, $a=\lceil L/3\rceil$, a použijme součin
z [lemmatu 1](TRANSFER.md). Každý činitel pro $x\ge2$ je nejvýše
$1+2/x$ a $x\ge r-a+1$, takže součin je omezen rovnoměrně pro
$r\ge4$. Pro delší předpony stačí faktor $3r+1$. Událost $S_r$
má při vynuceném prvním bitu stejnou pravděpodobnost jako přesně
$r$ úspěchů v $3r$ nezávislých pokusech s pravděpodobností $1/3$.
Je to modus binomického rozdělení, tedy má pravděpodobnost aspoň
$1/(3r+1)$.

Součet přes $L>3r/2$ i s tímto faktorem jde k nule. Součet přes
$L_0<L\le3r/2$ jde stejnoměrně k nule pro $L_0\to\infty$.
Pro každé pevné $L_0$ podmíněné pravděpodobnosti předpon konvergují
k součinovým. Podíl $F_r(K)/|S_r|$ tedy dokonce konverguje
k výše uvedené kladné pravděpodobnosti. $\square$

**Rozsah překážky.** Neomezená rekurence může využít libovolně
mnoho trojek i na velmi řídké předponě. Ani toto lemma, ani selhání konstrukce
na některé konečné vrstvě nedokazují, že $E_r$ je někdy kladné.
