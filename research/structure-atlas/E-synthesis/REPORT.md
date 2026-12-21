# Atlas E · Které posloupnosti poklesů lze předepsat?

**Verdikt k 21. prosinci 2026 — PUBLISHABLE CANDIDATE**

Hlavní věta obstála. Při rekonstrukci jsem nenašel chybějící matematický krok ani důvod oslabit kterýkoli kvantifikátor. [Úplný důkaz](PROOF.md) je analytický a soběstačný. Je připraven k nezávislé lidské recenzi. Původnost v plném rozsahu dosud nelze potvrdit. Největší nejistotou je přesný obsah ohlášené práce Altmana a Ariase de Reyny.

**Pro první čtení** doporučuji [český průvodce](GUIDE-CS.md). **Pro matematickou recenzi** stačí začít [důkazem](PROOF.md) a [kontrolním seznamem](REFEREE-CHECKLIST.md). K posouzení originality patří [primární prameny a scénáře překryvu](PRIORITY.md).

## Nejsilnější potvrzené tvrzení

Nechť $C(n)$ je nejmenší počet jedniček ve výrazu pro $n$ sestaveném pomocí sčítání a násobení. **PROVEN** v tomto adresáři označuje zkontrolovaný písemný důkaz. Pro každou posloupnost nezáporných celých čísel $(d_j)_{j\ge1}$ s konečným nosičem existují pevná kladná celá čísla $a,b,k_0$, $3\nmid b$, taková, že

$$
\forall k\ge k_0\quad\forall j\ge1\qquad
C\big(3^{j-1}(a3^k+b)\big)+3-C\big(3^j(a3^k+b)\big)=d_j .
$$

To dává celou nekonečnou rodinu různých vstupů nedělitelných třemi pro každý jednotlivý vzor. Podmínky jsou i nutné, protože $C(3^j n)-3j$ neroste, nabývá celočíselných hodnot a je zdola omezena. Věta zahrnuje libovolně dlouhé prodlevy, sousední poklesy, všechny předepsané nuly i prázdný vzor. Navíc pro každé pevné $r$ má nekonečně mnoho realizací alespoň $r$ různých prvočíselných dělitelů.

## Proč důkaz obstál

1. **Všechny možnosti poslední operace.** Omezený defekt omezuje součet trojkových číslic. Při násobení tak vznikne omezeně mnoho přenosů. Celá posunutá kopie menšího činitele je kratší než mezera mezi nízkou a vysokou částí. Z toho vychází dělitelnost obou částí a konečná rekurence A. Platí také potřebná verze oddělení součinů se zadanou rezervou ve stabilní ceně.
2. **Jeden práh pro všechny kroky.** První dosažení stabilní ceny omezuje funkce počátečního defektu. V pevné rodině tedy stačí sjednotit konečně mnoho prahů. Tato část vylučuje skrytý pozdější pokles i tehdy, když by jeho poloha závisela na exponentu.
3. **Přesná cena vložení.** Přirážka $\gamma$ vyřadí vlastní činitele. Pro využití celého koeficientu se všechny dřívější odečty složí do jedné rovnice. Ciferný odhad vynutí jediný možný podíl a Hornerův zápis započte i cenu $3v$. Proto ve vzorci (4) vystupuje průběžné minimum běžných cen $C(3^v a)$.
4. **Indukce.** Událost po čekání $q$ ztratí při každém vložení před ni přesně $3q$. Plánování odzadu zajistí potřebnou ostrou nerovnost v každém mezikroku. Formální váhy určují parametry předem. Druhá indukce ukáže, že je opravdu vytvoří trojkové číslice. Poslední exponent zůstane volný. Pro prázdný vzor stačí $3^k+1$.

Z porovnaných variant jsem vybral přímé oddělení součinů z D2. Zachovávám explicitní postačující prahy D1 i jejich zpřesnění. Pro vlastní syntézu jsem sjednotil spodní blok číslic a použil úpravy $0,2,8$. Tím odpadl zvláštní první krok a závislost rekurence vah na volbě zbytku. Původní varianta C s $0,2,5$ při svém vlastním počítání vah také funguje. Podrobnosti jsou v [závislostech](DEPENDENCIES.md) a [protipříkladech](BOUNDARIES.md). Zjednodušení v E vyžadují vlastní čtení recenzentem.

## Co je vyřešeno z Altmanovy otázky

| Část | Závěr |
|---|---|
| Neomezenost $K$ | Ano, i při $\Delta=1$. |
| Neomezenost $\Delta$ | Ano, i při $K=1$. |
| Současná neomezenost | Ano na témže vstupu, dokonce obě veličiny $\Omega(\log\log n)$ na jedné podposloupnosti podle samostatné věty B. |
| Přesné dvojice | Právě $(0,0)$ a všechny kladné celočíselné dvojice. Pro kladnou dvojici stačí jediný pokles dané velikosti v daném kroku. |
| Výslovné horní meze | Ano jako funkce vstupu. Pro $\Delta$ jde o elementární důsledek starších odhadů. Pro $K$ přímá mez roste nejvýše polynomiálně v číselné hodnotě vstupu, ale je velmi hrubá. Starší pokrytí lídrů už dává efektivní postup k získání meze. |
| Přirozená hustota nestabilních čísel | Otevřená včetně existence limity. |

[Samostatný rozbor](ALTMAN-QUESTION.md) srovnává disertaci z roku 2014, otázku 2.5 v preprintu a otázku 2 v časopise. Výsledek pro libovolnou dvojici i přesnou současnou neomezenost stojí již na důkazu jednoho poklesu. Ten nepotřebuje (4) ani plánování více událostí. Sdílí s nimi větu A a odhad nákladů faktorizací.

## Chyba D1 a rozsah výpočtů

**REFUTED.** Automatická uzavřenost při jediném optimálním součinu neplatí. Pro $3772=46\cdot82$ je $C(3772)=25$ a mezi optimálními děliteli chybí 2 a 1 886. Při jediném součinu $xy$, $1<x\le y$, je správným kritériem $\gcd(x,y)\in\{1,x\}$.

**COMPUTATIONALLY VERIFIED.** Nezávislé přepočítání všech cen a všech 4 275 220 optimálních kořenových operací do milionu potvrdilo 183 a 930 opomenutých případů ve dvou intervalech. Celkem je to 1 113 nově zachycených selhání a **78 679 z 999 999** vstupů včetně dříve měřené skupiny. Nejmenší protipříklad celkově zůstává 230. Původní podmíněné statistiky zůstaly zachovány. Závada nemá vliv na A, E, důkaz jednoho poklesu ani ostatní analytické závěry.

[Oprava](CORRECTIONS.md) obsahuje rozpad jmenovatelů a dopad, [aplikovatelný patch](atlas-c.patch) míří výhradně na C při `48f5a47259b9461bbab543cc8df6df4474949af7`. Součástí je opravený algoritmus, dokumentace, výstupy, manifest C a regrese. Všech 1 113 řádků je v [single.csv](evidence/single.csv), úplné počty v [closure.json](evidence/closure.json). Historické větve zůstaly beze změny.

[Zdroje a rozsahy](INPUTS.md) odlišují auditované A od pozdější opravy validátorů. Data a původní manifest A se nezměnily. Znovu byly vytvořeny řádky do milionu, ceny a čtyři příznaky do 400 milionů. U řídkých klíčů zůstává přijato 606 minim v rozsahu B. [Reprodukce](REPRODUCE.md) popisuje přehrání C před a po opravě, programy D1–D3, [nezávislý výpočet](checks/verify_closure.py) a [regresní testy](checks/test_synthesis.py). Žádný z těchto experimentů není premisou hlavní věty.

## Publikační rozhodnutí

**Samostatný článek má smysl připravit.** Kandidátem na původní výsledek je především konstrukce libovolné úplné posloupnosti s jediným prahem v pevné rodině. Nenašel jsem starší ekvivalentní větu v kontrolovaných zdrojích. U pomocné věty A je podstatné riziko překryvu. Arias de Reyna již v [§5.2 preprintu z roku 2023](https://arxiv.org/pdf/2302.06224#page=11) výslovně připisuje případ $C(73\cdot3^k+79)=3k+19$ pro velká $k$ společné práci s Altmanem. Záznam [7] v [bibliografii vydavatele](https://www.worldscientific.com/doi/10.1142/S1793042126500697) tuto práci uvádí jako připravovanou. Její samostatný plný text se nepodařilo dohledat. Příklad 73 je starší oznámený výsledek.

[Evidence všech tvrzení C0–C22](CLAIMS.md) a [vedlejší důkazy](ADDITIONAL.md) oddělují přesné sousední rozdíly, kvantitativní větu B, srovnání dvou typů zápisu a další výsledky. Prvočíselné realizace zůstávají hypotézou. Do hlavního článku doporučuji vzít přesný jediný pokles, univerzalitu a důsledek o počtu různých prvočíselných dělitelů.

**Další krok.** Nechat externího matematika nezávisle zrekonstruovat zejména §§3, 6 a 8 a před případným podáním aktualizovat kontrolu priority. [Návrh článku](ARTICLE-PLAN.md), [záznam o AI](AI-USE.md) a [další postup](NEXT.md) jsou připraveny. Tento balíček nepředstavuje lidskou recenzi ani formální verifikaci. Nevznikl definitivní časopisecký rukopis, podání ani DOI.
