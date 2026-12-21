# Od výrazů k pevné rodině

Číslování vychází z [PROOF.md na zadaném SHA](https://github.com/Polik9000/integer-complexity-lab/blob/6dfb0af8a752e8113a3c94cca9c653ac443e9076/research/structure-atlas/E-synthesis/PROOF.md). Veškerá nová matematika je v prostoru `IntegerComplexity.Atlas`. Šipka v grafu vede od předpokladu k výsledku. Graf ukazuje matematickou závislost. Přesné importy lze vypsat podle [REPRODUCE.md](REPRODUCE.md).

```mermaid
flowchart TD
    E["Expr a Selfridge"] --> C["C a stabilizace"]
    C --> D["Váha a defekt"]
    D --> U["Jednotná mez pro K"]
    D --> S["Oddělení kořenů"]
    S --> A["Cesty a cena F"]
    A --> R["Všechny optimální kořeny"]
    U --> T["Jeden práh pro všechna j"]
    A --> T
    T --> G["Stabilní semena"]
    A --> P["První násobitel mimo mocniny 3"]
    P --> O["Jeden pokles"]
    G --> O
    O --> K["Dvojice a neomezenost"]
    T --> I["Vložení poklesu"]
    P --> I
    I --> L["Rekordy a zpětný plán"]
    D --> B["Trojkové bloky"]
    B --> V["Indukce s volným exponentem"]
    L --> V
    T --> H["Přenos přirážky"]
    H --> V
    G --> V
    V --> F["Věta E"]
    F --> X["Minimální výrazy"]
    F --> M["Mnoho prvočíselných dělitelů"]
```

## Mapa důkazů

| Oddíl | Soubor a hlavní deklarace | Co se kontroluje |
|---|---|---|
| §1 | [Spec](../../../lean/IntegerComplexity/Atlas/Spec.lean) · `expression_min`, `complexity_iff`, `specification` | Minimum existuje, dosahuje se, souhlasí s původním predikátem a posun indexu zachovává výrok. |
| §1 | [Stable](../../../lean/IntegerComplexity/Atlas/Stable.lean) · `cube`, `price`, `anti`, `first`, `tail`, `star_scale`, `star_mul`, `actual`, `necessary`, `last_iff`, `saving` | Normalizace beze ztráty, první minimum, konec i součet poklesů. |
| §2 | [Digits](../../../lean/IntegerComplexity/Atlas/Digits.lean) · `blocks`, `sa`, `sm`, `borrow`, `sC` | Váha v bázi 3, oddělené bloky, součet, součin a cena výpůjčky. |
| §2 | [Defect](../../../lean/IntegerComplexity/Atlas/Defect.lean) · `root`, `sum_budget`, `defect`, `weight_star`, `uniform` | Indukce přes optimální operace a jednotná mez na první minimum. Výjimka při hodnotě 3 je explicitní. |
| §3 | [Separation](../../../lean/IntegerComplexity/Atlas/Separation.lean) · `sep_add`, `sep_weight`, `sep_mul` | Oddělení součtů i všech rozkladů s omezeným součtem stabilních cen. |
| §§3–4 | [Affine](../../../lean/IntegerComplexity/Atlas/Affine.lean) · `Path.upper`, `capture`, `Path.lower`, `pure`, `best`, `affine`, `trajectory`, `stable_bound` | Oba směry převodu na cesty, minimum, (1) a společný práh. |
| §3 | [Roots](../../../lean/IntegerComplexity/Atlas/Roots.lean) · `roots` | Obě ekvivalence pro všechny kořenové operace včetně remíz, pro kladný posun. |
| §4 | [Factors](../../../lean/IntegerComplexity/Atlas/Factors.lean) · `transfer`, `seed`, `Path.unit`, `paths` | Přenos (2), semena (3) a rozlišení čistých cest, drahých vlastních faktorů a celého koeficientu. |
| §5 | [Single](../../../lean/IntegerComplexity/Atlas/Single.lean) · `single_seed`, `single_prices`, `single`, `witnesses`, `pairs`, `unbounded` | Nezávislý důkaz jediného poklesu a neomezenosti. Soubor neimportuje vkládání. |
| §6 | [Insert](../../../lean/IntegerComplexity/Atlas/Insert.lean) · `force`, `full_charge`, `offer`, `insertion` | Obě meze (4), přesný podíl a započtení všech předchozích posunů. |
| §7 | [Plan](../../../lean/IntegerComplexity/Atlas/Plan.lean) · `inflate`, `endpoint`, `records`, `prepend`, `encode` | Zpětné plánování (5)–(6), rekonstrukce každé posloupnosti včetně všech nul. |
| §8 | [Blocks](../../../lean/IntegerComplexity/Atlas/Blocks.lean) · `correction`, `carry`, `digits` | Bloky jedniček, opravy 0, 2, 8 a mezera pro další cifru. |
| §8 | [Construction](../../../lean/IntegerComplexity/Atlas/Construction.lean) · `targets`, `rich_nil`, `rich_step`, `construction`, `theoremE`, `fixed_family`, `characterization` | Volba parametrů (7)–(8), indukce a závěrečné kvantifikátory. |
| §9 | [Primes](../../../lean/IntegerComplexity/Atlas/Primes.lean) · `many_primes` | Pro každou mez a počet dělitelů větší svědek s alespoň tolika různými prvočíselnými děliteli. |
| Důsledky | [Results](../../../lean/IntegerComplexity/Atlas/Results.lean) · `tree_family`, `pair_iff`, `power_cost`, `one_case` | Výrok přímo nad syntaxí, přesná klasifikace dvojic, mocniny tří a okrajový případ 1. |

## Jak číst rozdíly oproti písemnému důkazu

### §2 a §3

`Budget n c z` je nerovnost $z(n^3)^{13}\le(3^c)^{13}$. Pro optimální součet $x+y\ge4$ s $x\le y$ stačí rozpočet na $x+s(y)$. Dvojnásobek příspěvku každé části se do něj vejde díky $2\cdot8^6\le9^6$. Při násobení se rozpočty násobí. `Reduced` znamená, že odebrání faktoru 3 nemůže ušetřit tři jedničky. Tuto vlastnost dědí faktory těsného součinu. Mimo výjimku 3 dostáváme také rozpočet na $i+1$ pro $3^i\mid n$. Při prvním minimu proto stačí $K(n)\le(3^D)^{13}$ za podmínek $3^k\le n$ a $C(n)\le3k+D$.

Pro $df=3^k a+b$, $d\le f$, $s(d)s(f)\le M$ použije `sep_weight` rozklad $f=(f\bmod 3^b)+3^b\lfloor f/3^b\rfloor$. Nízká část součinu $\ell=d(f\bmod 3^b)$ nepřesáhne $3^{k-M}$. Kdyby $\ell>b$, výpůjčka by dala $2k\le M+2(k-M)$, což je pro kladné $M$ spor. Proto $\ell\le b$ a kongruence modulo $3^b>b$ vynutí rovnost. Platí také $d\mid 3^ka$. Důkaz používá celou stabilní rezervu v `sep_mul`.

`Path a b z` zaznamenává cenu jedné konečné cesty. `pure` garantuje neprázdnou množinu cen. `capture` staví cestu z každého dostatečně pozdního minima a `Path.upper` realizuje každou pevnou cestu jako horní mez. V `trajectory` se zprvu porovnává jeden libovolný sloupec nad mezí s mezním sloupcem. Rovnost jejich hodnot $F$ už nezávisí na $k$. Společný práh proto vzniká jen z konečného počtu prahů.

### §6

V `Full` značí $r$ počet dělení třemi **před** celým násobitelem, $v$ jeho vlastní exponent. Celkový exponent z rukopisu je zde $r+v$. Hodnota $w$ je součet odečtů před vydělením a $q$ jejich cena. `Full.plus` a `Full.times` současně dokazují $C(w)\le3r+q$ a $w=0$ nebo $q>0$. To druhé potřebuje důkaz §5 i při $w=3^r$.

`full_charge` vydělí rovnost faktorem $3^{r+v}$. `force` vyloučí větší podíl digitovým sporem a menší podíl odhadem velikosti. Zůstane $w=3^{r+v+u}t$, proto stabilita $t$ dává $C(t)+3(v+u)\le q$. Odtud plyne běžná cena $C(3^v a)$ ve vzorci (4). `Large` připouští libovolné $B$ s $S\le3B$, využívá skutečnou váhu $s(a)$ a požaduje i $t<a$. Indukce bere $B=S$ a dokáže všechny podmínky. Obor před prvním poklesem a obor $h+i$ jsou v `insertion` oddělené.

### §7 a §8

Seznam obsahuje čekání a velikosti v chronologickém pořadí. Při $m$ budoucích vloženích účtuje `loss` místo $g$ velikost $g+3mh$. Rozdíl mezi dvěma po sobě jdoucími plány je přesně trojnásobek polohy poslední události. `endpoint` dovoluje minimum běžných cen dosáhnout právě tam, včetně času nula.

Indukční tvrzení `Rich` vybírá pro každou rezervu $N$ pevné $W,R$ s $W\ge3R+N$. Potom dovolí libovolnou pozici vysoké části $T\ge R$, požadovanou přirážku a velikost. Nízká část má tvar $3^q v+U_q+1<3^R$. Při dalším kroku se nejprve určí $z>R$ a stabilní $t$. Teprve pak se zvolí starý koeficient s vysokou částí od $h+T$. Tři změny bloku $111_3$ dávají $13,15,21$ v desítkovém zápisu, vždy s váhou 3. Nová nízká část leží pod $3^{z+1}$. Nerovnost $W+S\ge3(z+1)+N$ obnoví indukční předpoklad. Poslední $k$ se nikdy nefixuje na jedinou hodnotu.

### §9

V rodině se pro aktuální člen $n$ zvolí kladná perioda mocnin tří modulo $n^2$. Pozdější člen má tvar $n(1+nm)$ s $m>0$. Uchová staré prvočíselné dělitele a nejmenší netriviální dělitel druhého činitele přidá nový. `Many` používá seznam bez opakování. Tento postup nevyžaduje rozklad na prvočísla ani prvočíselnost členů rodiny.
