# Co jsem skutečně přepočítal

Vstup `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Výpočty ve vlastním adresáři jsou reprodukovatelné podle README. Odděluji nový algoritmus, spuštění původního programu a kontrolu omezeného vzorku. Žádné rozhodnutí o ostré hranici v nových kontrolách pokrytí nestojí na plovoucí čárce.

## Čtyři miliardy

Pro R-0303 (RESULTS.md 55) jsem opravdu vygeneroval **celý** soubor. Vlastní `table.cpp` nebere tabulku na vstupu. V pásmu $[L,H)$ s $H\le2L$ jsou všechny netriviální činitele pod $L$. Napřed tak projdu všechny součiny sítem. Pak procházím čísla vzestupně a použiji i $1+(x-1)$. Jestliže existuje součet levnější než prozatímní $u$, menší **cena** $i$ splňuje $2i\le u-1$ a $x\le E(i)+E(u-1-i)$ pro Selfridgeovo maximum. Proto stačí probrat hodnoty menšího sčítance do $E(i_{\max})$. Pole suffixových maxim vylučuje předpoklad o monotónnosti tohoto součtu. Všechny potřebné ceny jsou už konečné. Až do 20 000 jsem pro každé číslo navíc bez ořezávání prošel všechny součty i dělitele. Žádný rozdíl.

Výstup má 4 000 000 001 bajtů včetně nulového indexu. SHA-256 je `3e0f0db5b2445b1fcbb583f04d367bf02a378c47ab745464f1b711fa78c37284`, shoda s R-0303. To nevypovídá o libovolném souboru stejného názvu na jiném počítači. Žádná kopie velkých dat není součástí PR.

Vlastní `scan.cpp` dává `scan.txt`. Testy valuace a pozorovaného $K$ používají přesný práh $x^6\le3^p$. U prvního záznamu každého prefixu je minimalita globální, neboť při menším $n$ leží **všechny** pozice stejného prefixu také v tabulce.

* $J(n)=\lfloor\log_3(4\cdot10^9/n)\rfloor$. Při $n>1$ jsem našel 65 182 821 čísel s poklesem viditelným do $J$. Dále 27 178 088 terminálních násobků tří kromě 3. V obou skupinách žádný rozpor s konečným testem R-0321. Z prvního testu nelze odvodit horní mez pro skutečné $K$.
* Pro $3\nmid n$ a horizont 1 vychází v dyadických blocích 14 a 29 přesně 416/10 923 a 22 198 864/357 913 941. U dalších horizontů je poslední blok případně neúplný. Podíl ve stejně vymezeném bloku se nesmí směšovat s kumulativním podílem ani s přirozenou hustotou.
* Nejdelší viditelná řada má délku 22 od 169 866 667. Pro $m=1,\ldots,72$ ukládám první $n$ ceny $m$, poslední je 3 743 197 919. Všech 36 vůdců $n>1$ s defektem pod 1 do čtyř miliard je vypsáno. Nejde o konečnost této množiny bez omezení velikosti.
* První kladný pokles v kroku 1 až 8 a jakýkoli kladný pokles v daném kroku mají stejná minima 1, 3019, 1787, 10929, 3643, 38249, 249779, 217697. Po důkazu konců níže jsou to i minima $K=i$. Každé $K=i>0$ vyžaduje pokles v $i$. První přímé poklesy velikosti aspoň 1 až 5 jsou u 1, 683, 166571, 4721323, 536522243. Poslední dva údaje samy neprokazují minima celkového $\Delta$.

## Dvě nezávislé konstrukce pokrytí vůdců

Vstupem je Altman 2015, věta 4.10 a klasifikace malého defektu (viz ORIGINALITY). Využívám zaručenou **efektivní** reprezentaci, tedy cenu přesně $c+3\sum e_i$ při dosazení $3^{e_i}$. Koeficienty ukládám v pořadí podmnožin proměnných. Výchozí vůdce stačí podle klasifikace hledat do 512 pro použitá $\alpha$. U nekonečné rodiny $3^j+1$ kontroluji uříznutí nerovností $513^{300}<3\cdot512^{300}$ a monotónností poměru $(x+1)/x$. Množina $T_\alpha$ má omezení $n/(n-1)>3^{(1-\alpha)/3}$ a test terminálnosti a těsných součtů se solidním menším členem. Pro konstantní násobky z $T_\alpha$ beru přesnou tabulkovou cenu. V kroku připojení $fx+b$ platí $b<2\cdot3^{k\alpha/3}$. Zachovávám i případy s vnějším faktorem z první úrovně. Na druhé úrovni jsou součiny dvou a tří konstant, výše se násobí úrovně $i,j\ge2$ s $i+j=k+1$. Všechny vyřazovací testy níže zachovají aspoň jednu efektivní reprezentaci každého potřebného vůdce. Nahrazení páru levnějším se stejným polynomem nemůže poškodit optimální výraz.

1. `sharp.py` používá $\alpha=99/100$. Vstupní počty jsou 20 a 71. Základní test vyřadí jen dvojice s $c-3\log_3 f(\mathbf1)\ge k\alpha$. Je korektní, neboť podíl $f(\mathbf x)/\prod x_i$ je po složkách nerostoucí pro $x_i\ge1$. Pro $k=2,3,4$ dostávám 628, 31 876 a 1 431 658 dvojic. Pořadí proměnných nerozpoznávám až na permutaci, počty se proto nemusí shodovat s T0059.
2. `cover.py` používá $\alpha=19/20$. Výchozí počty jsou 16 a 19. Pro $k=2,3,4,5$ dostávám 250, 3990, 89 873 a **3 016 096** dvojic. Vynechat samostatný součin s faktorem 3 je bezpečné, neboť při efektivnosti by výsledek nebyl vůdcem. Konstantu 3 uvnitř $fx+b$ přitom ponechávám. U konstant v tabulce odmítnu také nesprávnou cenu a případy, které nejsou vůdci.

Druhá konstrukce navíc větví. Je-li $c-3\log_3 a_{\rm top}\ge k\alpha$, nerovnost je ostrá, protože $k\alpha$ je zde necelé racionální číslo a $a_{\rm top}$ celé. Vezmu množinu $L$ proměnných, jejichž vypuštění z nejvyššího monomu vede na nenulový monom. Program **ověří**, že každý vlastní monom vynechává některou proměnnou $L$. Po nastavení všech exponentů v $L$ na $z$ a ostatních na 0 tedy defekt ceny konverguje k uvedené horní hodnotě. Až mez dosáhne $k\alpha$, odpadá celý zbývající kvadrant. Do té doby zkouším všechna dosazení jednoho člena $L$ exponentem $z$ a rekurzi s přičtením $3z$. Pokryji tak každou možnost podle nejmenšího exponentu v $L$. Překryvy nevadí.

## Ostré konstanty a nový rozsah

Pro $w=\sum s_3(a_I)$ platí $s_3(f(3^{\mathbf e}))\le w$. Uzel s cenou $c$ tak dává horní mez $\log_2w-c+3\log_3 f(\mathbf1)$. Za $\log_2 w$ dosadím horní dyadickou aproximaci $\operatorname{bitlength}(w^{256}-1)/256$. Nerovnost s cílovou konstantou po umocnění porovnává celá čísla. Neúspěšný odhad spustí disjunktní větvení $x=1$ nebo $x\leftarrow3x,\ c\leftarrow c+3$. Žádný nevyřešený list. Číslo mimo vůdce se redukuje odstraňováním těsných trojek beze změny defektu i ciferného součtu. Jedničku lze ověřit přímo.

| Rozsah defektu | $k$ | Počet uzlů | $N_k$ | $C(N_k)$ | $s_3(N_k)$ |
|---|---|---|---|---|---|
| $<1{,}98$ | 2 | 654 | 32768 | 30 | 16 |
| $<2{,}97$ | 3 | 39 964 | 1934950400 | 61 | 32 |
| $<3{,}96$ | 4 | 2 060 200 | 6746754873363660800 | 122 | 64 |
| $<4{,}75$ | 5 | 3 333 994 | 82024788684617382726280562119678361600 | 243 | 128 |

V každém řádku je přesné maximum $\log_2s_3-\delta$ rovno $c_k=k+2-C(N_k)+3\log_3 N_k$. Výraz v R-0406 dává **nejprve jen horní cenu**. Už s ní je defekt pod danou mezí. Horní odhad na maximum vyloučí levnější cenu, tedy vynutí rovnost. Platí také pro $3^jN_k$. Neprokazuji tím jednoznačnost extremálních rodin. Poslední řádek je vlastní počítačem podpořené rozšíření. `extra.py` používá pro vyřazení při dělení uzlů dokonce slabší hranici 4,95, ale vstupní pokrytí je úplné jen do 4,75. Jelikož $\delta(N_5)<43e<4{,}75$, dává i přesné maximum pro rozsah T0022. Platí $c_5=2{,}3918851560508589910415248751820989553186\ldots$. Od limity R-0406 se liší až asi o $1{,}85\cdot10^{-38}$. Z žádného tohoto testu neplyne H-0010 pro neomezený defekt.


## Nekonečné konce a minimalita

Pro důkaz $C_*(n)\ge v$ by protipříklad poskytl v **prvním** minimu vůdce $m=3^j n$ s $\delta(m)\le v-1-3\log_3 n$. Předem vyjmu faktory 3 a odpovídající cenu. Na jádru nedělitelném třemi platí argument i pro $j=0$. Využívám ho, jen když je pravá strana pod hranicí pokrytí. Zvlášť ověřím všechny dostupné posuny tabulkou, kde stačí poslední díky monotónnosti $L_j$.

Zbytek řeší `tails.py` bez importu původních algoritmů 7 a 8. Při $u=\nu_3(f(0))$ buď zbývá exponent nejvýše $u$, který lze dosadit a pokračovat s menším počtem proměnných, nebo je valuace hodnoty přesně $u$. Ve druhém případě hodnotu shora omezuje $3^u\max n$ a průchod v každé další souřadnici lze ukončit, jakmile i s ostatními argumenty 1 toto maximum překročím. Každá souřadnice se v polynomu vyskytuje. Testuji cenu v každém relevantním listu. Tak je zahrnut i libovolně vzdálený první výskyt levnější ceny.

Výsledek `tails5.txt` má 720 735 normalizovaných cílů, 19 520 485 rekurzivních uzlů visit, 52 556 listů mimo tabulku s násobnostmi a 240 zásahů cílů. Ani jeden levnější. Pevné testy pro $\Delta$ kontrolují všechna jádra pod uvedenými hranicemi, neboť $\Delta(3n)\le\Delta(n)$.

| Co je doloženo | Závěr |
|---|---|
| 34 nalezených minim prefixů s posledním kladným krokem, $K,\Delta$ v zápisu vzoru do 4 | 30 přesných minim celých vzorů, z toho 27 z 31 položek T0018 a tři jednoprvkové. Úplný seznam v tails5.txt. Z 69 formálních možností zápisu s těmito mezemi chybí u 35 i svědek prefixu v tabulce. |
| Pouze prefix | 12 u 1 081 079, 22 u 95 661 719, 31 u 142 990 559, 111 u 21 336 179. Číslo v poli ceny výstupu PREFIX je pozorované minimum. Není dokázáno $C_*$ ani přesné $w$. |
| $\Delta=2,3$ | První výskyty 683 a 166 571. U 590 399 je $\Delta=3$. |
| $\Delta=4$ | Minimu zůstává uzavřený interval [1 081 079, 4 721 323]. Horní konec má přesný vzor 4. |
| $K=8$ | Minimum je 217 697, cena 40, stabilní cena 39, jediný pokles velikosti 1. |

U R-0312 samotná tabulka vylučuje pro $h\ge9$ jen první pokles s $3^h n\le4\cdot10^9$. Z 203 221 kandidátů v závorce má 7132 první pokles dříve, 194 250 dalších jsem certifikoval jako stabilní přidanými cíli (`horizon.txt` a `tails5.txt`). **Zbývá 1839** mimo dosah tohoto přímého testu. Nejde o nalezené protipříklady.

Pro R-0344 provádí `valuation.py` ještě odlišný test polynomů při $\delta<43e$. Je-li valuace všech proměnných koeficientů nad valuací $u$ konstanty, je valuace daná. Pro $u>0$ pak stačí v minimu defektu ověřit $3^{2c-u-2}\ge f(\mathbf1)^6$, nebo vyloučit efektivní reprezentaci vůdce. K tomu jsou použity jen konkrétní horní výrazy pro $m$ nebo $m/3$, včetně tří identit zapsaných v kódu. Jinak dělím obor exponentů jako u `sharp.py`. Výrok se týká nestabilního $n\ne1$, pro ně je $m=3^{K(n)}n>3$ a $K(n)\le u$. V 10 836 658 uzlech zůstalo 0 nevyřešených případů. Omezení hloubky by vyvolalo neúspěch testu při otevřeném listu. Tím je tento malý rozsah potvrzen i přes globální vyvrácení H-0008.

## Co ověřuje původní software

* T0015 `build.py` 1–31, 173–230. R1 a D1 potřebují skutečný levnější výraz stejného polynomu až na permutaci, R2 přesnou cenu nebo doloženou horní cenu, R3 monotónnost defektu. R4 a R5 vyžadují po vyjmutí trojky platnou cenu sníženou o 3. Pouhá dělitelnost koeficientů by nestačila. R5 posouvá exponent o jednu a vyloučený případ nula nemůže reprezentovat efektivního vůdce. D2 běží směrem k obecnější reprezentaci a po specializaci klesá stupeň. V argumentech pro zachování pokrytí jsem nenašel záměnu existence optimální reprezentace za zachování všech reprezentací.
* Původní `check_cert.py` znovu přijal sedm vybraných certifikátů s přepočtem do 34 a zamítl čtyři poškozené. Certifikát 249779 jsem z tohoto běhu vynechal. Závěr pro něj potvrzuje nezávislé pokrytí. Původním generátorem jsem navíc sestavil úrovně až do 44 a pro několik úrovní předal samotné koeficienty vlastnímu algoritmu. Např. $S_{43}$ má 129 294 dvojic a kanonický otisk `569376ad6354da3a1347b04b7fc47ea639e2170e22fc1e06e9cf168230804ab8`. V `tails43.txt` se při vylučování $\Delta\ge4$ pod 1 081 079 ještě neuzavře 590 399. Úroveň 44 má 179 701 dvojic a plný otisk z levels.txt je totožný s EXP-0016 delta4_S44.log. Nezávislý průchod v tails44.txt má 2 126 113 uzlů a vyloučí levnější konce již u všech dotčených čísel včetně 590 399. Přesná minima i čtyři zbývající prefixy se shodují s odlišným pokrytím v tails5.txt.
* T0020 vytváří jiné nadpokrytí a hledá substituce v součtu monomů. Po vytvoření úrovně 34 (42 653) prošlo v `test_solver.py` 1680 porovnání s hrubou silou včetně 960 řešení. V `test_cert.py` na 300 cílech s osivem 20261226 bylo 166 přijetí pro pozorovanou cenu a 134 nerozhodnutých, po zvýšení o jedna 93 zamítnutí a 207 nerozhodnutých. Žádné falešné přijetí zvýšené ceny. Nejde o obecný důkaz bezchybnosti programu.
* T0056 README 58–90. Ve zdrojovém řešiči se větví podle nejnižších exponentů, pevné rozdíly umožní sečíst nebo zrušit členy. Vyloučení reálné proveditelnosti lineárních podmínek postačuje i pro celá čísla, obrácený směr by byl chybný. V původním běhu na 8280 dvojicích $S_{34}$ bylo 258 265 a 204 403 uzlů ve dvou režimech. Při $J=0$ deset rodin s nulovou rezervou, při $J\ge1$ žádná. Kontrola s `--brute 7` je konečná kontrola řešiče.
* Vlastní `two.py` dodal témuž řešiči jiné pokrytí do 3,80 a pro **každou vrácenou rodinu** ověřil dosazením koeficientů nulovou rezervu a tvar indexů, bez vzorkování. Na 30 559 dvojicích zbylo 40 a 21 rodin po 1 014 350 a 2 201 563 uzlech. I nadbytečné rodiny pro $J>0$ vyžadují mezeru 2, nebo $\ell_1=3$ a mezeru 1 či 4. V těchto případech má už hlava cenu nejvýše $3\ell+3$, takže při této ceně posunutý výraz nemůže dát přísné zlevnění. Doklad je nezávislý na prořezávání T0015, ale sdílí část programu `expsolve`. Nejde o důkaz v Leanu.

## Výrazy, hypotézy a vyhledávací testy

Vlastní `examples.py` znovu vyhodnotil hodnotu i cenu 21 výrazů z `certificates/atlas2` a odmítl 63 změn. Dále kontroluje prvočíselný certifikát H-0011, svědky H-0012/13 a rozsah H-0015 do čtyř miliard. `primes.cpp` používá po rychlém vyloučení složenosti Lucasovu posloupnost pro známý rozklad velké části $a_m+1$. Neúspěšný Fermatův test vylučuje prvočíslo, průchod jím sám o sobě nic nedokazuje. `records.py` ověřil 93 výrazů v EXP-0014, 16 v EXP-0017 a čtyři v EXP-0020. V EXP-0018 má soubor 448 členů a 896 pokusů, v EXP-0020 ve skupinách R1/R2 117 členů a 335 pokusů. U negativních výsledků jsem kontroloval rozsah záznamů, nedokazuji neexistenci levnějších výrazů. Totéž platí pro původní test T0017 s 2 279 679 kandidáty a maximem 2,3919 při horní ceně. Problém příznaku stability v T0052 rozebírá COUNTEREXAMPLES, příslušný test používá 300. mocniny.

Původní programy jsem navíc spustil na vlastní tabulce pro T0011, T0014, T0021, T0033, T0041, T0047, T0050 (boční režim), T0052, T0053, část T0054 a EXP-0021. V T0014 se shoduje všech 1300 hodnot $R^*$ i 20 testů AZ, v 9600 dvojicích je 1118 pozorovaných překročení hranice. V testu malých $c$ vychází 10 696 způsobilých hlav, 20 447 dvojic a 0 překročení **při pozorované** stabilní ceně. Tím se proti skutečné stabilní ceně práh může zvýšit. T0021 má znovu 104 zásahů a žádný s uvedenou mezerou a kladnou rezervou. Výstupy T0033 a EXP-0021 jsou bajtově shodné s předlohami. U ostatních protokolů s časy porovnávám matematické počty. Výstupy programů nijak nedokládají chronologickou nezávislost předregistrací.


Dodatečný test původního T0054 pro $\ell=8,\dots,15$ znovu našel 176 porušení v bočním režimu a přijal všech 176 v původním parseru. Argument o nemožnosti libovolné budoucí konstrukce z těchto dat neplyne. `extend.cpp` navíc přepočítá potřebné pokračování tabulky pro H-0006, viz závěr COUNTEREXAMPLES.

U testu prvočísel je pro každý prvočíselný dělitel $p$ kandidáta $a_m$ diskriminant nenulový a oba kořeny příslušného kvadratického polynomu jsou nenulové. Řád jejich poměru dělí $p-1$ nebo $p+1$ podle rozkladu. Z testů $U_{a_m+1}=0$ a $\gcd(a_m,U_{(a_m+1)/3})=1$ plyne, že řád je násobkem $3^{3m-1}$, tedy $p\ge3^{3m-1}-1>\sqrt{a_m}$. Tím je průkaznost kladného testu nezávislá na původním seznamu.

## Samostatný pokus vyvrátit (N) i při menších mezerách

`chains.py` prochází všechna uspořádaná rozdělení indexů včetně možnosti prázdného zbytku. Pro daný předchozí člen $D$ a skupinu $R$ leží následující člen mezi 1 a $U$ krát součin zbývajících semínek. Buď jej zkouším přímo, nebo generuji trojkové násobky $X$ s malým součtem cifer a zkouším celočíselnost $(X+D)/A_R$. Generátor je rekurze po rostoucích řádech, každé místo s násobností 1 nebo 2. Začínám s rozpočtem o jedna menším než pravá strana (N). Utratí-li se vše najednou, další $X$ musí být nuly. Tím je tento člen vynucen a testuje se přímo jako `last`. Tato eliminace není založena na zarovnání ani na zákazu výpůjček.

Celkem 48 voleb s $r=2,3,4$, nepravidelnými i pravidelnými úrovněmi, 728 uspořádaných rozdělení, 64 784 rekurzivních uzlů, 66 816 688 průchodů větví s generovaným $X$. Žádný protipříklad po započtení posledního členu. Výsledek platí pro testované instance. Otevřený případ malé mezery to neřeší. Naproti tomu původní `p_counterexample.py` dává pro krokovou (P) deficity 33 a 32 při celkových cenách 132 a 430. Také proto používám v důkazu Z globální součet.

T0050 má i ve druhém pásmu 25 záporných bočních porušení, v celém T1 78 437 porušení původní podmínky na 520 hlavách, žádné z dodatečných předpovědí P1 až P3. Neopakoval jsem úplný časově omezený výběr T2. Původní Haskellový balík z T0009 5–26 není součástí tohoto stromu. Výstupy pro 107, 683, 1787, 3643 a 10929 jsem potvrdil vlastním způsobem bez něj.

V T0050 jsem nakonec cíleně přepočítal i **všech 37 kladných dolních mezí na maxima v T2** u 24 hlav. `longblocks.py` nově vybere hlavy, pro udanou šířku zkouší spodní část 1 nebo 2, nechá si původním programem navrhnout součin a ověří omezení, hodnoty a ceny vlastním parserem nebo přesnou tabulkou. Výstup má sloupce hlava, znaménko, šířka, spodní část, menší faktor, větší faktor, celková cena. U 10859 jsou to mj. šířky 18 a 23. Tím neověřuji absenci dalších porušení při vyčerpaném časovém rozpočtu. Dále se shoduje `explore_small.txt` s novým výpočtem. Při přesné kontrole jeho desetinných obálek vznikl protipříklad 19.
