# Má výsledek na samostatný odborný článek?

**PUBLISHABLE CANDIDATE.** Doporučuji jeden krátký článek k externímu matematickému posouzení. Pracovní název je *Integer complexity of Mersenne numbers with exponents of prescribed binary weight*. Přirozeným publikem jsou matematici zabývající se celočíselnou složitostí, číslicovými funkcemi a pravděpodobnostní teorií čísel.

## Proč by článek měl samostatný obsah

Balodisova horní mez platí bodově. Předchozí globální mocninná úspora v #13 připouští i rovnost na všech vrstvách $S_r$ současně. Nový argument na každé takové vrstvě vyjímá jen exponenciálně malý podíl a pro ostatní prokazuje úsporu rostoucí lineárně s délkou exponentu. To mění množinu, o níž umíme něco prokázat. Samotné posunutí koeficientu z $1{,}329$ na $1{,}3289$ by samostatný článek neodůvodnilo.

Nejzajímavější konstrukční otázka pro čtenáře zní, jak využít pravidlo dělení podle zbytku, když rozdělení zbytků v dané vrstvě není rovnoměrné. V [důkazu](PROOF.md) potřebujeme rovnoměrnost jen uvnitř jedné pomocné cifry. Předepsané počty prvočinitelů z ní vytvoří pevnou abecedu. Teprve na tu se použije věta o cifrách. Tato posloupnost kroků by měla být v úvodu vidět ještě před tabulkou konstant.

## Návrh abstraktu

Studujeme četnost rovnosti v Balodisově horní mezi pro celočíselnou složitost $2^k-1$ při předepsané délce a binární váze exponentu. Pro rovnoměrně vybraný $n$-bitový exponent váhy $s$ je pravděpodobnost $C(2^k-1)-2k\ge1{,}3289n-4$ nejvýše $\exp(-\gamma_I n)$ pro všechna dost velká $n$, stejnoměrně pro $s/n$ v libovolném pevném kompaktním intervalu $I\subset(0,1)$. Na vrstvě délky $3r$ a váhy $r$ tak mimo exponenciálně malý podíl ušetříme více než $133r/10000$ jedniček proti binární ceně. Z celočíselného certifikátu pro 20 160 stavů odvodíme existenci jednoho pevného základu s malou průměrnou cenou. Přenos na přesnou váhu dokazujeme elementárně a vysvětlujeme jeho vztah k Shmerkinovu výsledku o konvolucích.

## Osnova rukopisu

| Oddíl | Rozsah | Co má čtenář po oddílu umět ověřit |
|---|---:|---|
| 1. Otázka a hlavní věta | 1–2 strany | Definice stromu, Balodisova mez, přesné kvantifikátory a proč ani $O(X^{299/300})$ na $S_r$ nestačí. |
| 2. Cena cifry exponentu | 1 strana | Čtyři rozklady, vždy $p-1$ zaplacených kopií, přebytek po následníku a minimum přes pořadí faktorů. |
| 3. Konečné lemma | 1–2 strany | Rekurence pro svědka, celočíselná nerovnost přímo pro konečný koeficient, rozpětí. Čtenář má mít možnost napsat vlastní ověřovač ze vzorců. |
| 4. Převod na pevný blok | 2–3 strany | Kontrakce přes stav 0, druhý moment počtů, rovnoměrnost po celé historii, cena doplnění a selhání. Ústřední konstrukce. |
| 5. Změna základu | 2–3 strany | Pevný základ s lichým faktorem, Fourierovy součty, sestupné podmiňování, aproximace skoků a přenos na modus přesné váhy. Citovat Hochmana a uvést, jak závěr plyne také ze Shmerkinovy věty 1.11. |
| 6. Složení a důsledky | 1 strana | Absorpce ceny vedoucího podílu, ostrá úspora, levý kraj hustoty a omezení u vah mířících k okrajům. |
| Výpočetní příloha | 1–2 strany a kód | Pseudokód, dvě nezávislé kontroly původní tabulky, přímá kontrola zpřesnění, digesty, mutace ve stavu 23 a reprodukční příkaz. |

**Co ponechat mimo jádro.** B má samostatnou hodnotu díky použitelnému číselnému počátku $r=883$. V hlavním textu by stačila poznámka s odkazem na veřejně dostupný technický dodatek po rozhodnutí vlastníka. Je-li mez součástí abstraktu nebo věty, musí příloha obsahovat také (B1), přenos podílů, zachování hmotnosti a výpočet $W$. Důkaz limsup a překážka omezeného rozpočtu mají jinou otázku a mohou zůstat v [technickém rozboru](COMPLEMENTS.md). Zatím nedoporučuji druhý rukopis. D1 vynechat včetně silnější konstanty. Prioritu, přijetí ani budoucí ohlas nelze z dosavadní kontroly vyvodit.

## Jediný rozhodovací test

**Existuje starší doložený výsledek, ze kterého už plyne hlavní kvalitativní průlom?** Při jediné cílené předběžné recenzi požádat o konkrétní odkaz a odvození buď přímo pro vrstvy $S_r$, nebo pro realizovatelnou cenu $w$ s pevným základem $D$ s lichým faktorem, splňující pro všechna $q\ge1,\ 0\le d<D$

$$
 A(Dq+d)\le A(q)+w(d),\qquad \frac{\sum_{d<D}w(d)}{D\log_2D}<4/3 .
$$

Takový blok by s dříve dostupnými výsledky o cifrách dal i exponenciální vzácnost rovností na $S_r$. Nestačí uvést konstrukci pro běžné $C(n)$ bez přepočtu ceny na exponent a ověření průměru. Mezi [zkontrolovanými výroky](SOURCES.md) takový doklad není.

* Pokud se najde předchozí důkaz stejného jádra a zůstane jen lepší konstanta, doporučení pro samostatný článek je **PAUSE/CLOSE**. Zaznamenat přesnou redukci a ponechat hodnotu ověřovače.
* Pokud se taková redukce nepotvrdí, má smysl předložit celý argument externímu matematikovi jako kandidát. Negativní výsledek kontroly priority není důkazem prvenství. Věcná mezera v důkazu znamená **INCOMPLETE** do vyřešení.

Rozumný další vklad je jeden pracovní den na toto srovnání a po příznivém výsledku dva až tři dny na stručnou sazbu a kontrolu rukopisu. Jde o odhad redakční práce. Další rozsáhlý výpočetní cyklus nedoporučuji. Po dvou pokusech bez nového argumentu doporučuji práci na dané překážce zastavit. Nikdo nebyl kontaktován a článek nebyl odeslán.
