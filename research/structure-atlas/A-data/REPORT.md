# EXP-0010 · Atlas celočíselné složitosti

20. prosince 2026 · [Reprodukce](README.md) · [Manifest](MANIFEST.json) · [Pokrytí](COVERAGE.md) · [Matematika a schéma](SCHEMA.md) · [Prameny](SOURCES.md)

## Co lze z dat vyčíst

Pro **každé číslo od 1 do 1 000 000** vznikl ověřený řádek SQLite a úplná
množina optimálních kořenů. Celkem jde o **4 275 220 rozkladů**. Do
**400 000 000** jsme znovu spočítali ceny a čtyři příznaky. Na této širší
oblasti lze na vyžádání z cen vypsat konkrétní rozklady. Hromadně jsou
uloženy jen příznaky a agregáty vedle samotných cen.

[Řídký index](sparse.csv) obsahuje 739 různých čísel nad jedničkou.
Přesná cena je doložena u 672 z nich. Ve 324 případech ji potvrdila i široká
tabulka. **Dalších 348 čísel má $n>400\,000\,000$ a doloženou přesnou cenu.** U zbývajících
67 hodnot jsou doloženy jen meze. U nich zůstává pole `c_exact` prázdné.

**Status všech nových konečných výpočtů je `COMPUTATIONALLY VERIFIED`.**
Doklady jednotlivých případů zůstávají dohledatelné i tam, kde se liší
historický a místní stav. Následující postup neuděluje žádné nové položce
status `FORMALLY VERIFIED`. Ze souhrnných četností nevyvozujeme obecnou větu.

Například pro 10 jsou optimální $2\cdot5$ a $1+9$. Kanonický strom vybere
součin, takže by při studiu pouhých reprezentantů zanikla možnost součtu.
U 11 je druhý těsný součet $2+9$ mimo práh pro přísné zlepšení.
V úplné milionové tabulce dovoluje **180 049 čísel oba typy kořene**.
Přesně **366 513** čísel umožňuje optimální $+1$, z nich u **162 944**
je tento kořen povinný. Tato čísla počítají hodnoty $n$, ne stromy.

### Kontrolní statistiky

| Horní mez | Jen součet | Jen součin | Obojí | Těsné součty | Těsné součiny | Pokles při násobení třemi |
|---:|---:|---:|---:|---:|---:|---:|
| 10 000 | 2 055 | 6 329 | 1 615 | 4 129 | 29 910 | 62 |
| 100 000 | 19 364 | 63 416 | 17 219 | 41 017 | 349 314 | 810 |
| 1 000 000 | 186 464 | 633 486 | 180 049 | 411 198 | 3 864 022 | 9 802 |
| 10 000 000 | 1 826 055 | 6 333 611 | 1 840 333 | 4 118 167 | 41 382 588 | 114 322 |
| 100 000 000 | 18 033 632 | 63 274 509 | 18 691 858 | 41 318 575 | 433 193 442 | 1 295 404 |
| 400 000 000 | 71 744 768 | 252 984 042 | 75 271 189 | 165 552 810 | 1 769 233 715 | 5 489 673 |

K prvním třem kategoriím se přičítá jeden list. Každý pár je neuspořádaný,
operace se rozlišují. Poslední sloupec počítá $n\ge1$ s $3n\le N$ a
$C(3n)<C(n)+3$. Zahrnuje $n=1$. Ani rovnost pro jedno násobení třemi
nepotvrzuje stabilitu pro všechny mocniny tří.

## Proč lze věřit rozsahu

Cenou stromu je počet výskytů listu 1. K dispozici jsou pouze dvě binární operace
$+$ a $\times$. Žádné bezplatné sdílení podvýrazů. Platí $C(1)=1$ a pro $n\ge2$

$$
 C(n)=\min\left\{
 \min_{1\le a\le\lfloor n/2\rfloor}\big(C(a)+C(n-a)\big),
 \min_{\substack{ab=n\\2\le a\le b}}\big(C(a)+C(b)\big)
 \right\}.
$$

Prázdné minimum je $+\infty$. Optimální děti jsou nutné díky možnosti náhrady
levnějším podstromem. Rekurence klesá v hodnotě, po odstranění násobení jedničkou.
Selfridgeova mez $n^3\le3^{C(n)}$ je předchozí `FORMALLY VERIFIED` výsledek
R-0008. Z ní a součinu $j$ kopií $1+1+1$ dostaneme přesně $C(3^j)=3j$
pro $j\ge1$ (`PROVEN`). V nule dává mocnina jedničku a její cena je 1.

- **Ceny.** Beze změn použit [původní C program](../../../algorithms/c/complexity_table.c).
  Rozesílá násobky dopředu. Při hledání přísného zlepšení smí použít mocninu
  $3^{\mathrm{best}-1}$. Pythonový `optimal_expression` dokládá jednu volbu.
- **Úplné seznamy.** Pro rovnost je podmínka $(a(n-a))^3\le3^{C(n)}$.
  Bereme všechny vyhovující součty a všechny dělitele z úplného rozkladu.
  Pozor na rozdíl cenového prahu u 11. U 10 by chybný práh tento konkrétní
  test ještě prošel. [Schéma](SCHEMA.md) dokládá monotonicitu, limity typů,
  úplnost, zacházení se stejnými rameny i význam kanonické volby.
- **Nezávislá kontrola rozkladů.** Druhý průchod používá přímou enumeraci
  násobků a širší součtovou oblast. Vylučuje levnější kořen, vyžaduje svědka,
  spočítá všechny rovnosti a porovná jejich počet s velikostí množiny platných
  uložených párů. Každý pár je zkontrolován zvlášť. Neprunovaný DP souhlasí
  pro všech 10 000 prvních cen i množin kořenů. Pro velkou tabulku používá
  obdobnou nezávislou enumeraci `compact.c` bez SQLite.
- **Výrazy.** Každý odkaz a cena v databázi byly zkontrolovány. Rekurzivní
  rozvinutí je správné indukcí podle hodnoty. U milionu bylo navíc **10 129**
  různých výrazů rozbaleno do textu a ověřeno parserem a samostatným zásobníkovým
  vyhodnocením. Jsou to první desetitisícovka, 128 vzorků se seedem 20261220
  a koncový bod po odstranění duplicit. V archivu se rozvinou všechny položky.
- **Mutace.** Regrese zahrnují vynechání kořene, chybnou cenu nebo cenu dítěte,
  neplatný součin, duplicitu, chybný reprezentant, neúplné faktory, neplatný
  zápis, neshodu se statusem, chyby vazeb i záměnu NULL za rozhodnutou hodnotu.
  Při prvním testu úbytku všech kořenů chybu zachytil už cizí klíč. Zkouška nyní
  zachová platný doslovný výraz, takže zvlášť prověřuje i požadavek na kořeny.

### Vnější kontroly

1. Oba piloty mají identické ceny i celý obraz SQLite. Všechny tři široké
   tabulky se shodují s milionovou vrstvou na **každé** společné ceně a všech
   čtyřech příznacích. Rozsah byl rozšířen až po měření výkonu na menších
   kopiích. U 400 milionů už je na dvojici polí třeba přibližně 800 MB.
2. Srovnání s [OEIS a publikacemi](SOURCES.md) dalo shodu 1 318/1 318 z OEIS
   a 39/39 z tabulky 3 Iraidsova týmu. Tabulku do $10^{12}$ jsme nezískali.
   Pro $2^a3^b$ se vešlo do širokého rozsahu 280 případů Altmanovy věty.
   Pro $2^j+1$, $1\le j\le28$, byla cena $2j+1$ s výjimkami $j=3,9$, kde
   byla $2j$. Jde o výsledek pro uvedený interval.
3. Přesná celočíselná podmínka $3^{C(n)-1}<n^3$ vybrala v nejširší tabulce
   **420** hodnot. Generátor sedmi rodin Altmanovy a Zelinského věty 1.6
   odstraní duplicity, otestuje členství a cenu každé předpovědi. Rovnost
   počtů pak vyloučí další prvky. Odpovídající počty při $10^7$ a $10^8$
   jsou 302 a 368. Tato klasifikace se při výpočtu cen nepoužila.
4. **R-0101.** `controls.py` generuje prvočísla segmentovaným sítem. Do $P$
   stačí prvočísla do $\lfloor\sqrt P\rfloor$, protože každé složené číslo
   má takový dělitel. V bloku začínajícím v $L$ se pro $p$ škrtá od
   $\max(p^2,p\lceil L/p\rceil)$, takže zůstávají právě prvočísla.
   Mezi 19 003 808 prvočísly do $P=353\,942\,783$ včetně poprvé při $P$
   neplatí $C(p)=1+C(p-1)$. Na všech menších prvočíslech se kontrolovala
   rovnost přímo z cen i příznak $+1$. Obě sousední ceny jsou 63.
   Jediný optimální kořen $P$ je $6+353\,942\,777$ se součtem cen $5+58$.
   Předchůdce má pět aditivních a tři multiplikativní kořeny.
   [Tři dotazy a celé výrazy](wide-sample.jsonl) jsou lokální výpočet.
   Jde o reprodukci známého případu. Původní R-0101 kontroloval obě hodnoty,
   ověření minimality je zvláštní konečný výpočet atlasu.

## Inventura historických údajů

Zdroje jsou svázány s [konkrétními revizemi](SOURCES.md). Pro výpočet byly
z GitHubu získány potřebné soubory včetně celé sady testů. Při kontrole
vygenerovaných vstupů do Leanu se využily také identifikátory objektů Git.
Kontrola stromu hlavní větve zahrnula katalogy JSONL, jednotlivé JSON,
archivy, manifesty, testovací korpus a protokoly. Samostatnou souvislou
tabulku CSV nebo veřejné vydání binárních tabulek jsme v úvodním snímku
nenašli. Soubory s cílovým číslem nebo údajem `exact` samy o sobě nestačí.

| Zdroj | Původní tvrzení a místní kontrola |
|---|---|
| EXP-0001 a `certificates/m61` | Shoda tabulky do $4\cdot10^8$ včetně nultého bajtu s otiskem z README. Tři horní výrazy pro $M_{61}$ s cenami 127, 127, 150 ověřeny v `verify.py`, druhým vyhodnocením i proti serializaci termů. Cena 150 je platná slabší mez. Historické varianty heuristiky se nespouštěly. |
| EXP-0002 | 42 řádků $20\le k\le61$. Zkontrolovány pořadí, kandidát ceny, sloupec $A=C-2k$ i vztah k hornímu odhadu `ub_peel`. |
| EXP-0003 | Oba soubory po 60 hodnotách, $2\le k\le61$. Kontrola všech polí ceny obou variant Heova řešiče. Nová místní tabulka do $10^8$ má doložený původní otisk. Tehdejší porovnání dvou generátorů jsme neopakovali. |
| EXP-0003 a EXP-0004, $M_{61}$ | Starý doklad s tabulkou do $10^8$ má 1 121 887 záznamů, archiv gzip má historický SHA-256 `4f286d1546ce3d64c988a740dc8542e4a419822a2cd3033e4fd6d65746135752`. Verze se základem $C(1)=1$ má 3 068 111 záznamů a tělo `ba70b22d2272b1e469fb255cba154d8fe054819d68d2f311b302d970e82b9f59`. Zkontrolovány protokoly a vazba na EXP-0008. Tyto dva velké soubory nebyly znovu vyrobeny. Nové ověření stejného cíle používá menší doklad s 78 652 záznamy. |
| EXP-0005 | V dnešním stromu 39 vstupů. V permisivním režimu 35 odmítnutí a 4 přijetí. Znovu přijaty v2 i strict s pevnými parametry tři varianty $C(2097151)>43$ a slabé $C(3486784401)>1$. Poslední číslo je $3^{20}$, takže přesná cena ze symbolické rodiny je 60. Staré pokusy s chybnými faktory se do dat nedostanou. Samostatně uložené tabulky korpusu zahrnují i úmyslně neplatné vstupy. Dnešní soubor testů nelze ztotožnit s původním výběrem a jeho neuloženými velkými mutacemi. |
| EXP-0006, EXP-0007 | Vstupy K20, K30, K30F, K40, K40F odpovídají manifestům, číslům a nárokům. Obnoveno 522 generovaných souborů včetně starších textových a termových dat. V tomto běhu jejich Git blob ID souhlasily se stromem základní revize. `bindings.py` v celém checkoutu porovnává přímo SHA-256 obsahu. `fit_rows.json` popisuje model nákladů, `nanoda.json` konfiguraci. Historické logy dokládají rozsah dřívější formální kontroly. |
| EXP-0008 | Přečteno všech 15+15 řádků pro $40\le k\le69$, včetně čísel, kandidátů, cen druhého řešiče a horních výrazů. Osm výrazů z RP-0002 přesně odpovídá příloze. Pro 40–67 zkontrolovány uložené kladné i záporné protokoly obou kontrolorů a pole tělových otisků. Staré tělo bylo skutečně reprodukováno při 40 a 50. Ostatní původní velké proudy nároků nebyly znovu vygenerovány. Pro 68 a 69 samotný EXP-0008 neobsahuje dolní doklad. |
| EXP-0009, PR 13 | Zkontrolováno všech 11 samostatných horních JSON včetně serializace Lean, vazby na `rank`, `fermat` a `cover` a čtyři srovnávací staré běhy. Samostatná rekonstrukce faktorů a údajů `cole`. Přepočet části `fibonacci` souhlasí pro 3 130 kandidátů a 68 případů. Obě varianty konstrukce exponentů ověřeny na všech 135 uložených vzorcích včetně skutečných výrazů. Četnosti, modulární meze a agregáty velkého průzkumu v `structures.json` a `density.json` nejsou přehrány jako výpočet minim. |
| PR 14–20 | Přehled revizí a relevance v [pramenech](SOURCES.md). Import z PR 15 je omezen na 20 výrazů pro 20–39 z `early.json`. Každý se kontroluje proti cíli a samostatnému dolnímu dokladu. |

Historická označení v [history.jsonl](history.jsonl) jsou záměrně zachována.
Prvních 68 řádků jsou tvrzení pro $M_2,\ldots,M_{69}$, další řádky rozlišují
zdroj a druh dokladu. Označení `COMPUTATIONALLY VERIFIED` u samostatného
horního JSON platí jen pro nerovnost. Do archivu nepromítáme třetí stranou
zaslané texty z tabule. [witnesses.jsonl](witnesses.jsonl) drží
61 přímo auditovaných výrazů a 67 deterministických receptů.

### Co zůstává historickou formální kontrolou

Jde o evidenci na výchozím `main`. Žádný nový Lean build se nespouštěl.

- R-0003 a R-0008 uvádějí `FORMALLY VERIFIED` pro horní meze 127,
  Selfridgeovu nerovnost, pomocné věty a $C(1023)=22$. U příkladu 1023
  byl zde term převeden zpět na výraz a znovu zkontrolován.
- R-0009 a R-0011 uvádějí `FORMALLY VERIFIED` pro příslušné věty o korektnosti
  a dolní meze v jádře při $k=20,24$ a $k=20,30,40$. R-0012 přidává rychlou
  cestu 30 a 40. U K30F je podle zdroje slabší kontrola vazby na konkrétní cíl.
- R-0010 ověřuje dolní mez pro 61 pomocí `native_decide` s dodatečným axiomem.
  Zdroj ji vede jako `COMPUTATIONALLY VERIFIED`. Přepočet bajtů ani úspěšný
  Pythonový ověřovač nepřenáší formální status na novou verzi programu.

## Řídké přesné hodnoty a jejich důkazní původ

Požadavek B-6 z [pravidel projektu](../../../CLAUDE.md) aplikujeme na
prořezávané hledání. Z přístupných záznamů získáme předem daný cíl $n$ a cenu
$v$. Samotná shoda dvou řešičů se nepoužije k zápisu přesné hodnoty.

1. Příslušný horní výraz musí projít `certificates/verify.py`. Navíc ověřujeme
   skutečnou hodnotu a počet listů dvěma postupy. Odtud $C(n)\le v$.
2. Dolní certifikát musí při vnějším zadání $(n,v-1)$ dokázat $C(n)>v-1$.
   Čísla a cíle se porovnávají i mezi katalogy. Cenou je celé číslo.
3. V kopii se současně zvýší rozpočet v hlavičce, posledním nároku i vnějším
   zadání na $v$. Příslušné kontroly ji musejí odmítnout kvůli nevyřešenému
   rozkladu. Negativní test by sám o sobě korektnost ověřovače nedokázal.

### Jak funguje druhá kontrola dolní meze

Následující argument popisuje kontrolované invarianty
[programu Cover](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/certificates/lower/check_cover.py).
Jde o vysvětlení podmínek konečné kontroly, bez formální verifikace programu.

Pro každý počet listů $k=1,\ldots,144$ uvažujme množinu
$U_k=[1,f_k]\cap\mathbb N\ \cup\ R_k$. Explicitní řádek $R_k$ je sestupný
a má nejvýše 16 384 různých kladných členů. Je-li kratší, $f_k=0$,
jinak $f_k=\min R_k-1$. Program ověřuje počáteční $U_1=\{1\}$, neklesající
$f_k$ a uzavření vůči oběma operacím ze všech $U_i,U_{k-i}$.

- Při aspoň jednom členu z intervalu stačí kontrola jeho maxima a největšího
  členu druhého řádku, v obou orientacích. Součet i součin jsou rostoucí
  v kladných operandech. Prázdný interval se přeskočí.
- Dvojice explicitních prvků se kontrolují výčtem. V sestupně seřazených
  řádcích smí smyčka přestat pro danou operaci, jakmile je výsledek ve
  spodním intervalu. Vnější smyčka smí skončit pro obě operace, jestliže
  to už platí i s největším druhým prvkem.

Indukcí podle stromu leží každá hodnota s $k$ listy v $U_k$.
První možný výskyt v explicitních řádcích nebo spodních intervalech je tedy
dolní mez ceny. Chybí-li výskyt úplně, dostaneme mez 145. Nadbytečné prvky
mohou mez jen oslabit. Není zapotřebí předpokládat, že generátor vrátil přesně
největší dosažitelné hodnoty.

Následují nároky $C(m)>b$ ve striktně vzestupném pořadí podle $m$.
Pro každé rameno se bere maximum právě uvedené dolní meze a dřívějšího
ověřeného výsledku. Po kontrole prvočíselnosti a rozkladu $m$ musejí
všechny netriviální páry dělitelů dávat součet dolních mezí větší než $b$.
Totéž se kontroluje pro všechna $a\le m/2$ s $(a(m-a))^3\le3^b$.
Zbývající součty vylučuje Selfridge. Indukcí jsou tedy nároky platné.
Ověřuje se konec proudu, počet záznamů a přesná totožnost posledního nároku.
Při výpočtu číselných dolních mezí se výsledek zkoumaného případu nedosazuje
zpětně do jeho vlastních podproblémů.

### Co se skutečně přehrálo

| Typ | Počty a rozsah | Nová kontrola |
|---|---|---|
| `committed/v2+strict` | 4 binární archivy z `lean-cert/data/certs` pro 20, 24, 30, 40 | v2 a strict s jedinou základní cenou 1. |
| `legacy/v2+strict` | 4 regenerované doklady z PR 13 pro $p,q,M_{40},M_{50}$ | Oba ověřovače, navíc shoda počtu záznamů a otisku těla. |
| `rank/cover` s `archived=true` | 14 původních cílů z PR 13 | Znovu vyrobené tělo souhlasí s původním SHA-256 a počtem. Vlastní přehrání kontrolorem Cover. Původní běh `check_rank` je evidován historicky. |
| `rank/cover` s `archived=false` | 44 dalších cílů mezi $M_{20}$ a $M_{66}$ | Nová těla, stejná kontrola Cover, bez nároku na původní otisk této varianty. |

[Protokol](lower.jsonl) obsahuje 66 kontrol pro 58 různých cílů.
Kladné soubory měly celkem 1 274 378 vnitřních záznamů, včetně opakování
mezi doklady. [Inventář](proof-files.jsonl) zachycuje otisky 66 původních
a 66 pozměněných souborů po rozbalení.
Každá kladná kontrola má zamítnutou zápornou kopii. Používáme existující
generátory a oddělené, již dříve napsané ověřovače. Cover kontroluje dodané
řádky, nevyžaduje důvěru ve vyhledávací heuristiku a nespoléhá na správnost
vygenerovaného pořadí podle velikosti bez kontroly.

### Které důsledky používá archiv

- Přímé cíle jsou $M_k=2^k-1$ pro $20\le k\le69$, dvě prvočísla
  $p=193707721$, $q=761838257287$ a šest součinů Fermatových čísel.
  Menší $M_k$ pokrývá hustá tabulka. Pro $k=62,\ldots,69$ jsou ceny
  postupně $128,130,132,135,137,140,141,144$. Pro $M_{61}$ je to 127.
  R-0204 na původním `main` zůstává `CONJECTURE`. Zde jsou 68 a 69
  `COMPUTATIONALLY VERIFIED` díky nově přehrané evidenci z otevřeného PR 13.
- Maska $m$ označuje $F(m)=\prod_{i:\,\mathrm{bit}_i(m)=1}(2^{2^i}+1)$,
  **nikoli** $m$-té Fermatovo číslo. Pro masky 64 až 69 jsou přímé ceny
  $129,132,134,137,138,141$. Pro $1\le m<63$ je $63-m$ doplněk v šesti
  bitech. Teleskopický součin $F(m)F(63-m)=2^{64}-1$ má explicitní strom
  za $2\cdot63+6=132$ jedniček, což je přesně zkontrolované optimum.
  Oba podstromy tedy musejí být optimální. Pro samotné $m=63$ použijeme
  celý součin. Dostáváme $C(F(m))=2m+\operatorname{popcount}(m)$ pro
  $1\le m\le63$. Žádný závěr pro obecně velké masky z toho neplyne.
- U $M_{67}=pq$ vychází $C(p)+C(q)=58+84=142>140$. Obě prvočísla byla
  ověřena, takže jiný netriviální součin není. Při rozpočtu **140** je
  $(125(M_{67}-125))^3>3^{140}$. Pro všech 123 zbývajících možností
  $2\le a\le124$ dosahuje minimum součtů prokázaných dolních mezí 141.
  Je to minimum **dolních mezí**, bez tvrzení o dosažení ceny 141.
  Zůstává jediný optimální kořen $1+(M_{67}-1)$ a $C(M_{67}-1)=139$.
  Dokonce kdyby měl předchůdce optimální součet $a+b$ s $a\le b$, pak
  $(1+a)+b$ dává výraz ceny 140 a obě ramena mají hodnotu alespoň 2,
  což bylo právě vyloučeno. U předchůdce nepředstíráme výčet všech součinů.
  Databáze ukládá u částečných řádků pouze pozitivní doklady kořenů.
- Další přesné ceny se získají pouze u skutečných podstromů optimálních
  svědků. Náhrada levnějším stromem stejné hodnoty by zlevnila původní cíl.
  To neplatí pro podstromy pouhé horní meze. Stejná číselná hodnota se
  započítá jen jednou, doložené kořeny se sjednotí.
- U 67 receptů nad exponentem 69 se ověřuje pouze horní výraz a celočíselná
  dolní mez od Selfridge. Pro $M_{128}$ tak evidujeme $243\le C(M_{128})\le261$.
  Nebylo provedeno nové exaktní hledání pro tento cíl.

### Zjištěné nesrovnalosti a doporučené opravy

**Rozpor dvou ověřených cen pro stejné $n$ nebyl nalezen.** Nezaměňujeme změnu
kvality důkazů se změnou hodnoty. Při rozporu program odmítá publikovat vzájemně
neslučitelné řádky. Protokol původu a svědci se uchovávají zvlášť.

1. [Lemma 2](../../proof-exact-search.md) píše $C(1\cdot e)=1+C(e)$.
   Pro hodnotu čísla ve skutečnosti platí $C(1\cdot e)=C(e)$. O jednu vyšší
   je cena konkrétního stromu s tímto kořenem a optimálními dětmi. Kořen
   lze odstranit. Rekurence i implementace zůstávají platné.
2. R-0001 a poznámka u lemmatu 1 ještě označují formalizaci za budoucí práci.
   Je vhodné odkázat na přesný celočíselný výrok R-0008. R-0204 obsahuje starou
   poznámku o nedoloženém R-0201. Dolní doklady 40–54 byly doplněny. O případném
   převzetí statusu 68 a 69 rozhodovat až po oponentuře PR 13.
3. V [seznamu otázek](../../../RESEARCH_QUESTIONS.md) je vhodné navázat RQ-1
   a RQ-4 na R-0007 a RQ-8 na EXP-0005. U RQ-2 má údaj o odeslání RP-0002
   pozdější opravu v [deníku z 15. 12.](../../../RESEARCH_LOG.md).
4. Pozorování 2 Iraidsova týmu je při $j=0$ v tištěném rozsahu `REFUTED`,
   protože $C(1)=1$ a pravá strana je 0. Správný počátek obecné H-0003
   je $j=1$. Případy $1\le j\le6$ jsou doloženy výpočtem, obecný výrok
   zůstává `CONJECTURE`. V intervalu $40\le k\le69$ vychází rovnost s mezí
   $2k+\lfloor\log_2 k\rfloor+\operatorname{popcount}(k)-3$ právě pro
   $64\le k\le69$. To je konečná kontrola R-0207.

`RESULTS.md`, otázky, hypotézy i rukopis zůstaly beze změn.
[Pokrytí](COVERAGE.md) uvádí rozpočet, časování, velikosti a hranice přenosu.

## Závěrečná kontrola vydání

Lokálně prošlo **249 testů** včetně nových regresí a všech původních modulů
pod `tests/`. Jediné varování pochází z rozhraní pytest v doplňku AnyIO.
`certificates/verify.py` přijal všechny tři certifikáty v hlavním adresáři.
Druhé sestavení katalogu i souboru svědků z původních vstupů vyšlo bajtově
shodně. `release.py` porovnal všech 22 datových souborů z devíti sestavení.
Uložené binární mezivýsledky jsou určeny k obnově podle [návodu](README.md).
Dlouhé automatické úlohy včetně Leanu nebyly součástí tohoto běhu.
