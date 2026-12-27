# Atlas III · Ostrá mez trojkového ciferného součtu

[H-0010](../../hypotheses/H-0010-weight-exponent-one.md) · [PR #37](https://github.com/Polik9000/integer-complexity-lab/pull/37) · 27. prosince 2026

**Výsledek.** Pro každé kladné celé $n$ platí přísná nerovnost
$$
s_3(n)<2^{\delta(n)+c_\infty},\qquad
\boxed{c_\infty=45\log_3 2-26-3\log_3(1-3^{-10})}
=2{,}391885156050858991\ldots
$$
Zde $C(n)$ je nejmenší počet jedniček ve výrazu pro $n$ se sčítáním a násobením a $\delta(n)=C(n)-3\log_3 n$. Konstanta $c_\infty$ je nejmenší možná. Žádné konečné $n$ rovnost nedává. V násobném tvaru $s_3(n)\le T2^{\delta(n)}$ je optimální $T=2^{c_\infty}=5{,}2484272072\ldots$.

**Stav** · `PROVEN` podle definice projektu, ruční důkaz po vlastní kontrole. Důkaz zatím nemá nezávislou odbornou oponenturu ani formalizaci v Leanu. Konečné experimenty mají vlastní status `COMPUTATIONALLY VERIFIED`. Prioritu vůči celé literatuře neposuzuji.

## Proč se objevuje deset číslic

Číslo $2^{15}$ má trojkový zápis $(1122221122)_3$ a ciferný součet 16. Násobení $1+3^t$ přičte posunutou kopii čísla. Pokud se dvě kopie tohoto slova překryjí, musí nastat přenos. Všechny jeho cifry jsou totiž nenulové a na místě jednotek stojí dvojka. Nejhustší rozmístění bez přenosů tedy začíná na pozicích $0,10,20,30,\ldots$.

[Úplný důkaz](PROOF.md) řeší dvě další otázky.

1. **Proč se můžeme soustředit právě na toto slovo?** Když se uvnitř optimálního součinu objeví sčítání, porovnáváme váhu $s_3(n)2^{-\delta(n)}$ celého součinu se dvěma menšími čísly. U velkých součtů kromě $3^t+1$ je součet koeficientů této nerovnosti menší než jedna. Malé činitele lze ocenit společně přes jejich součin. Na úrovni prvního rekordu a nad ní zůstává jediný výchozí koeficient.
2. **Proč přenos nemůže dát lepší výsledek?** První přenos sníží ciferný součet alespoň o dvě jednotky. Předchozí posuny již musely být dost daleko od sebe. Díky tomu je součet možných zisků v logaritmu váhy od tohoto kroku až do konce menší než ztráta při prvním přenosu. Porovnáváme s posledním úsekem bez přenosů.

## Přesná maxima

Položme $e=2-3\log_3 2$ a pro $r\ge0$
$$
X_r=2^{15}\prod_{i=0}^{r-1}(3^{10\cdot2^i}+1),\qquad
L_r=30\cdot2^r+r,\qquad d_r=L_r-3\log_3 X_r.
$$
Potom $C(3^jX_r)=L_r+3j$ pro každé $j\ge0$. Pro $d_r\le D<d_{r+1}$ mají právě čísla $3^jX_r$ nejvyšší hodnotu $\log_2 s_3(n)-\delta(n)$ mezi všemi $\delta(n)\le D$. Maximum je $4+r-d_r$. Přesný rozdíl od suprema je $-3\log_3(1-3^{-10\cdot2^r})$.

| Označení Atlasu II | První člen | Cena | Ciferný součet |
|---|---:|---:|---:|
| $N_2=X_0$ | 32 768 | 30 | 16 |
| $N_3=X_1$ | 1 934 950 400 | 61 | 32 |
| $N_4=X_2$ | 6 746 754 873 363 660 800 | 122 | 64 |
| $N_5=X_3$ | 82 024 788 684 617 382 726 280 562 119 678 361 600 | 243 | 128 |

Pro $0\le D<15e$ dává [samostatný doplněk](SMALL.md) maximum v $2^k$ a jeho trojkových posunech, kde $k$ je největší prvek $\{0,1,3,7,9,11\}$ s $ke\le D$. Pro $k=0$ jsou přípustné jen kladné posuny. Tato část používá konečnou kontrolu 206 případů. Obecná konstanta a důkaz všech rekordů od $N_2$ jsou na ní nezávislé.

## Důsledky

- [Délka stabilizace](CONSEQUENCES.md) splňuje $K_{\max}(D)<(T/4)2^D<1{,}313\cdot 2^D$ pro všechna reálná $D\ge0$. Zde je rozpočet dán **stabilním** defektem. Přesná exponenciální báze pro $K_{\max}$ je nadále otevřená.
- Pro $a\ge1,\ b\ge0$ platí $\delta(2^a3^b)\ge\log_2s_3(2^a)-(4-15e)$. Rovnost nastává právě pro $a=15$. S využitím věty Bugeauda a Kaneka dostáváme pro $a\to\infty$ silnější odhad $\delta(2^a3^b)\ge\log_2s_3(2^a)+1-c_\infty-o(1)$ rovnoměrně v $b$. Obecná rovnost $C(2^a)=2a$ zůstává otevřená.
- [Přesné ceny dalších rodin](FAMILIES.md) zahrnují $C(3^{2^r}-1)=3\cdot2^r+r-1$ a $C((3^{2^r}-1)/2)=3\cdot2^r+r-3$ pro $r\ge1$ i stabilitu všech těchto čísel.
- Pro [nízkodefektní polynomy](CONSEQUENCES.md) platí ostrá mez se stejnou konstantou pro součet ciferných součtů koeficientů. Platí také samostatná asymptotická mez pro libovolnou pevnou konečnou množinu prvočísel mimo trojku.

## Kde začít s oponenturou

[Úplný důkaz](PROOF.md) obsahuje všechny potřebné tabulky. [Kontrolní poznámky](CHECKS.md) porovnávají Větu W, R-0404 až R-0406, zesílení v PR #33 a odhad v PR #34. [Výpočetní protokol](../../experiments/EXP-0023-atlas3-digit-bound/README.md) uvádí příkazy, časy, kontrolní součty a rozsah druhé implementace. [První zápis](START.md) zachycuje postup před dokončením důkazu.

Jde o pracovní výsledek výzkumu vedeného pomocí AI. Před převzetím do článku doporučuji nezávisle zkontrolovat především nerovnosti (2), (3), (5) a (7), meze na násobnosti posunů a zachování směru nerovností při optimalizaci dílčích výrazů.
