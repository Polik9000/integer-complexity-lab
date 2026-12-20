# Formát icl-atlas/1

Verzi určuje `PRAGMA user_version=1` a `metadata.schema`. SQL definice je v [schema.sql](schema.sql).
Klíče `n, a, b, p_min, p_max` jsou v SQLite a v exportu řetězce desítkových číslic ASCII
bez znaménka a úvodních nul. Nula nemá řádek. Pro numerické pořadí užij
`ORDER BY length(n), n COLLATE BINARY`. Porovnání dvou stejně dlouhých zápisů
odpovídá porovnání od nejvýznamnější číslice. Operace na klíčích včetně $n^2$
provádí Python s libovolnou přesností. SQLite `CAST AS INTEGER` ani tabulkový procesor
s automatickou detekcí čísel nezachová všechny klíče. Ceny a počty jsou celá čísla.
Schéma v1 je určeno pro zde popsané meze generátoru.

## Význam tvrzení

| Tabulka nebo pohled | Význam jednoho řádku |
|---|---|
| `numbers` | Jeden klíč, dolní a horní mez včetně, `c_exact` jen při shodě ověřených mezí, `evidence_id` a rozsah kořenů. |
| `root_splits` | Všechny doložené těsné kořeny. Klíč `(n,op,a,b)`. Hodnoty `ca,cb` jsou přesné ceny obou operandů. Rozsah a doklad se dědí přes `numbers.n`. |
| `expressions` | Jeden reprezentant na číslo. `leaf` je doslovná jednička. `dag` odkazuje na těsný kořen a přes něj na menší hodnoty. `upper` uchovává doslovný horní výraz. `cost` vždy souhlasí s horní mezí. |
| `evidence` | Identifikátor dokladu, zdroj, umístění, projektový status, rozsah místní kontroly a datum zaznamenaného experimentu. `checked_on` je datum vydané sady, ne čas opakování příkazu. |
| `sources` | Cesta s revizí, soubor v sadě nebo bibliografický odkaz. SHA-256 patří bajtům souboru, u odkazů na literaturu může chybět. |
| `features` | Faktorizace, valuace, číslice, přibližný defekt a údaje o kořenech podle pravidel níže. |
| `neighbours`, `cross_relations` | Ceny pro $n-1,n+1,2n,3n,n^2$ v téže databázi, jen pokud jsou obě ceny přesné. Pohled přidává `triple_gap`. |
| `atlas` | Spojení čísel, důkazního statusu, vlastností a sousedů pro dotazy. |
| `symbolic_families` | Formule s předpoklady, původem a statusem. Pouhý zápis rodiny negeneruje položky `c_exact`. |

**Status platí pro uložené tvrzení.** `COMPUTATIONALLY VERIFIED` u řádku s
`c_exact IS NULL` se týká mezí. Pro výběr minim používej `WHERE c_exact IS NOT NULL`,
pro vyčerpávající statistiku kořenů navíc `root_scope IN ('ALL','LEAF')`.
Pro statistiku souvislého rozsahu vždy přidej `evidence_id='dp'`. V rozšířené databázi
mohou vztahy přes hranici DP zahrnout přesná čísla z archivu. Není dovoleno nahrazovat
NULL nulou.

| `root_scope` | Uložené informace |
|---|---|
| `LEAF` | Jen $n=1$. Žádný kořen, počty i oba příznaky $+1$ jsou 0. |
| `ALL` | Úplný seznam. Platí v souvislé části pro $n\ge2$ a po zvláštní kontrole u $M_{67}$. |
| `PARTIAL` | Aspoň jeden těsný kořen z ověřeného optimálního stromu. Počty a kategorie jsou NULL. Přítomnost typu nebo $+1$ dává 1, nedoložená možnost zůstane NULL. Jiný kořen vyloučí povinnost $+1$, jinak zůstane NULL. |
| `UNKNOWN` | Pouze meze. Žádné uložené těsné kořeny, všechny souhrny kořenů jsou NULL. |

Pro úplné údaje označují `add_count` a `mul_count` počty neuspořádaných párů
zvlášť podle operátoru. `root_add_possible` a `root_mul_possible` testují kladnost
těchto počtů. Dvojicím (0,0), (1,0), (0,1), (1,1) odpovídají `leaf`, `add-only`,
`mul-only`, `both`. `plus_one` značí přítomnost `(+,1,n-1)` a
`plus_one_required` jeho přítomnost jako jediného kořene vůbec.

**Volba reprezentanta.** První je násobení, pak sčítání, v rámci operátoru
nejmenší číselné $a$. Volí se rekurzivně ze známých kořenů. V řídké části jde
o volbu v daném snímku. Přidání svědka může změnit reprezentanta.
Při výpisu se každá hrana expanduje samostatně, i pro $a=b$. Každý uzel stojí
součet cen obou synů. Dvakrát použitý odkaz na tentýž strom platí dvakrát.

**Aritmetika.** `factorization` používá `p^e` v rostoucím pořadí prvočísel
s oddělovačem `*`, pro prázdný součin znak `1`. Jde o popis rozkladu. Výrazový
parser povoluje pouze list 1, binární `+` a `*`, závorky a bílé znaky dle
`algorithms/expression.py`. `factor_status` je `complete` nebo `unknown`.
`primality` rozlišuje `unit`, `prime`, `composite` a `unknown`. Žádná
pravděpodobná prvočísla nejsou vydávána za potvrzená. `omega_distinct`
počítá různé prvočinitele, `omega_total` včetně násobností. Extrémy pro 1
jsou NULL. Neúplný rozklad neposkytuje počty ani extrémy.
`v2,v3,v5,v7` jsou počty přesných opakovaných dělení. `len2,sum2,len3,sum3`
měří délku bez úvodních nul a součet číslic. `defect` je
$C(n)-3\log_3 n$ pro přesnou cenu, jinak NULL. Zobrazení se zaokrouhluje
z binary64 na devět desetinných míst, bez záruky poslední cifry. Pro přesné
porovnání $\delta(x)<\delta(y)$ lze porovnat $3^{C(x)}y^3<3^{C(y)}x^3$.
Pro $\delta(n)<1$ se užívá $3^{C(n)-1}<n^3$.
V auditovaném běhu `1m` se zobrazení ve dvou případech liší od zaokrouhlení
skutečného defektu na devět míst. U $517634$ je uloženo `4.071882747`
(nejbližší `4.071882746`), u $813086$ je uloženo `4.838776780`
(nejbližší `4.838776779`). Viz [intervalová kontrola B](https://github.com/Polik9000/integer-complexity-lab/blob/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit/check_database.py).
Pro rozhodování o pořadí a mezích používej celočíselné vztahy výše.

`triple_gap` je $C(3n)-C(n)-3$, tedy nekladné číslo. Nula dokládá jednu
rovnost. Stabilita požaduje $C(3^k n)=C(n)+3k$ pro každé celé $k\ge1$.

## Proč jsou kořeny úplné

Následuje argument správnosti algoritmu za předpokladu aritmetiky popsané níže.
Jde o vlastní odvození a kontrolu implementace v rozsahu `COMPUTATIONALLY VERIFIED`.
[Selfridgeova mez](../../proof-exact-search.md) má také historický důkaz v Leanu
([R-0008](../../../RESULTS.md)). Celý atlas formálně ověřen není.

1. Přípustný konečný strom je list 1 nebo součet či součin dvou stromů. Každý
   podstrom optimálního stromu je optimální, protože levnější náhrada by při
   zachování hodnoty zlevnila i celý strom. Náhrada konkrétního podstromu
   $1\cdot E$ výrazem $E$ odebere jeden list. Hodnota $e$ výrazu i minimum
   $C(e)$ zůstávají stejné.
   Tedy pro $n\ge2$ jsou obě ramena menší než $n$. Po uspořádání $a\le b$
   jsou kandidáty všechny součty $a+b=n$ a součiny $ab=n$ s $a\ge2$ u součinu.
   Jejich ceny jsou $C(a)+C(b)$. Každá se realizuje spojením optimálních stromů,
   takže minimum je přesně $C(n)$, s prázdným minimem $+\infty$.
2. Zdrojový C program na konci iterace $b$ rozesílá ceny součinů $ab$
   pro $2\le a\le b$ a $ab\le N$. Každý přípustný pár dostihne svůj cíl právě jednou,
   ještě před jeho zpracováním. Odhad pro součet $1+(n-1)$ existuje vždy.
   Při ceně `best` je přísné zlepšení celé, nejvýše `best-1`.
   Selfridge pro obě ramena dává $(a(n-a))^3\le3^{\mathrm{best}-1}$.
   Rozdíl součinů v sousedních bodech je $n-2a-1>0$ při $a+1\le\lfloor n/2\rfloor$.
   Po prvním porušení nemá smysl pokračovat, ani při poklesu nejlepší ceny.
   Indukce od $C(1)=1$ dává tabulku.
3. Pro výčet **rovností** je na pravé straně $3^{C(n)}$. `splits` používá
   celočíselnou dolní celou část třetí odmocniny, včetně rovnosti. Každá
   předpočtená mez $L_j$ musí splnit $L_j^3\le3^j<(L_j+1)^3$.
   U 11 je součet $2+9$ těsný a $3^7<18^3\le3^8$. Samotný test 10 nestačí
   k odhalení záměny prahu, neboť $9^3=3^6$. Síto prvních dělitelů přepisuje
   dosud nedotčené násobky prvočísel od $p^2$. Menší složené násobky už mají
   menšího dělitele. Opakované dělení tedy dá úplný prvočíselný rozklad.
   Volba každého exponentu od nuly do zjištěné násobnosti generuje právě
   všechny dělitele, každý jednou. Omezení $1<a,\ a^2\le n$ zahrne i čtverce.
4. Druhá cesta `counts` prochází násobky přímo dvojitou smyčkou, bez faktorizace.
   Pro součty stačí širší podmínka $(an)^3\le8\cdot3^{C(n)}$, protože
   $n-a\ge n/2$. Odmítá levnější kořen i chybějícího svědka. Indukcí jsou tedy
   ceny správné i bez důvěry v optimalizace výrobce. Kontrola ověří každý uložený
   pár, jeho pořadí, cenu, vazby na děti a unikátnost. Inkluze konečných množin
   a shodný počet dávají rovnost. Neprunovaný test navíc porovná konkrétní množiny.
5. Rekurzivní volba libovolného těsného kořene a libovolných optimálních dětí tak
   reprezentuje právě všechny optimální binární stromy modulo záměnu dětí. Při
   stejných hodnotách ramen je třeba vzít neuspořádanou dvojici stromů s opakováním.
   Asociativita ani distributivita se nekvotientují. Počet stromů neuvádíme.
   Pro úplnost tohoto popisu je zapotřebí úplnost všech dosažitelných potomků,
   kterou garantuje souvislá část. Úplnost samotného kořene $M_{67}$ ji nezaručuje.

## Rozsahy typů a binární soubory

Ceny v `cost.bin` mají jeden bajt na index od 0 do $N$, nultý je 0.
Původní [C kód](../../../algorithms/c/complexity_table.c) povoluje
$1\le N\le4\,000\,000\,000$. Vyžaduje dostatečný `size_t`, paměť a
`unsigned __int128`. Pracuje se na 64bitovém stroji. Součiny indexů
nepřesáhnou $(4\cdot10^9)^2<2^{64}$. Pro $n=2,3$ jsou ceny 2,3. Od 4 kontroluje
první průchod smyčkou `best-1 <= 80` před přístupem do pole. V úspěšném běhu
jsou tím finalizované ceny nejvýše 81. Indukčně obě sčítané ceny dají nejvýše
162, bezpečně pod 255. Zdroj sám neprokazuje, že limit 80 vystačí pro všechny
povolené vstupy. Atlas omezuje hustou databázi na $10^6$, kompaktní vrstvu na
$4\cdot10^8$ a u ní vyžaduje cenu nejvýše 80.

Horní konec původní bisekce $2^{43}$ by měl příliš velkou třetí mocninu.
První zkoušený střed je $2^{42}$. Pokud dolní mez vzroste, druhý je
$3\cdot2^{41}$, jehož třetí mocnina $27\cdot2^{123}$ leží mezi $3^{80}$ a
$2^{128}$. Tento střed je zamítnut a žádný vyšší už se nezkouší. Ani ve větvi
s nižším prvním odhadem nehrozí přetečení. $3^{80}$ se vejde, poslední násobení
po vyplnění celé tabulky může v neznaménkovém typu přetéct modulo $2^{128}$,
jeho výsledek se už nečte. Nezávislý `compact.c` místo zkušební třetí mocniny
porovnává $m^2\le\lfloor3^j/m\rfloor$. Pro širší limit použije
$\lfloor 2L_j/n\rfloor$, protože $a(n-a)$ je celé a při těsnosti nejvýše $L_j$.
Souhrnné počty jsou 64bitové. V Pythonu je hustý počet kořenů v `array('I')`,
bezpečně pod $n/2+\sqrt n$ až na možnost rovnosti v hrubé mezi.

`flags.bin` má stejnou délku jako ceny. Váhy bitů 1, 2, 4, 8 znamenají postupně
možnost součtu, možnost součinu, možnost $+1$, povinnost $+1$. Indexy 0 a 1
jsou nulové. Každý bit má úplnou rozhodovací kontrolu, jednotlivé kořeny zde
uloženy nejsou. `wide.py` je umí dopočítat pro vybraný index.
V CSV označuje prázdné pole SQL NULL, `roots` je JSON pole pětic
`[op,a,b,ca,cb]`. V JSONL je jeden objekt na řádek, UTF-8 a LF.

## Řídké vstupy a hranice důvěry

- `inputs.json` váže revize a otisky původních souborů. `history.jsonl` drží
  historické výroky. `pilot_line` míří do EXP-0002, `he_lines` do obou souborů
  EXP-0003, `upper` do EXP-0008. Položky `source=main` odpovídají R-0200,
  R-0201, R-0203 nebo R-0204 podle exponentu. Další záznamy jsou samostatné doklady.
  Různě drahá svědectví horní meze nejsou rozporem.
- `witnesses.jsonl` nese text nebo recept. Pro krok 1 se vytvoří $2M_j+1$.
  Kroky 2 a 3 násobí $M_j$ číslem $1+2^j$ nebo $1+2^j(1+2^j)$.
  Každé $2^j$ je součin $j$ kopií `(1+1)`. Kontroluje se otisk textu, hodnota
  i počet listů. Všechny tyto příklady s exponentem nad 69 mají pouze horní
  mez a celočíselnou dolní mez od Selfridge.
- `lower.jsonl` je záznam dokončených kontrol, nikoli náhrada důkazu.
  `gt=j` znamená $C(n)>j$. `body_sha256` pokrývá rozbalené řádky od druhého
  včetně koncového záznamu a LF. `records` počítá vnitřní záznamy. `raised`
  zaznamenává odmítnutí současně zvýšené hlavičky, kořenového nároku a vnějšího
  pinu. `archived` u `rank/cover` rozlišuje shodu s otiskem z PR a dodatečnou
  místní kontrolu. Nové bajty gzip nejsou identitou matematických dat.
- `load_checked` před načtením kontroluje soubory vůči manifestu vydání.
  Důvěra se opírá o konkrétní revizi. Změna dat i manifestu společně není tímto
  mechanismem vyloučena. Úplná nová kontrola vyžaduje `audit.py`, `replay.py`
  a porovnání výstupů. Jakýkoli nesoulad zastaví sestavení. Zdrojové soubory
  a dokončené kontroly zůstávají oddělené, konfliktní řádek se nevybírá.
- Faktory pod $2^{70}$ navrhuje existující faktorizátor. Každé malé prvočíslo
  pod 65 536 se testuje dělením. Pro větší $p$ se rekurzivně ověří úplný rozklad
  $p-1$ a hledá se svědek $2\le a\le1025$ s $a^{p-1}=1\bmod p$ a
  $\gcd(a^{(p-1)/q}-1,p)=1$ pro každý prvočíselný $q\mid p-1$.
  Pro každý prvočíselný dělitel $r$ čísla $p$ tím má $a$ modulo $r$ řád
  $p-1$, takže $p-1\le r-1$ a $r=p$. Bez svědka se běh zastaví. Rozklady
  nad zvolenou hranicí se nevyžadují. Výsledný součin se ověřuje přesně.

## Přenosné výřezy a čtení důkazů

- `sample.csv` je výřez z `p1`. Sousedé se hledají v celé původní databázi.
  Sloupce cen se načítají jako celá čísla s přípustnou hodnotou NULL.
  V CSV prázdný řetězec u těchto sloupců znamená NULL.
- `sparse.csv` obsahuje jeden řádek na hodnotu archivu nad 1 v numerickém pořadí,
  včetně případů překrytých později hustou vrstvou. `known_roots` je počet
  **uložených** dokladů různých kořenů. Nula v rozsahu `UNKNOWN` neříká nic
  o skutečném počtu. `basis` odkazuje na jeden doklad ceny, připojené kořeny
  jsou sjednocením přes všechna optimální svědectví v dané verzi.
  `witnesses.jsonl:i` znamená řádek od jedné, `lower.jsonl#t` všechny protokoly
  s `tag=t`. U odvozených masek se výraz znovu sestaví funkcí `fermat` a ověří
  v celém součinu pro $M_{64}$. Pro zobrazení konkrétních párů použij
  `atlas.py query` nad databází s připojeným archivem.
- `wide-sample.jsonl` udává `scope_on_demand` pro vypsanou hodnotu,
  `cost_sha256` pro celou vstupní tabulku a stejné pětice kořenů jako CSV.
- `proof-files.jsonl` uvádí soubory v pořadí `lower.jsonl`, vždy originál a
  zvýšený nárok. `raw_bytes` a `raw_sha256` zahrnují celou rozbalenou
  hlavičku, tělo i koncový LF. Čtyři původní `k*.jsonl.gz` jsou verzované
  v `lean-cert/data/certs`, ostatní soubory vznikají v pracovním adresáři.
- `MANIFEST.json` má samostatné skupiny `files`, `runs` a `verification`.
  Uvádí i hlavní verze programů, časování, počty a rozpočtové výluky.
  Obsah samotného manifestu se váže k revizi Git. Odkazy v `files`
  jsou relativní k adresáři manifestu. Jiné schéma vyžaduje novou verzi.
  `run.json` obsahuje parametry a kontrolní součty konkrétního sestavení.
  Výstup generovaný z nových zdrojů nemá automaticky status tohoto vydání.
