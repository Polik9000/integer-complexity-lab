# Východisko a kontrola návrhu z PR #33

Kontrola k 27. prosinci 2026. [PR #32](https://github.com/Polik9000/integer-complexity-lab/pull/32)
má revizi `55a658676d225ed96fc865cfdc28e9222249f496`.
[PR #33](https://github.com/Polik9000/integer-complexity-lab/pull/33) na
`63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35` oponoval starší
`ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Opravená verze
[odděluje dodatky oponenta](../atlas2/REVIEW-EXTENSIONS.md) od dříve přijatých vět.
Zde kontroluji konkrétně [důkaz o počtu](https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L104-L113).
Ostatní dodatky a historické štítky ponechávám beze změny.

## 1. Koeficient $1/\ln 2$

**PROVEN vzhledem k R-0358 a kalkulu cest R-0394.** Ruční kontrola obou
variant. [T0028](../atlas2/T0028-double-constant/) získal $e/\ln 2$ s
$e=2-3\log_3 2$ jednostranným použitím afinní věty. Vstupy pro zesílení jsou
[T0031, důsledky 2 a 3](../atlas2/T0031-effective-defect/),
[T0056, lemma P](../atlas2/T0056-H0013-r2/) a dichotomie
[T0053](../atlas2/T0053-dichotomy/). Závislost na pokrytí v R-0356 zůstává.
Nepoužívám výpočet pro dvě pozice, hypotézu H-0010 ani nové odhady délky
stabilizace z oponentury.

Položme $L=\lfloor\log_3 X\rfloor$, $\ell=\lfloor L/8\rfloor$, $k=6\ell$,
$r=\lfloor\theta\log_2 L\rfloor$ pro pevné $0<\theta<1$. Zvolme $r$ míst
z $[3,\ell]$ včetně $\ell$. Pišme
$a=11+\sum_p3^p$, $b=(a+1)/3$, $N=a3^k+b$. Máme $3\nmid a b$,
$b\equiv1\bmod3$, $\gcd(a,b)=1$ a $C(a)\le3\ell+r+2$ Hornerovým postupem.
Pro velká $L$ platí $N<3^{7\ell+1}\le X$.

Pokud by $F(a,b)\le C_*(a)+2$, zbývají podle lemmatu P na přičtení
nejvýše dvě jedničky. Jediné přičtení dává $b=x3^v u$, $u\mid a$,
$x=1$ nebo 2. Nesoudělnost a $3\nmid b$ dávají $b\le2$. Dvě přičtení
dávají $b=(3^v u+1)3^w z$, $uz\mid a$. Obdobně $w=0,z=1$. Potom
$u\mid a$ a $u\mid 3(b-1)=a-2$, takže $u\mid2$. Číslo
$b-1=3+\sum_p3^{p-1}$ má ale alespoň dvě nenulové cifry. Tedy
$F(a,b)\ge C_*(a)+3$ pro libovolnou volbu míst.

Jestliže je $a$ nestabilní, započteme $a$. Jinak by
$C(N)\le3k+C(a)+2$ znamenalo $\delta(N)<r+4$. V prahu $\kappa_W$ činí
člen $3\log_3(b+1)+\log_3(a+b)+3$ nejvýše $4\ell+O(1)$.
Zbytek je $O(2^r(r+6)^6)=o(\ell)$, protože $2^r\le L^\theta$.
Tedy $k$ stačí uniformně a afinní věta dává spor s mezí pro $F$.
Zápis $3N=a(3^{k+1}+1)+1$ stojí nejvýše $3k+C(a)+5$.
Započteme proto $N$ s prvním poklesem. Oba rozsahy výstupů jsou disjunktní,
z $N$ dostaneme $a=\lfloor N/3^k\rfloor$, jelikož $b<3^k$.
Odečtení 11 určuje místa. Tím je doložena injektivita i při změně větve
dichotomie.

**Varianta s prvním poklesem pro všechny výstupy.** Zvolme zbývajících
$r-1$ míst jen z $[3,\lfloor\ell/10\rfloor]$, položme $c=a-3^\ell$.
Pak $s_3(c)=r+2$, $\delta(3^j a)<r+2$ a $K(a)=o(\ell)$ uniformně,
protože $\delta_{st}(a)\le\delta(a)$ a pro $a>1$ platí R-0358.
Pro každé $0\le j\le K(a)$ aplikujeme tutéž větu s hlavou 1, offsetem
$3^jc$ a exponentem $\ell+j$. Logaritmický člen je nejvýše
$4\ell/10+4j+O(1)$, zbytek opět $o(\ell)$. Cena cesty
$F(1,3^jc)=s_3(c)$ plyne z $C_*(1)=0$, Hornerova postupu a
$s_3(x)\le C(x)$, neboť násobitele mohou být jen mocniny 3.
Všechny ceny po normalizaci jsou $3\ell+r+2$. Tím je $a$ stabilní,
takže vždy dostaneme první pokles u $N$.

V obou verzích volíme $r-1$ prvků z množiny mohutnosti $\asymp L$.
Logaritmus příslušného binomického koeficientu je
$(\theta/\ln2+o(1))(\ln\ln X)^2$. Volba pevného $\theta$ dostatečně
blízko 1 dává tvrzení s libovolnou ztrátou $\varepsilon>0$.
Nový [důkaz (16)](ENDPOINT.md) poskytuje tento řád i bez vstupů
z Atlasu II a asymptoticky jej překračuje.

## 2. Co omezovalo dosavadní metody

| Místo v Atlasu II | Omezení | Postup III B |
|---|---|---|
| [T0002](../atlas2/T0002-lower-density/), [T0008](../atlas2/T0008-count-barrier/) | Pevný defekt rozhoduje množinu hustoty nula. I defekt $O(\ln\ln X)$ dovoluje jen $\exp(O((\ln\ln X)^2))$ čísel. | V (16) roste defekt těsných součinů řádově jako $\sqrt{\ln X}$. |
| [T0014](../atlas2/T0014-linear-separation/), [T0016](../atlas2/T0016-own-linear-thresholds/), [T0021](../atlas2/T0021-family-L1/) | Nástup afinní rovnosti může být exponenciální i při pevné hlavě. Selhaly i některé speciální lineární prahy. | Počítáme hodnoty s levnějším výrazem bez požadavku rovnosti pro každý člen. |
| [T0036](../atlas2/T0036-shift-transfer/), [T0041](../atlas2/T0041-bridges/), [T0047](../atlas2/T0047-sparse-RA/) | Přenosy v součinech přes dlouhý blok a sdílení nákladů brání jednoduchému sčítání defektů. | Rozvoj přes antiřetězce je přesná identita. Zásah přenosů je dovolen, dekódování používá celé částečné součty. |
| [T0053](../atlas2/T0053-dichotomy/), [T0054](../atlas2/T0054-Qlin/), [T0056](../atlas2/T0056-H0013-r2/) | Dichotomie obejde problém nestabilní hlavy. Podmínka na dlouhé bloky a obecný lineární práh zůstávají. Výsledek pro dvě pozice nemá potřebnou uniformitu v $r$. | Pevná hlava 107 s poklesem se násobí proměnnou řídkou rodinou, počet parametrů roste. |
| [T0030](../atlas2/T0030-runs/), [T0058](../atlas2/T0058-U-upper/) | Dlouhé intervaly nerozhodují přirozenou hustotu. Horní odhad přes konečný počet kroků vynechá pozdní poklesy. | Pro řidší rodinu kontrolujeme všechny posuny najednou. Pro obecné populace v (15) zůstává supremum přes horizonty. |
| [T0058](../atlas2/T0058-U-upper/), [H-0016](../../hypotheses/H-0016-U-positive-density.md) | Dostatečný test s $v+2$ může vynechat celou hladinu, empirický průběh relativního defektu nedává limitu. | (13) používá $v+3$ a všechny hladiny, (19) i mezilehlá rozdělení. |

Pro srovnání, věta 2 Konyagina a Oganesyana dává pro skoro všechna $n$
dolní mez $C(n)>3.06\log_3 n$ (LITERATURE). Při každém pevném posunu
lze výjimečnou množinu stáhnout násobením $3^j$ a zůstává hustoty nula.
Neexistuje zde uniformní odhad pro neomezené sjednocení. Věta samotná
neurčuje rozdíl cen o jednu jednotku. Zdroje viz [BIBLIOGRAPHY](../../BIBLIOGRAPHY.md).
Ani tato věta nevstupuje do důkazů III B.
