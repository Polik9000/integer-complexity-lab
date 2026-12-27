# Atlas III B · Kolik čísel je nestabilních?

**27. prosince 2026 · [RQ-10](../../RESEARCH_QUESTIONS.md) zůstává otevřena.**
Altman se v [otázce 2.5, s. 8](https://arxiv.org/pdf/1606.03635#page=8)
ptá na přirozenou hustotu nestabilních čísel. Nejsilnější výsledek této větve
je nový dolní odhad počtu prvních poklesů. Pro řidší rodinu umíme určit
celou nekonečnou posloupnost cen. Samostatná část vysvětluje, co lze
o pravděpodobnosti poklesu vyčíst z rozdělení cen bez párování jednotlivých čísel.

Písmenné označení III B v [registru](../../RESULTS.md) odlišuje tuto větev
od souběžných prací. PROVEN zde označuje zapsaný a autorsky zkontrolovaný
ruční důkaz. Nové důkazy čekají na nezávislou oponenturu, nejsou formalizovány
v Leanu a nepředkládáme tvrzení o světovém prvenství.

## Značení a hlavní výsledek

$C(n)$ je nejmenší počet jedniček ve výrazu pro $n$ ze sčítání a násobení.
Posloupnost $C(3^jn)-3j$ neroste a je zdola omezená $3\log_3 n$. Její
konečnou hodnotu označujeme $C_*(n)$ a první index, od něhož je konstantní,
$K(n)$. Dále $\Delta(n)=C(n)-C_*(n)$, $\delta(n)=C(n)-3\log_3 n$.
$U(X)$ počítá všechna $1\le n\le X$ s $\Delta(n)>0$.

Pro jistá absolutní $\kappa,\lambda>0$ a **všechna dost velká reálná $X$**
dostáváme následující meze.

$$ \exp(\kappa\sqrt{\ln X}\,\ln\ln X)
 \le \#\{n\le X:3\nmid n,\ C(3n)<C(n)+3\}
 \le U(X)
 \le \lfloor X\rfloor-\exp(\lambda(\ln X)^{1/3}\ln\ln X). $$

Poslední odečtený člen je současně dolní mezí počtu $3\nmid n$ s
$K(n)=\Delta(n)=1$. Konstanty jsou existenční. První člen asymptoticky
převyšuje $\exp(A(\ln\ln X)^2)$ pro každé pevné $A$, tedy i zesílení
z PR #33 s koeficientem $1/\ln2$. Je však $X^{o(1)}$.
**Nepodařilo se dokázat** dolní mez $X^c$ s pevným $c>0$, kladnou dolní
hustotu, horní hustotu menší než 1 ani existenci přirozené hustoty.

## Konstrukce a cesta důkazem

Položme $W=\lfloor L/4\rfloor$ a vyberme množinu $P$ o $r$ místech
z $\{0,\ldots,W-1\}$, vždy včetně 0, se sousedními rozdíly alespoň $g$.
Definujme $H_P=3^L+\sum_{p\in P}3^p$. U obou řádků platí závěr pro
podíl $1-o(1)$ **mezi těmito množinami**. Každý řádek má vlastní dostatečně
malou pevnou konstantu $c>0$.

| Parametry | Závěr | Ruční důkaz |
|---|---|---|
| $r=\lfloor c\sqrt L\rfloor$, $g=\lceil\ln L\rceil$ | $C(107H_P)=16+3L+r$, první pokles u $107H_P$ | [ENDPOINT, (16)](ENDPOINT.md) |
| $r=\lfloor cL^{1/3}\rfloor$, $g=\lceil(\ln L)^2\rceil$ | $C(3^jH_P)=3(L+j)+r$ pro všechna $j\ge0$. Pro $107H_P$ přičíst 16 při $j=0$ a 15 při všech dalších $j$. | [GROUPS, (20)–(21)](GROUPS.md) |

Důvod výběru čísla 107 je jednoduchý. Stojí 16 jedniček, ale $321=5\cdot2^6+1$
stačí 18. Pokud se cena součinu $107H_P$ rovná součtu cen, první pokles je
jistý. Těžká část je dolní mez pro cenu součinu. Místo oddělení všech číslic
pro každý výraz shora počítáme množiny $P$, které připouštějí levnější výraz.
V takovém výrazu odstraníme malá přičtení u velkých součtů. Zbývající součin
musí být extrémně blízko hlavnímu členu. Ukáže se, že přesná rovnost je
vyloučena a odchylka stojí nejméně řádově $\ln L$ jednotek defektu.
Tím ubude volných míst. Zbytek důkazu hlídá, kolik dodatečných voleb
vynucuje popis zbývajícího součinu.

Doporučené pořadí při oponentuře je následující.

1. [BASELINE](BASELINE.md) kontroluje obě varianty dodatku PR #33 a mapuje
   bariéry z opraveného PR #32. Jde o nezávislou větev argumentu.
2. [COUNT §§1–3](COUNT.md) definují rozklad, náklady a základní obnovu součinu.
   Stačí konečná rekurence do 107. Další oddíly dávají první slabší mez.
3. [REFINEMENT §§2–4](REFINEMENT.md) zavádějí přesný rozvoj přes antiřetězce,
   pořadí násobitelů a kódování číslic při přenosech.
4. [ALL-SHIFTS §§1–4](ALL-SHIFTS.md) dokazují cenu posunů čísla 107,
   zaokrouhlení po dělení a nutnou ztrátu defektu. Pátý oddíl dává první,
   slabší výsledek pro všechny posuny.
5. [ENDPOINT](ENDPOINT.md) používá jen místní lemmata předchozího bodu.
   Klíčové jsou odhady (17) a (18), kde se vyruší faktoriály. Pro
   $g=\lceil\ln L\rceil$ je nutné použít nový argument o ciferném součtu
   v §1, nikoli odhad oken z COUNT §4.
6. [GROUPS](GROUPS.md) přebírá jen obnovu zbývajícího součinu z (17).
   Pro neomezené posuny může být velkých větví mnoho. Členy srovnatelné
   velikosti seskupíme podle (23). I po téměř úplném vyrušení zbývají
   nejvýše tři volby relativního exponentu na spojení. V (26) se počítá
   sjednocení přes všechny posuny bez faktoru závislého na $j$.

První mez má v odhadu podílu výjimek faktor $(O(r^2/W))^d$, druhá
$(O(r^3/W))^s$. Při lineárním $r$ oba odhady ztrácejí účinnost. Navíc i
při změně počítání by pro mocninný výsledek touto cestou bylo nutné uvolnit
rostoucí mezery. Tyto ztráty omezují postup, nikoli skutečný počet výjimek.

## Přenos libovolného předepsaného vzoru

[PATTERNS, (27)–(29)](PATTERNS.md) zobecňuje obě meze. Pro každou pevnou
konečnou posloupnost nezáporných celočíselných poklesů platí následující
dva závěry s konstantami závisejícími na posloupnosti.

* Pro přesně tento začátek bez omezení dalších kroků je pod mezí $X$
  alespoň $\exp(c_1\sqrt{\ln X}\,\ln\ln X)$ realizací nedělitelných třemi.
* Požadujeme-li navíc **nulové poklesy ve všech dalších krocích**, zůstane
  alespoň $\exp(c_2(\ln X)^{1/3}\ln\ln X)$ realizací nedělitelných třemi.

Samotný přenos z pevného čísla splňujícího (27) má samostatný důkaz.
Pro získání takového čísla pro každý vzor využíváme konstrukci z důkazu
věty E v [PR #30](https://github.com/Polik9000/integer-complexity-lab/pull/30)
s vyšší rezervou pro rozklady. Obecný důsledek je relativní k tomuto rukopisu.
Hlavní meze pro 107 ani důkaz pro stabilní čísla na něm nezávisejí.

## Horní mez pro první krok

[LOG-BOUND, (30)–(33)](LOG-BOUND.md) kombinuje dva zápisy čísla $6n+2$
a sčítá úspory s vahami $1/n$. Pro množinu prvních poklesů $F_1$ mezi
všemi přirozenými čísly dostáváme elementárně
$\overline d_{\log}(F_1)<0{,}944$ a s větou 2 Konyagina a Oganesyana
$\overline d_{\log}(F_1)<0{,}888$. Pokud by $U$ měla hustotu 1, čísla
s prvním poklesem až po prvním kroku by tak musela mít dolní logaritmickou
hustotu přes 0,112. Odhad 0,888 nelze použít na celé $U$ ani na horní
přirozenou hustotu.

## Rozdělení cen a relativní defekt

[DISTRIBUTIONS](DISTRIBUTIONS.md) dává ostré meze při známých histogramech
na stejné populaci. Pro $f_{i,k}$ rovné počtu hodnot $C(3^i n)-3i=k$ je
nejmenší možný počet poklesů do kroku $h$ z výchozí hladiny $k$ roven
$f_{0,k}-\min_{0\le i\le h}f_{i,k}$. Maximum určuje úbytek horního chvostu
omezený počtem zdrojů. Obě meze jsou dosažitelné v modelu všech nerostoucích
párování. Vzorec (15) uvádí i podmínky pro závěry o hustotě. Potřebná
koncentrace a uniformní řízení pozdních poklesů nejsou dokázány.

[EXP-0022](../../experiments/EXP-0022-atlas3-density/) · COMPUTATIONALLY VERIFIED.
Obě regenerace tabulky do čtyř miliard souhlasí s kontrolním součtem R-0303.
V úplném bloku $[2^{29},2^{30})$ pro $3\nmid n$ je 357 913 941 čísel.
Samotné ceny vynucují alespoň 10 328 143 prvních poklesů. Jemné rozdělení
defektu vynucuje 13 580 389 až 23 765 881. Přímým porovnáním dostáváme
22 198 864, tedy přibližně 6,20 %.

Ve vysokých pásmech relativního defektu může po posunu zůstat tak málo
hodnot, že velká část původní hladiny **musí** klesnout. Pro šest vybraných
pásem mezi 0,75 a 2,25 je v každém z deseti úplných bloků $b=20,\ldots,29$
dolní mez následujícího pásma vyšší než horní mez předchozího.
Rozsah byl zvolen dodatečně. Trvalost trendu je otevřená.
Žádný údaj o absenci poklesu do konečného horizontu tu neslouží jako
certifikát stability.
