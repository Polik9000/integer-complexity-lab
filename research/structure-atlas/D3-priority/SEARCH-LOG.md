# Rešeršní protokol

**Stav k 21. 12. 2026.** Cílem bylo najít starší výslovný výsledek, obecnější větu, z níž lze výkon Atlasu C odvodit, nebo překážku ověření. Jde o výběrovou rešerši s kontrolou primárních pasáží. Počty níže jsou pozorované počty záznamů, u některých rozhraní včetně duplicit preprintů. Nejsou bibliometrickým odhadem velikosti oboru. Všude rozlišuji dohledání odkazu, přístup k abstraktu a kontrolu plného textu.

## 1. Korpus a pravidla porovnání

* Jediným posuzovaným výstupem projektu je [PR 23 na 48f5a47259b9461bbab543cc8df6df4474949af7](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). Převzal jsem texty včetně CLAIMS, RIGIDITY, PATTERNS, THEOREMS, TRANSFER, dokumentace metodiky, negativních testů, NEXT a datové tabulky prime-prefix.csv. Z dřívějšího projektu jsem kontroloval relevantní H-0003 a dodatek EXP-0009. Souběžné oponentury D1 a D2 jsem nečetl. Při externím hledání na GitHubu jsem vyřazoval repozitáře vlastníka posuzované práce.
* Základní kontrolou byla obousměrná vazba mezi [D14], [AZ], [W], [R], [A18], [ID], [SS], [AR23] a [AR24]. U [A18] jsem srovnal arXiv v1 a v2 s časopisem. Pro [SS] jsem otevřel všech šest PDF přes stránky verzí arXivu. V každém jsem prověřil odkaz na připravovanou práci a jeho číslo v bibliografii. Podrobné čtení matematických výsledků vychází z v6 s kontrolou staršího znění relevantních důsledků ve v1. Hledal jsem samostatně otázku, příklady, předpoklady vět, algoritmus a bibliografie. Časopisecký [SS] poskytl jen veřejnou část včetně seznamu literatury.
* U každé možné shody jsem rozlišil jednotlivé hodnoty, celé konečné prefixy, nekonečné ocasy, pořadí kvantifikátorů, běžnou či stabilní cenu, jeden optimální výraz či všechny kořeny. Číslování a odkazy jsou v [SOURCES.md](SOURCES.md). Důsledky, které jsem dopočítal nebo odvodil s využitím znalosti cíle, jsou v [REPORT.md](REPORT.md).

## 2. Skutečný rozsah přístupu

| Služba | Co bylo dostupné a provedeno | Co zůstalo omezené |
|---|---|---|
| [arXiv](https://arxiv.org/) | Webové vyhledávání, specializované vyhledávání v obsahu arXivu, stránky záznamů, PDF a verze. Kontrola hlavních oddílů i závěrečných bibliografií. Doplňkové kontroly na [2603.20876](https://arxiv.org/abs/2603.20876) a [2611.37265](https://arxiv.org/abs/2611.37265). | Žádný lokální úplný dump. Vzorce se tokenizují nespolehlivě. Některé dotazy na čísla vracely zcela nesouvisející práce. |
| [Google Scholar](https://scholar.google.com/) | Přímý dotaz ve webovém rozhraní na „integer complexity“ Altman Reyna. Dále vyhledávání veřejně indexovaných stránek. | Přímá služba odmítla automatizované dotazy. **Žádný použitelný přímý seznam výsledků ani citací Scholar.** |
| [zbMATH Open](https://zbmath.org/) | Přímé veřejné rozhraní. Dotaz ti:"integer complexity" ukázal 17 záznamů, prošel jsem názvy. [Profil H. J. Altmana](https://zbmath.org/authors/altman.harry-j) obsahoval 11 publikací. [Průnik obou autorských identit](https://zbmath.org/?q=ai%3Aaltman.harry-j+ai%3Aarias-de-reyna-martinez.juan) ukázal arXiv:2111.00671. [Citující práce A18](https://zbmath.org/?q=rf%3A7069728) měly pět záznamů. | Jména s jiným přiřazením, neindexované rukopisy a zpoždění mezi preprintem a recenzí mohou uniknout. |
| [MathSciNet](https://mathscinet.ams.org/) | Přímý vstup do vyhledávání publikací s výrazem „integer complexity“ a pokusy o veřejné vyhledávání na doménách AMS. | Přístup k bibliografické službě vyžadoval institucionální přihlášení. Webový index byl omezený. **Žádné interní recenze, MR seznam ani ověřený citační graf.** |
| [OpenAlex](https://openalex.org/) | Veřejné rozhraní. Dotazy *integer complexity Altman* a *"integer complexity" AND "stability" AND "self-similarity"*. Identifikace [W2421666097](https://openalex.org/works/W2421666097), [W3210909212](https://openalex.org/works/W3210909212), filtrování citací a načtení detailu [W7242601622](https://openalex.org/works/W7242601622). | U druhého výchozího záznamu byl na kartě počet 2, ve výsledku filtru jen jeden identifikovatelný záznam. Nevyvozuji z toho, že další citace neexistuje. |
| [Crossref Metadata Search](https://search.crossref.org/) | Přímé zadání *Harry Altman Juan Arias de Reyna integer complexity* a *"The Complexity of q3^k+r" Altman Arias de Reyna*. Prošel jsem horní výsledky prvních stran, dohledal článek [SS] pod DOI 10.1142/S1793042126500697 a srovnal další identifikátory s názvy. | Velká množství přibližných shod. Žádné systematické procházení všech stran ani plné sítě citací Crossref. Chybějící přesná shoda neznamená neexistenci DOI. |
| [Semantic Scholar](https://www.semanticscholar.org/) | Webové rozhraní, *integer complexity Harry Altman*, uvedeno 74 zásahů, prošel jsem první stranu, obě stránky [profilu](https://www.semanticscholar.org/author/Harry-J.-Altman/30244123) s 18 položkami a dostupné seznamy citací obou hlavních prací. | Duplicity a rozdíly v datech. Neprošel jsem plné texty všech 74 položek. |
| [Univerzita Michigan](https://hdl.handle.net/2027.42/108986), [Sevilla](https://idus.us.es/), [Lotyšská univerzita](https://research.lu.lv/) | Disertace [D14], její autorská kopie a univerzitní záznam, hledání v Seville, [SISIUS](https://investigacion.us.es/sisius/sis_showpub.php?idpers=844), publikační záznamy [LV1, LV2]. | Různé úrovně přístupu od záznamu přes ukázky po plný text. [Lotyšský experimentální web](https://expmath.lumii.lv/wiki/index.php/Integer_Complexity) se objevoval v úryvcích, přímé načtení nebylo spolehlivé. |
| Osobní weby a konference | [Altman](https://hjaltman.github.io/), [Arias de Reyna](https://personal.us.es/arias/Publications.html), [Maine/Québec 2015](https://www.maine-quebec.mat.ulaval.ca/mq15.html), poster SMALL 2016, DCFS 2015, SOSA 2024 a ISAAC 2022. Program, abstrakt, poster nebo příslušný text podle jednotlivého zdroje. | Nelze prověřit obsah všech přednesených referátů, interních seminářů ani neveřejných prezentací. |
| [MathOverflow](https://mathoverflow.net/) | Vyhledávání přes doménu a kontrola dostupných vláken a úryvků, zejména [75792](https://mathoverflow.net/questions/75792) o mocninách, [61929](https://mathoverflow.net/questions/61929/naturally-occurring-orderings) o uspořádání a [338650](https://mathoverflow.net/questions/338650/integer-complexity-generalization) o zobecnění. | Webový index, bez úplného exportu komentářů, historie a smazaných příspěvků. Výsledek pro jednotlivé mocniny a zobecnění množiny povolených konstant mají jiné kvantifikátory. |
| [OEIS](https://oeis.org/) | Vedle webového indexu přímá kontrola devíti záznamů z [Git exportu](https://github.com/oeis/oeisdata/tree/44796b6a021f8a455bdb1e726f06fd8086ba366f/seq), A005245, A195101, A189123–5, A214833, A244743, A380464, A350723. | Živé rozhraní nespolehlivé. Kontroloval jsem komentáře, definice a odkazy v daném snímku, bez vyčerpávajícího auditu datových souborů a historie editací. |
| GitHub | Přímé hledání repozitářů, čtení vybraných souborů a historie autorova webu, viz §4. | Hledání v názvu, popisu a README nenahradí celosvětový index všech větví, kódu nebo neveřejných repozitářů. |
| Databáze problémů a práce využívající AI | MathDB, Hexagon, aiXiv, arXiv, OpenAlex/Zenodo, veřejné formalizační projekty. Podrobnosti viz §4. | Přístup od úryvku po plný text. U deklarací AI rozlišuji vlastní uvedení autora od pouhé přítomnosti kódu. Bez podkladu nepřisuzuji autorům využití AI. |

Při neúspěchu obecných dotazů na databázové weby jsem zkoušel přímá rozhraní. Zejména u zbMATH, Crossrefu, OpenAlex a Semantic Scholar se podařilo získat více než z pouhého webového indexu. Nepřístupnost Scholar ani MathSciNet jsem tím neodstranil.

## 3. Zpětný a dopředný průchod citacemi

**Zpětně.** Od otázky [A18] §2.4 jsem se vrátil k otázkám 5.1.11 a 6.5.1 v [D14], ke starším tabulkám, stabilizaci [AZ], Conjetura 1 [AR00] a pokrytí v [W, R]. Od [SS] §1.3 a §5 jsem zvlášť sledoval původní afinní domněnku, její protipříklad, vztah k ceně rozkladu a dvě sousední položky bibliografie. Od [AR24] §4.2 vede cesta přes jiné jméno preprintu [AR23] k jeho citaci [12]. Od A244743 vede k [VL] i k vedlejší otázce o AddExc. Od A380464 a citací [A18] vede ke Campbellově novější publikaci. Identifikátory, stránky a dosah jsou v [SOURCES.md](SOURCES.md).

**Dopředu.** Následují pozorované výsledky filtrů. Zdroje jsem slučoval podle autorů, názvu a obsahu, nikoli součtem vykázaných citací.

* [zbMATH, citace Zbl 1448.11019](https://zbmath.org/?q=rf%3A7069728) ukázal Campbella o násobcích (08256917), jeho binární variantu (1571.11017), Ariasovu anglickou verzi a práci o kompaktech (1539.11023, 1539.11022) a Cordwell et al. (1417.68063).
* [OpenAlex, práce odkazující na W2421666097](https://openalex.org/works?page=1&filter=referenced_works:w2421666097) zobrazil Cordwell et al., *The Integer Defect*, Shrivera, Ariase 2302.06224 a Correiu. [Filtr W3210909212](https://openalex.org/works?page=1&filter=referenced_works:w3210909212) zpřístupnil [W4320854386](https://openalex.org/works/W4320854386), preprint k aritmetickým kompaktům.
* [Semantic Scholar, A18](https://www.semanticscholar.org/paper/Integer-Complexity%3A-Algorithms-and-Computational-Altman/f41ccd00b48f55c365a51e0e129d11c2e5815305), dvě strany, 11 citujících záznamů. Konyagin–Oganesyan, He, Cordwell et al., Ariasův preprint o kompaktech, Campbellova binární varianta, *Internal Structure of Addition Chains*, Amano, [SS], [AR24], anglická verze [AR00] a Masierak.
* [Semantic Scholar, SS](https://www.semanticscholar.org/paper/Integer-complexity%3A-Stability-and-Self-Similarity-Altman-Arias-de-Reyna/e5e925e00790c73b720cd1a7209169ff27ef7fec), tři záznamy. Arias A21, Arias A19 a Blanchi. Dvě práce citují starší preprint před vydáním časopisecké verze. Sčítací řetězce umožňují opakované použití hodnot a mají jiné náklady.

**Kontrola změny názvu [Q].** Vedle doslovné fráze jsem zkoušel varianty bez exponentu a interpunkce, obě pořadí jmen, obecný popis stupně jedna, konstanty 73 a 79 i stabilní gramatiku s inkrementem. Kontroloval jsem, zda případný jednojmenný záznam nemá jiný abstrakt, spoluautora nebo vazbu na [Q]. Jediná konkrétní cena výslovně připsaná této práci, kterou se mi podařilo vystopovat, je v [AR23]. [SS] v1–v4 vedou práci pod [9], v5–v6 pod [8], web vydavatele [SS] pod [7]. Jde o bibliografické stopy, nikoli dostupný rukopis.

## 4. Veřejný kód, předběžné práce, databáze problémů

**Autorské repozitáře.** Vyhledání user:hjaltman zachytilo dva veřejné repozitáře. Zkontroloval jsem [index.html](https://github.com/hjaltman/hjaltman.github.io/blob/9cf6f5e07c0238bc2ed87f7dc898c52aa0d0dc57/index.html) a 75 zpráv commitů na webu. U [lowdefect](https://github.com/hjaltman/lowdefect/tree/9e21cf40006399eff808fcadba71af162acba185) jsem kontroloval čtyři zprávy commitů a relevantní části README.txt, AnswerExtraction.hs, stabinfo.hs a TernaryFamilies.hs. Byly k dispozici výpočty a starší postupy. Nedohledal jsem text připravované práce ani konstrukci požadovaných průběhů.

Použité filtry hledání repozitářů zahrnovaly níže uvedené řetězce. U prvního z nich jsem procházel nejvýše 50 položek, u posledního jsem nedostal relevantní výsledek.

```text
"integer complexity" in:name,description,readme -user:Polik9000
"low-defect" "integer complexity" in:readme -user:Polik9000
"q3^k+r" "Altman" in:readme -user:Polik9000
```

| Zkontrolovaný repozitář a revize | Rozsah relevantního zjištění |
|---|---|
| [hqztrue/integer_complexity](https://github.com/hqztrue/integer_complexity/blob/742e8c5a8716f7102ed4569b4a4c6ff1b4256eb4/README.md) | Implementace výpočtu jedné ceny a horních mezí [HE]. Druhý odkaz na práci *Integer Complexity: Algorithms Meet Horner’s Rule* je v README bez čísla arXivu. Samotný popis algoritmů nedává [Q]. |
| [kcordwel/Integer-Complexity](https://github.com/kcordwel/Integer-Complexity/blob/a7c09db024aef9109941238bee1471a2cac9fb42/README.md) | Kód algoritmické práce [CORD]. |
| [BrettKnox/open-problems-lab](https://github.com/BrettKnox/open-problems-lab/blob/cfce50d3c4958969b63c518981527b87beb2265c/README.md) | Veřejný projekt v Lean. V přehledu výzkumu celočíselné složitosti se zaměřuje na mocniny dvou. |
| [patternscientist/integer-complexity-powers-certificate](https://github.com/patternscientist/integer-complexity-powers-certificate/blob/be74752d6695b4b72ddeea696105441554151ec6/README.md) | V README 32 kontrol dolních mezí u mocnin dvou zmenšených o malé konstanty. |
| [alpalbayrak91-boop/mathoverflow75792-complexity-three-pow-palomar](https://github.com/alpalbayrak91-boop/mathoverflow75792-complexity-three-pow-palomar/blob/c3bdd737bd3027f674529870403a4a9f53dc4ca0/README.md) | Formalizace ceny mocnin tří, $C(3^n)=3n$ pro kladný exponent. |
| [JanisIraids/integer-complexity](https://github.com/JanisIraids/integer-complexity/tree/f69dfa4ed46926bdd2880ec9268a4ea04d2d2419) | Kontrola názvu, stromu a cest v kódu. Bez použitelného kořenového README.md. |

**Veřejné úlohy a AI.** V [MathDB](https://mathdb.com/database?tag=integer-complexity) jsem rozlišil sousední pokles, mocniny, *collapse* a úlohy s efektivními prvočísly. [Karta sousedního poklesu](https://mathdb.com/p/327625/the-unbounded-drop-conjecture-for-integer-complexity) uvedla nula vložených řešení a pramen [VL]. Není to odborná revize stavu otázky. Pojem efektivních prvočísel v [Z22] se opírá o jiné vlastnosti číslic. Vyhledávání na erdosproblems.com bylo omezené pravidly webu. Pro openproblems.net a OpenReview jsem nezískal rozhodující doklad. [Veřejná stopa aiXiv](https://aixiv.online/trace/66/view?page=1&view=raw) se týkala mj. úlohy 75792 o mocninách tří, nikoli libovolného vstupu. [Blanchi na Hexagonu](https://hexagonmath.org/2612.03038v1) uvádí použití AI bez lidského přezkoumání důkazů. Blanchi i Masierak [AC] studují v samostatných pracích příbuzný model sčítacích řetězců. U [TC] jsem četl záznam OpenAlex včetně popisu využití AI. Neprováděl jsem revizi cizích Lean důkazů ani certifikátů.

## 5. Alternativní termíny a opakovatelné dotazy

Hledal jsem zejména průběh po násobení třemi (*drop pattern*, *stabilization length*, *unstable defect*, *stable complexity*, *tripling*), afinní ceny (*degree one*, *low-defect*, *substantial*, *ternary families*), kořenové operace (*solid*, *good factorization*, *mandatory summand*, *increment*) a sousední poklesy (*adjacent*, *consecutive*, *unbounded drop*, *AddExc*, *cheaper multiple*). Zohlednil jsem i španělštinu, ruštinu a lotyšské stopy. Protitestem byly číselné příklady včetně jmen autorů, let, názvů, identifikátorů OEIS a citací.

Následující řetězce jsou skutečně použité opakované kontrolní dotazy. Jsou uspořádané po trojicích. Prvních patnáct trojic prošlo webovým indexem, dvě poslední specializovaným fulltextovým vyhledáváním literatury na arXivu. U tohoto průchodu byl nastaven požadavek na nejvýše deset výsledků ve skupině a omezený objem úryvků. Výsledek společného dotazu může být dominován jediným termínem. Přímé čtení článků a rozhraní popsané výše probíhalo zvlášť. Nejde o kompletní textový přepis všech jednotlivých navigací.

```text
"The complexity of q3" "Altman" "Reyna"
"The complexity of q3^k+r"
"the complexity of q 3 k + r" "Altman" in preparation
"Altman" "Arias de Reyna" "degree one" low defect polynomials complexity q 3^k + r
"integer complexity" affine families q*3^k+r stability formulas stable defect large powers
"73" "79" "complexity" "Arias de Reyna" 3^k complexity preprint Altman 2026
"Altman" "Arias de Reyna" integer complexity preprint forthcoming substantial polynomials 2026
"Harry Altman" stability integer complexity seminar slides 2025 2026 q3
"Juan Arias de Reyna" complejidad de los números naturales charla congreso 2026 Altman
"integer complexity" "drop patterns" Altman unbounded
"integer complexity" "stabilization length" unbounded question 2
"integer complexity" "unstable numbers" unbounded drops savings arbitrary K(n)
"1150763" "integer complexity" 1377359
"integer complexity" "4721323" instability tripling drops
"integer complexity" 3641 107 stabilization 3n stable prime numbers
"integer complexity" "cheaper multiple" Campbell A380464
"integer complexity" "minimum" multiples "John M. Campbell" 2026 Fibonacci Quarterly
"integer complexity" "3n" unbounded difference less complexity multiplication by 3
"integer complexity" "A244743" "Arias" adjacent exact drops
"integer complexity" "unbounded drop" limsup consecutive adjacent differences A005245
"integer complexity" "3^k-1" defects lower bound digit sum ternary 3^n-1
"solid numbers" "integer complexity" summands optimal addition 6
"integer complexity" forced addition unique root decomposition 353942783 "Fuller"
"integer complexity" "factorizations" 230 lcm Altman divisors 4838
"integer complexity" "stable primes" unstable prime triple savings
"integer complexity" prime numbers "unstable" defect first multiplication by 3
"integer complexity" "A189124" primes exceptions increment-only
"arithmetical self-similar compact sets" uniqueness complexity Altman 73
"integer complexity" "successor" multiplication increment stable H K complexity Altman
"integer complexity" "Arias de Reyna" 73 79 compact sets 2026 results
"complejidad de los números naturales" "estabilidad" Altman sucesión conjeturas Sevilla
"сложность натуральных чисел" Альтман дефект троек сложность 3n
"kompleksitāte" integer complexity matemātika Iraids Riga defect
site:github.com "low-defect" "integer complexity" Altman 2026 -Polik9000
site:github.com "integer complexity" "stability" Altman -Polik9000
site:mathoverflow.net "integer complexity" Altman stabilization unbounded
site:deepblue.lib.umich.edu "integer complexity" Altman stability
site:idus.us.es "integer complexity" Arias de Reyna stability
"integer complexity" PhD thesis dissertation defect Altman stability 2025 2026
site:mathdb.com "integer complexity" unbounded drop
site:hexagonmath.org "integer complexity" stability 3
site:zenodo.org "integer complexity" 2026 stable proof Altman integer complexity
site:erdosproblems.com "integer complexity" Mahler Popken
site:aixiv.online "integer complexity" unbounded 3n AI
site:openreview.net "integer complexity" stabilization Altman proof algorithm 2026
"integer complexity" "drop pattern" stabilization K(n) defect
"integer complexity" "The Complexity of q3" Arias de Reyna Altman
"integer complexity" "stable complexity" 2026 powers of 3
"integer complexity" increment prime solid mandatory summands 73(3^k+1)+6
"integer complexity" adjacent differences unbounded limsup C(n-1) conjecture
"integer complexity" tripling unbounded savings K(n) 2026
```

## 6. Reprodukovatelná kontrola malých příkladů

Tento přímý program jsem spustil v Pythonu. Počítá všechny součty do poloviny a všechny netriviální součiny do odmocniny. Symetrie vynechává jen opačné pořadí operandů. Každý optimální výraz pro $n>1$ má jednu z těchto operací v kořeni s optimálními potomky. Závislost na [A18], větě 9, vstupuje až při dokazování nekonečného ocasu v reportu.

```python
from math import isqrt
c = [0, 1]
for n in range(2, 32770):
    v = min(c[i] + c[n-i] for i in range(1, n//2 + 1))
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            v = min(v, c[d] + c[n//d])
    c.append(v)
for x in (2, 5, 10, 23, 46, 115, 230, 107, 321, 3641, 10923,
          32769, 683, 2049, 512, 513):
    print(x, c[x])
assert 3**9 * 107**3 < 3641**3
assert 3**4 * 107**3 < 683**3
assert 3 * 107**3 < 230**3
assert all(all(x % d for d in range(2, isqrt(x)+1)) for x in (107, 683))
```

Výstup po úspěšném ukončení má ve sloupcích $n$ a $C(n)$.

```text
2 2
5 5
10 7
23 11
46 12
115 15
230 17
107 16
321 18
3641 26
10923 29
32769 31
683 22
2049 23
512 18
513 18
```

Samostatně jsem z 60 řádků prime-prefix.csv načetl sloupec drops jako řetězec se zachováním počátečních nul. Po omezení na kladné hits jsem dostal 29 různých prefixů pro prvočísla, 27 pro složená a sjednocení o velikosti 30. Pouze u složených se objevil 04, výlučně u prvočísel 0011, 012 a 2001. To je kontrola agregace, bez opakování původního běhu do 400 milionů.

Limitujícími místy pro úsudek o prioritě zůstávají obsah [Q], plný text [CAM], možnost novějších neindexovaných výsledků a neúplnost citačních databází. Nebyl osloven žádný autor, databáze nebyly editovány a mimo požadovanou větev a PR nic nebylo zveřejněno.
