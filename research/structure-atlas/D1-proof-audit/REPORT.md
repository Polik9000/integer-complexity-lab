# Atlas D1 · Nezávislá matematická oponentura Atlasu C

**Závěrečný verdikt pro PR #23 je ACCEPT MINOR CORRECTIONS.** Hlavní větu E přijímám v plném znění. Opravit je třeba jednu nepravdivou poznámku o uzavřenosti optimálních dělitelů. Oprava nemění větu E, pomocnou větu A ani důsledky pro Altmanovu otázku.

| Předmět | Identifikace |
|---|---|
| Kontrolovaný text | [PR #23](https://github.com/Polik9000/integer-complexity-lab/pull/23), [C-patterns v revizi 48f5a47259b9461bbab543cc8df6df4474949af7](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns) |
| Základ D1 | `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8` |
| Větev | `research/structure-atlas-d1-proof-audit` |
| Rozsah | Nezávislá rekonstrukce a oponentura ze dne 21. prosince 2026, bez čtení D2 či D3, bez zásahu do C |
| Podklady | [Důkaz](PROOF-RECONSTRUCTION.md) · [Závislosti](DEPENDENCIES.md) · [Verdikty C0–C22 a reprodukce](CLAIMS.md) · [Chyba a oprava](ISSUES.md) · [Primární prameny](SOURCES.md) |

## 1. Nejsilnější potvrzený výrok

**Stav `PROVEN` v rozsahu psaného důkazu.** Pro každou posloupnost $d_j\in\mathbb Z_{\ge0}$, $j\ge1$, s konečným nosičem existuje nekonečně mnoho kladných celých $n$ nedělitelných třemi, pro která současně pro všechna $j\ge1$ platí

$$
 C(3^{j-1}n)+3-C(3^j n)=d_j.
$$

Zde $C$ je minimální počet jedniček při sčítání a násobení. Nutnost plyne z toho, že $L_j=C(3^j n)-3j$ je nerostoucí celočíselná posloupnost zdola omezená $3\log_3 n$. Postačitelnost dává původní konstrukce v [PATTERNS.md](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md). Platí i pro prázdný nosič, libovolně dlouhé mezery, přilehlé poklesy a celý nekonečný konec.

Pro $K(n)$ rovné prvnímu indexu minima $C_*(n)=\min_{j\ge0} L_j$ a $\Delta(n)=C(n)-C_*(n)$ dostáváme

$$
 K(n)=\max(\{0\}\cup\{j:d_j>0\}),\qquad \Delta(n)=\sum_{j\ge1}d_j.
$$

Každá kladná dvojice je tedy dosažitelná i jediným poklesem. Jedinou další dvojicí je $(0,0)$. Každý vzor lze realizovat nekonečně často s libovolnou předem danou dolní mezí pro počet různých prvočíselných dělitelů. Prvočíselné vstupy zajištěny nejsou.

**Další přímý důsledek D1.** Po fixaci vzoru dává konstrukce celou rodinu $a3^k+b$ od jistého $k_0$ s pevnými $a,b>0$. Počet jejích členů do $X$ je pro velká $X$ roven $\lfloor\log_3((X-b)/a)\rfloor-k_0+1$. Počet všech realizací je proto alespoň $\log_3 X-O_{(d_j)}(1)$. Tato dolní mez neurčuje přirozenou hustotu.

## 2. Rozhodující kontroly

| Riziko | Výsledek rekonstrukce |
|---|---|
| Jiný levnější kořen nebo skrytá shoda cen | Omezený defekt omezuje počet počátečních trojkových jednotek. Dva smíšené exponenty v roznásobení vynutí rozdělení celých skupin podle jednoho činitele. Menší činitel pak musí dělit obě části čísla. Indukce porovná skutečné ceny všech přípustných kořenů. |
| Záměna bodové asymptotiky a minima přes všechna $j$ | V prvním stabilním násobku nelze samostatně oddělit faktor 3. Po rozvinutí těsných součinů se omezí počet zbývajících faktorů i jejich valuace. Tím vznikne jednotná mez $V$ před použitím bodového výsledku. |
| Levný rozklad za stabilní ceny | Argument s přenosy platí i s pevnou cenovou rezervou. V (2) stačí konečné množství dělitelů $b$. Společný dělitel $a,t$ neporušuje důkaz. |
| Chybná normalizace v (4) | Kladný celočíselný zbytek $w$ a mez na váhy vynutí $y=3^u$. Hornerův výraz pro předchozí odečty sahá nejvýše do polohy $r-v$. Tím se vrátí cena $3v$ a uvnitř minima opravdu patří běžné $C(3^v a)$. |
| Poslední pokles a skrytý pozdější pokles | Obě strany (4) jsou konstantní od $\max(V,h+K(a))$. Všechna porovnání do tohoto indexu platí od společného prahu pro $k$. |
| Kruhová volba parametrů | Čekání a velikosti určují $D_i$. Nízké číslice a formální váhy určují $t_i,S_i,W_i$ před volbou velkých exponentů. Pořadí je seznam, $m$, $\ell$, pak $k_1,\ldots,k_R$. Přenosy a oddělení kopií potvrdí skutečné váhy. |

V [rekonstrukci §§1–9](PROOF-RECONSTRUCTION.md) jsou podrobné důkazy včetně konkrétní postačující meze pro koeficient v (4). Tato mez jen rozepisuje „dost velké“ z původního argumentu. [Samostatné verdikty pro (1) až (8)](CLAIMS.md) nevyžadují oslabení žádného kvantifikátoru.

## 3. Altmanova otázka

V [preprintu v2, s. 8](https://arxiv.org/pdf/1606.03635#page=8) je to otázka 2.5. V [Integers 18 (2018), A45, s. 10](https://math.colgate.edu/~integers/s45/s45.pdf#page=10) jde o otázku 2. Při posuzování je důležité odlišit samotnou větu E a to, co plyne z celého souboru pomocných výsledků.

| Část otázky | Verdikt D1 |
|---|---|
| Mohou $K(n)$ a $\Delta(n)$ být libovolně velké, nebo jsou omezené konstantou? | **Vyřešeno.** Obě jsou současně neomezené. E dovoluje přesně předepsat obě hodnoty, i jednu při druhé pevné a kladné. Už B poskytuje společnou dolní mez $\Omega(\log\log n)$ na nekonečné podposloupnosti. |
| Existuje explicitní horní mez pro $K(n)$ nebo $\Delta(n)$? | **V doslovném znění vyřešeno pro obě.** Jednotný odhad v [RIGIDITY §2](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/RIGIDITY.md#L25-L36) lze vyjádřit čistě pomocí $n$. Substituci uvádím níže. Pro $\Delta$ stačí již základní odhady. Optimální řád ani praktický práh z toho neplyne. |
| Jaká je přirozená hustota nestabilních čísel? | **Nevyřešeno.** C neprokazuje existenci ani hodnotu limity. Nekonečnost jednotlivých rodin ani pozorované konečné podíly neurčují asymptotickou četnost. |

**Explicitní vyjádření v $n$ doplněné v D1.** Binární konstrukce a logaritmická dolní mez dávají $\delta_C(n)\le U$ a $\Delta(n)\le\delta_C(n)$, kde

$$
 U=1+3\lfloor\log_2 n\rfloor-3\log_3 n,\qquad e=2-3\log_3 2 .
$$

Dosazením do §2 rekonstrukce dostaneme pro všechna $n\ge1$

$$
\begin{aligned}
 \Delta(n)&\le\lfloor U\rfloor,\\
 K(n)&\le \lfloor U/e\rfloor\left(
 \left\lceil\log_3\left\lceil2\cdot3^{U/3}\right\rceil\right\rceil+
 \left\lceil2^{U/e}\right\rceil+1\right).
\end{aligned}
$$

Tento odhad nevyžaduje předchozí znalost $C(n)$ ani $K(n)$. Otázku priority u mezí je třeba posuzovat odděleně. Zvláště horní mez pro $\Delta$ je elementární.

## 4. Vedlejší chyba, reprodukce a doporučení

**Oprava před přijetím souboru C.** V [pátém řádku tabulky protipříkladů](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/COUNTEREXAMPLES.md#L11) není oprávněné vynechat jediný optimální součin z obecného testu uzavřenosti. U $3772=46\cdot82$ je jediným těsným součinem právě tento součin a chybí optimální řezy přes 2 a 1886. Doplněný průchod našel 1 113 takových selhání s jediným řezem do milionu. Nejmenší porušení napříč všemi případy zůstává 230. Četnosti výslovně podmíněné alespoň dvěma kořeny zůstávají platné. [ISSUES.md](ISSUES.md) uvádí minimální textovou opravu, regresní případ a úplný kód kontroly.

**Druh evidence.** A a E jsou analytické a nepotřebují cenu z tabulky ani předpoklad o prvočíslech. B, C a neomezený rozdíl z D navíc používají prvočíselnou větu. D pro 73 vystačí s malou ručně ověřitelnou tabulkou zbytků. Konkrétní malé stability v dalších příkladech C přebírá z publikované věty. V §12 rekonstrukce je vlastní analytická redukce D1 na přesnou kontrolu do 512. Tu nelze zaměňovat za součást původního důkazu.

**Reprodukce.** Přehrání nad kontrolovanými vstupy A a B se shodlo ve všech 18 výstupech i manifestu. Nezávislý výpočet potvrdil mimo jiné všech 19 buněk společného histogramu a 60 řádků tabulky začátků trajektorií. Prošlo osm testů C a všech 222 testů základního repozitáře. Konečné výpočty netestují všechny členy nekonečné posloupnosti. K tomu slouží důkaz.

**Hranice závěru.** Výsledek je vhodný k externí matematické recenzi po uvedené lokální opravě. Jde o nezávislou AI oponenturu psaného důkazu bez formální verifikace. Prioritu vůči ohlášené práci o $q3^k+r$ nelze potvrdit z dostupných podkladů. Podmíněný výrok o kompaktech, konkrétní stabilita u $k=21$, prvočíselné vstupy a obecná H-0003 mají nadále své vlastní, oddělené důkazní požadavky.
