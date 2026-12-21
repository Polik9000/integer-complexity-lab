# Matice priority • Atlas C

[Kontrolovaný přehled tvrzení](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/CLAIMS.md) • [Prameny a čísla vět](SOURCES.md) • [Doklady odvození D3](REPORT.md)

**Čtení tabulek.** Písmena v prvním sloupci první tabulky jsou body zadání D3. Věty A–E v ostatních sloupcích mají označení Atlasu C. Například bod E je případ jediného poklesu z věty E. Označení $K,\Delta,d_j$ jsou definována v [reportu §2](REPORT.md).

* **Známé** znamená explicitní starší formulaci nebo oznámení, s uvedením dostupnosti důkazu.
* **Přímé** znamená bezprostřední důsledek dřívější věty nebo kombinace, například dosazením.
* **Odvoditelné** znamená netriviální odvození ze starších vět s doplněným argumentem. Uvádím, kde je tento argument napsán. Není tím doložena časová priorita staršího autora k novému závěru.
* **Kandidát** znamená potenciálně původní výsledek, vždy za předpokladu správnosti předloženého důkazu. Nezjištění předchůdce není důkaz světového prvenství.
* **Neověřeno** znamená nedostatečná data, nedostupný text nebo otázku bez důkazu. **Možný překryv [Q]** je samostatné riziko, které se může týkat všech předešlých kategorií. Vysoké riziko přiděluji jen při konkrétní vazbě na ohlášené téma nebo příklad.

## 1. Jedenáct položek zadání

| Bod | Přesný výrok | Priorita a nejbližší předchůdce | Rozhodující krok nebo omezení |
|---|---|---|---|
| A | $\sup K(n)=\infty$ | **Kandidát.** [D14] 5.1.11, 6.5.1 a [A18] otázka 2 kladou otázku, [A18] věta 2 dává algoritmus. | B zaručí libovolně dlouhé počáteční čekání zakončené poklesem. Pokrytí při omezeném defektu dává horní mez na každé vrstvě, růst přes vrstvy z něj neplyne. |
| B | $\sup\Delta(n)=\infty$ | **Kandidát.** [A18] uvádí konečné dolní svědky, [SS] 5.5 řeší jednotkový přebytek. | B dává libovolně velkou úsporu v jediném kroku. Velký reálný či celočíselný defekt [ID, KO] sám o velikosti úspory nerozhoduje. |
| C | $\sup_n\min(K(n),\Delta(n))=\infty$ | **Kandidát.** [A18] §2.4 a tabulka 1 výslovně odlišují společný jev. | Tatáž konstrukce B zasáhne obě souřadnice. C16 jen dodává konečné příklady. |
| D | Každá $(K,\Delta)\in\mathbb Z_{>0}^2$ | **Kandidát jako důsledek E.** Starší příklady dávají jednotlivé páry, viz report §4. | Zvolit $d_K=\Delta$, jinde nulu. Po doplnění páru $(0,0)$ je to celý obraz. D nemá být účtováno jako další nezávislý objev. |
| E | Pro libovolné $h,G\ge1$ jediný pokles velikosti $G$ v kroku $h$ | **Kandidát.** [SS] 5.4–5.5 dovolují kopírovat některé vzory. [Q] může zasahovat afinní krok. | [C, PATTERNS §2] vybírá koeficient s drahými vlastními rozklady, report §6.1. B samotná nezaručí přesnou velikost ani konec. |
| F | Každá nezáporná celočíselná posloupnost s konečným nosičem přesně včetně ocasu | **Nejsilnější kandidát.** Nutnost známá z [AZ]. Terminologie a konkrétní seznamy známé z [D14, A18]. | Postačitelnost potřebuje vložení před seznam, kompenzaci $3q$ a přenos rezervy v každé fázi. Ani znalost cen u všech pevných afinních dvojic zatím nenahrazuje tento krok. |
| G | Pro každý vzor nekonečně mnoho $3\nmid n$ | **Kandidát v plné obecnosti.** Pro nulový vzor přímé z [SS] 5.4(1). U již existujícího vzoru s $\Delta=1$ a svědkem $x>1$, $3\nmid x$, přímá kombinace 5.4(3) a 5.5(1). | V E zůstává poslední exponent volný a poslední posun nesoudělný se třemi. Pouhé násobení hotového svědka třemi by změnilo počátek seznamu. |
| H | Pro každý vzor a každé $r$ nekonečně mnoho $3\nmid n$ s $\omega(n)\ge r$ | **Kandidát jako elementární důsledek konstrukce F–G.** Samotný počet prvočinitelů má malou samostatnou váhu. | Stačí celý nekonečný ocas rodiny $a3^k+b$ od jednoho prahu dál, viz report §6.3. U starších rodin plyne totéž. Samotná abstraktní existence nekonečné množiny nestačí. |
| I | Věta A pro ceny a všechny optimální kořeny v obou gramatikách | **Odvoditelné** z [W] 4.15 s argumentem v reportu §5. **Vysoké riziko překryvu [Q]** zejména pro běžnou cenu. | [SS] 1.18, 1.20 a 5.4–5.5 zahrnují speciální případy. Pro obecný posun je nutné oddělit všechny optimální rozklady. Při nulovém posunu se tvrdí pouze cena. |
| J | Další tvrzení včetně sousedních rozdílů | **Smíšené.** Neomezenost sousedních rozdílů je přímá z [W], přesná nekonečná realizace odvoditelná s dalším nápadem, případný překryv [Q]. | Viz §2–3 níže, zvlášť C3, C5, C6 a C18. |
| K | Tentýž univerzální výrok s nekonečně mnoha prvočíselnými vstupy | **Hypotéza, priorita formulace neověřena.** Nenalezl jsem důkaz ani spolehlivě starší formulaci se všemi kvantifikátory. | C21 zachycuje prefixy. Prvočíselný koeficient, prvočíselný vstup a vstup s drahými rozklady jsou tři různé podmínky. |

## 2. Analytické části přehledu C

| ID | Výsledek | Soud o prioritě a odůvodnění |
|---|---|---|
| C0 | Stabilizace, optimální součiny, pokrytí, příklady | **Známé.** [AZ] věta 13 a propozice 19–25, [W] 4.10 a 4.15, [R] 1.5, [SS] 1.18 a 1.20. Fullerovo číslo 353 942 783 v [VL, LV1]. Případ 73 je podrobněji níže. |
| C1 | $s_3(n)\le2^{D(n)/e}$ pro obě gramatiky, $e=2-3\log_3 2$, a explicitní $V(D_0)$ pro první stabilní index | Kvalitativní omezenost ciferného součtu je **přímá** z [W]. Jiný efektivní postup s konečným pokrytím pro $K_C$ je **odvoditelný** z [A18] věta 6 a lemma 1. Uvedené jednoduché vzorce a důkaz na celém stromu jsou **kandidáty**. [LV2] odhaduje jinou implikaci. |
| C1, TRANSFER | Celočíselná dolní zkouška bez logaritmů | **Přímý důsledek C1.** Dosaďme $r=\lfloor\log_2(s_3(n)^{32})\rfloor$ a $3^e=9/8$. Získáme $3^{32C(n)}8^r\ge n^{96}9^r$. Splnění nutné podmínky nedokládá existenci výrazu. |
| C2 | Obecná cena, kořeny, stabilní minimum, případ $a=1$ či $a=p>b$ pro prvočíslo $p>3$ | Viz I. Vzorec $P_*(a)+s_3(b)$ plyne po vyloučení jiných dělitelů. [SS] zná cenu pro $b=1$. O obsahu [Q] pro všechny kořeny a $I$ nelze rozhodnout. |
| C3 | První předepsaná prodleva a alespoň předepsaná úspora. Současně $\Omega(\log\log n)$ na podposloupnosti | **Kandidát.** Slabší existenční část plyne také z E. Kvantitativní část je samostatná. B počítá výjimky mezi všemi řetězci, porovnává je s počtem prvočísel a omezuje velikost exponentu. [KO] ani E samotná tento odhad nedávají. |
| C4 | $\sup_n(C(n)-C(dn))=\infty$ pro každé pevné $d\ge2$ | Pro $d$ s netrojkovou částí větší než jedna **odvoditelné** z [W] přes periodický rozvoj, report §7.2. Vazba na [CAM] **neověřena**. Pro $d=3^r$ **kandidát jako důsledek B**. Nepřenášet na tyto mocniny důkaz pro $d=2$. |
| C4, C18 | Sousedé $C(m-1)-C(m)$ | Limsup z [VL] **přímé** z [W]. Dolní mez u $3^k$ plyne z C1. Všechny celé hodnoty od $-1$ včetně nekonečněkrát jsou **potenciálně nová formulace, odvoditelná s novým argumentem** i přes koeficient 2 v reportu §7.1. A244743 určuje otázku minim, jejich hodnoty C nevyčísluje. |
| C5 | Jediný optimální kořen přičítající $t$ nekonečněkrát na složených cílech právě pro aditivně nerozložitelná $t$ | Nutnost **známá** z [ALG] §2.8 a přeskupení [AZ]. Dostatečnost, úplný seznam a prvočíselný test jsou **kandidáty**. Report §8 dává po znalosti C odvození dostatečnosti bez prvočíselného testu. Pro $t>1$ důsledek pro A189123 a A189124, bez řešení A189125. |
| C6 | $73\cdot3^k+79$ | Cena $3k+19$ při vnějším exponentu nula **dříve explicitně oznámená** v [AR23] §5.2 s odkazem na [Q]. Důkaz [Q] nedostupný. Jediný kořen přidávající 6, rovnost pro všechny vnější exponenty a eventualita $3k+20$ v $I$ jsou zvláštní nároky s **vysokým rizikem překryvu**. |
| C6 | $\sup_n(I_*(n)-C_*(n))=\infty$ | **Kandidát na samostatně hodnotný výsledek.** [AR24] diskutuje rozlišení obou stabilních cen a konečnou kontrolu. U D se vybírá rostoucí $t$ a vylučují levná dělení i po vnějších ztrojeních. |
| C7 | $\mathcal H\ne\mathcal K$ | **Podmíněné.** Po přijetí identifikace v [AR24] §4.2 přímé z C6. Důkaz všech axiomů pro $\mathcal H$ chybí v C. |
| C8 | Jediný pokles ze stabilního prvočísla $p>3$ s $3^h\mid p+1$, $s_3(p+1)>2$ | **Odvoditelné** z afinní rekurence a stability. Pro 23 a 71 je stabilita **známá** z [A18] věty 9. Nekonečný výběr takových prvočísel pro požadované parametry z toho neplyne. |
| C8 | Selhání uzavřenosti optimálních dělitelů při gcd i lcm u $230\cdot3^j$ | **Přímé** z [A18] věty 9 a sedmi malých cen, viz report §8. Přesná rodina může být nově uvedená. Nejednoznačnost faktorizace u 4838 v [AZ] je odlišná. Minimalita 230 v C je výpočetní. |
| C9 | Nutné podmínky při rovnosti H-0003 | **Podmíněné.** Podmasky jsou už v EXP-0009. Počet alespoň $2^{j-1}-1$ řezů a ceny menších mocnin dvou plynou přeskupením. Filtr $C(3d)=C(d)+3$ pro každý optimální dělitel $d>1$ podmasky bez bitu 0 je přímé využití volného faktoru 3. Pro další kroky žádný takový faktor nezbývá. |
| C17, C20 | Úplný vzor a mnoho prvočíselných dělitelů | Viz A–H výše. C20 je přídavný důsledek konkrétní rodiny. |
| C19 | Prvočíselná verze | Viz K. Ani u nulového vzoru není zde doložena nekonečnost stabilních prvočísel. |

## 3. Výpočetní a negativní části

Hodnotím význam údajů v [MEASUREMENTS](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/MEASUREMENTS.md), [TRANSFER](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/TRANSFER.md) a [COUNTEREXAMPLES](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/COUNTEREXAMPLES.md). Nepřepočítával jsem Atlas A ani nezávislou kontrolu B. Není zde nárok na světový výpočetní rekord.

| ID | Přesný obsah a dosah | Priorita |
|---|---|---|
| C10 | Všechny optimální kořeny do milionu, ceny a čtyři příznaky do 400 milionů. Šest případů součtu bez inkrementu, u jednoho vynucená 6. Zvlášť 606 přijatých řídkých cen, 65 masek, 242 řezů. | **Převzaté rozsahy a projektové výpočty.** [VL] a [LV1] už uvádějí příklady včetně Fullera. Předmětem případné novosti je úplnost konkrétních řezů v malém intervalu nebo členění dat, ne první výpočet cen. |
| C11 | Shoda ceny a všech kořenů v 62 z 64 malých posunů, v 370 z 640 celkem. Ciferná zkouška dosáhla nově přesné ceny ve 344 z 999 999 případů proti prostému logaritmickému zaokrouhlení. | **Konečný test.** Bez srovnání s nejsilnějšími staršími algoritmy [HE] a všemi dolními mezemi neprokazuje obecnou převahu. |
| C12 | Srovnání vah v základech 3 a 2, vliv reziduí a četnost chybějících dělitelů. | **Pozorování.** Závislé intervaly a výběr dvojic. Žádný nový asymptotický zákon či kauzální závěr. |
| C13 | Negativní testy původních nápadů 1–6 a 8. Příklady 4, 126 483 083, 245, 299, 230, 1156, 513. U 38 249 je první pokles až v kroku 6. | **Vyvrácení přesných univerzálních čtení v C.** Samotná možnost nul mezi poklesy byla známa z [D14, A18]. Časná shoda ceny s asymptotickou formulí nezaručuje ani další shodu, ani všechny správné kořeny. |
| C14 | Starší otázka jediného poklesu je překryta C17. Počátek eventuality u 73, $k=21$, obecné H-0003 a hustoty jsou jiné otázky. | **Smíšené.** Závěry a zbývající podmínky jsou v [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md). |
| C15 | Nedostupná [Q], nepřijatých 133 řídkých položek a obecné množiny kořenů za milionem. | **Neověřeno.** Rozdíl mezi mezerou v rešerši a nedostatečnou certifikací dat. Vyloučené položky nejsou důkazem chybné ceny. |
| C16 | Ve skupině 9 876 542 vstupů s alespoň třemi kroky je 27 s pozorovanými $J,S\ge3$, z toho 26 s $(3,3)$ a jeden s $(4,3)$. | **Koneční svědci dolních mezí.** U 1 150 763 má C začátek $46,44,44,43,43,43$. Poslední pokles i úspora se mohou ještě zvětšit. Krok 3 už překračuje starší horizont $3^{15}$. Není to rozpor s [A18] ani důkaz globální minimality. |
| C21 | Na prvočíslech se vyskytuje 29 z 30 kladně končících prefixů, na složených 27. Prefix 04 chybí u prvočísel v daném limitu. | **Průzkum po formulaci hypotézy.** Různé délky mají různé jmenovatele, dráhy se opakují a jsou zprava uříznuté. Žádný odhad pravděpodobnosti C19. |
| C22 | Vynechání velikostní podmínky ve vzorci (4) selhává při $a=79,t=53$. | **Konkrétní nová kontrola vlastní silnější formulace.** Už explicitní levnější cesta v reportu §6.2 stačí k vyvrácení, i bez statistiky všech 407 testů. Nejde o protipříklad k samotnému (4). |

## 4. Jak by změnil hodnocení nalezený rukopis

| Případný obsah [Q] | Co přehodnotit |
|---|---|
| Pouze cena pro pevné $q,r$ | C2 v běžné gramatice a specializace, včetně otázky, zda jsou vzorce skutečně stejné. Stále zvlášť posoudit rovnoměrnost, úplnost kořenů a výběr parametrů. |
| Všechny optimální kořeny a obě stabilní ceny | Nově srovnat i C5–C8 a C18. Získaná rekurence může výrazně zkrátit nutné důkazy. |
| Neomezenost $K,\Delta$ nebo libovolný izolovaný pokles | Stáhnout nárok k odpovídajícím A–E. U B zvlášť ověřit současnou dolní mez vzhledem k velikosti vstupu. |
| Obecné celé dráhy nebo pravidlo jejich skládání | Porovnat včetně ocasu, nekonečnosti a $3\nmid n$. Zkontrolovat, zda jsou realizace na celé afinní rodině. Může padnout i hlavní nárok F–H. |

Ve všech čtyřech případech je třeba odlišit datum soukromého vzniku, datum veřejně dostupného tvrzení a datum zveřejnění kontrolovatelného důkazu.
