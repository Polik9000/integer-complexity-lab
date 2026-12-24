# Atlas II – přehled pro vedoucího projektu

*Interní, tj. neodesílat (časopisy, arXiv, autorům); tajné to není, je to ve veřejném repozitáři. Stav k 24. 12. 2026, aktualizováno v úkolu T0038 (větev `research/loop`, RESULTS.md řádky R-0300 až R-0362). Podrobné
anglické shrnutí s přesnými zněními je v `main.md`.*

**O co jde.** Složitost $\|n\|$ je nejmenší počet jedniček, kterými lze zapsat číslo $n$ pomocí sčítání a násobení.
Vynásobit číslo třemi stojí nejvýš tři jedničky navíc, ale někdy méně. Číslo je **nestabilní**, když se mu takové
„zlevnění“ někdy (po jednom nebo více ztrojnásobeních) stane. Atlas II zkoumá, kolik nestabilních čísel je, jak dlouho
zlevňování trvá a jak malá jsou nejmenší čísla s daným průběhem. Výchozí bod je rukopis projektu (Věta E: každý konečný
průběh poklesů nastává), který zatím nikdo z lidí nerecenzoval.

**Důležité upozornění.** Žádný člověk zatím nic z toho nekontroloval. Kontroly dělali jen AI oponenti v novém kontextu,
tedy tentýž model (Claude) s čistou pamětí. Je to nezávislost kontextu, ne nezávislost modelu. Nic z toho také
neprohlašujeme za nové. Můžeme říct jen to, že jsme to nenašli v článcích, které jsme četli, a řadu z nich jsme četli
jen zčásti.

## 1. Co je dokázané

Štítek `PROVEN` znamená, že existuje písemný důkaz v repozitáři. Často je to důkaz „za předpokladu“ (podmíněný), a pak to
uvádím.

- **Nestabilních čísel je hodně (R-0317).** Do hranice $X$ jich je (pro dost velká $X$) víc než jakákoli pevná mocnina $\log X$, přesněji
  aspoň $\exp(0{,}155\,(\ln\ln X)^2)$ (R-0350; dříve $0{,}077$, R-0317). Dříve jsme znali jen řád $\log X$. Pořád je to ale nepatrný zlomek všech čísel.
  O tom, jestli nestabilní čísla tvoří kladný podíl, to neříká nic. Důkaz stojí na Větě A (následující bod) a na lemmatech
  rukopisu.
  - **V Leanu (počítačová kontrola důkazu):** slabší, kvalitativní verze „pro každé $r$ je jich aspoň konst.·$(\log X)^{r+1}$“
    je strojově ověřená (R-0331, `FORMALLY VERIFIED`). Od T0029 je v Leanu ověřený i tvar s $\exp(\dots)$, jen s menší konstantou ($0{,}0076$, R-0351). Že znění v Leanu opravdu
    říká to, co chceme, musí ještě přečíst člověk.
- **Kdy začne platit vzorec pro čísla tvaru $a\cdot3^k+b$ (Věta A, R-0308).** Rukopis říká jen „pro dost velká $k$“.
  Máme explicitní práh. Je obrovský (exponenciální v tzv. defektu čísla $\Lambda$). **Exponenciála je nutná** a od T0031 známe i její
  základ: práh je řádu $2^{\Lambda+O(\log\Lambda)}$ (R-0358) a dolní mez je zhruba $2^{\Lambda}$ (R-0329), takže základ je přesně 2. Ukázali jsme
  příklady, kdy vzorec selže ještě při exponenciálně velkém $k$, pro $a=1$ (R-0329) i pro každé pevné $a\ge2$ (R-0333).
  Jádro těchto protipříkladů (nerovnosti pro ceny) je ověřené v Leanu (`dip`, `dipA`); závěry o prazích jsou ruční důkazy.
  Podmínky: Věta A stojí na lemmatech rukopisu.
- **Bariéry známých metod.** Metody založené na „separačním lemmatu“ (to je i metoda rukopisu) pokryjí jen množinu
  nulové hustoty, takže kladný podíl nestabilních čísel jimi dokázat nelze (R-0306 opírá o větu o pokrytí z literatury, R-0307 o Větu 2
  Konyagina–Oganesyana, jejíž důkaz jsme nekontrolovali). Celkem dokážou pokrýt
  nejvýš zhruba $\exp(1{,}5\,(\ln\ln X)^2)$ čísel (R-0319, opírá se o lemmata rukopisu). Tvar
  $\exp(c(\ln\ln X)^2)$ z R-0317 je tedy pro tuto metodu nejlepší možný; konstanty se ale liší (0,155 proti 1,524). Dále: v nestabilních číslech není žádná nekonečná
  aritmetická posloupnost (R-0323, opět s lemmaty rukopisu).
- **Meze pro délku zlevňování $K$ a celkové zlevnění $\Delta$ (R-0314).** Horní meze jsou zlepšené dosazením nového
  výsledku z literatury (Konyagin–Oganesyan 2026; jeho důkaz jsme nekontrolovali). Dolní meze rostou jen jako
  $\log\log N$. Mezi dolní a horní mezí je velká mezera.
- **Podmíněný výsledek (R-0326).** Kdyby určité prahy byly lineární místo exponenciálních, bylo by nestabilních čísel aspoň
  $X^c$. Předpoklad v obecné podobě ale **neplatí** (R-0329, R-0333). I pro konkrétní rodinu z T0007 neplatí (R-0339,
  protipříklad se 47místným prvočíslem; ověřeno počítačem nad větou z Leanu). Otevřená zůstává jen verze pro členy rodiny
  s velkou mezerou mezi exponenty, kterou Věta 7 skutečně používá. Ta se navíc dá zúžit na jedinou jednostrannou mez
  v jednom bodě, (L1\*) (R-0346); druhý předpoklad (L2_G) podle R-0346 potřeba není. Data a předregistrovaný test podporují
  hypotézu H-0013. Další postup je v bodě „Cesta k $X^c$“ níže.
- **Mocniny dvojky (R-0349).** Rozdíl mezi cenou $2^a$ a teoretickým minimem $3\log_3 2^a$ roste nade všechny meze (důkaz přes
  Altmanovo pokrytí a větu o S-jednotkách; neefektivní). Efektivní verzi dává T0031 (R-0357, viz níže). Domněnka $\|2^a\|=2a$
  zůstává otevřená.
- **Menší výsledky:** obrovské, ale explicitní horní meze pro nejmenší čísla s daným průběhem (R-0309, R-0310);
  ekvivalence dvou forem hypotézy H-0008 (R-0320); hypotéza H-0009 platí pro nekonečnou třídu čísel, za předpokladu jedné
  věty z literatury (R-0328).

- **Dlouhé úseky (T0030, R-0352).** Pro každé $L$ existuje $L$ po sobě jdoucích nestabilních čísel, a také $L$ po sobě
  jdoucích stabilních čísel. Obě množiny tedy v libovolně dlouhém okně úplně převládnou, a žádná z nich nemá omezené
  mezery. V tabulce je nejdelší úsek nestabilních čísel dlouhý 22 (od 169 866 667; R-0353). Ověřeno i v Leanu (kvalitativně).
  Totéž platí uvnitř každé aritmetické posloupnosti (T0033, R-0355, také v Leanu).

- **Ciferný součet a defekt (T0031, R-0356 až R-0358).** Číslo s defektem $\delta$ má trojkový ciferný součet nejvýš
  $2^{\delta+1}(\delta+2)^2(14{,}5+2{,}53\log_2(\delta+2))$, tedy zhruba $2^{\delta}$ až na mnohočlen v $\delta$ (R-0356). Dřív to byla jen
  hypotéza H-0010 (ta s přesnou konstantou zůstává otevřená). Důsledky:
  - práh ve Větě A má základ přesně 2, a to bez předpokladů (R-0358);
  - délka zlevňování je nejvýš $K\le N^{0{,}3503}$ místo dřívějšího $N^{3{,}27}$ (R-0358);
  - $\|2^a\|$ je aspoň o zhruba $\log_2\log a$ větší než dolní mez $3a\log_32$, a to efektivně (R-0357, přes větu Bugeauda a Kaneka,
    kterou jsme si přečetli ve zdroji).

  Opírá se o Altmanovo pokrytí z roku 2015. Dřívější úkoly T0022 a T0026 tvrdily, že tahle cesta je zablokovaná; to byla chyba,
  opravy jsou zapsané u nich i v RESULTS (R-0314, R-0342, R-0348).

- **Cesta k $X^c$ (R-0354, R-0359, R-0361, R-0362).** Aby nestabilních čísel bylo aspoň $X^c$, stačí jedna nerovnost (L1\*) pro
  členy rodiny z T0007. To je ověřené i v Leanu (R-0359): kdo dokáže (L1\*), dostane mocninný počet strojově ověřený.
  - S polynomiálním místo lineárního prahem by vyšlo aspoň $\exp(c(\log X)^{1/d})$ (R-0354).
  - Posunový přenos (R-0361): nad prahem polynomiálním v $r$ může (L1\*) selhat jen ze dvou důvodů: (A) horní polovina $a$ jde levně
    navázat na dolní polovinu $b$ (přes rozklad $a$), nebo (B) optimální zápis přeskočí dlouhý úsek nul pomocí přenosů.
  - T0037 (R-0362): pro členy s aspoň 19 nenulovými číslicemi může (A) nastat jen přes dělitele čísla $a$. U prvočíselných $a$ je
    (A) vyloučeno. Pro složená $a$ zbývá přesně popsaná nerovnost. U (B) jsme přirozeného kandidáta na potřebné lemma vyvrátili.

## 1a. Co je ověřené v Leanu

Lean je program, který kontroluje důkazy krok za krokem. Všechny věty níže jsou v `lean/IntegerComplexity/Atlas2/`, bez `sorry`
a bez nových axiomů. „Standardní“ axiomy jsou `propext, Classical.choice, Quot.sound` (u dvou vět jen `propext, Quot.sound`).
Úplná tabulka se soubory je v `main.md`, oddíl 2.4.

| Věta v Leanu | Co říká | Řádek |
|---|---|---|
| `many_unstable` | pro každé $r$ je nestabilních čísel do $X$ aspoň konst.·$(\log X)^{r+1}$ | R-0331 |
| `super_unstable` | aspoň $\exp(0{,}0076\,(\ln\ln X)^2)$ | R-0351 |
| `dip`, `dipA`, `dipG` | nerovnosti pro ceny, na kterých stojí protipříklady k lineárním prahům | R-0329, R-0333, R-0338 |
| `F_prime` | vzorec $F(a,b)=C_*(a)+s(b)$ pro $a$ bez vlastních dělitelů | R-0338 |
| `unstable_runs`, `stable_runs` | libovolně dlouhé úseky nestabilních / stabilních čísel | R-0352 |
| `unstable_runs_progression`, `stable_runs_progression` | totéž v každé aritmetické posloupnosti | R-0355 |
| `l1star_count`, `l1star_power`, `triple_cost` | **podmíněně:** z (L1\*) plyne $X^c$ (nebo $\exp(c(\log X)^{1/d})$) | R-0359 |
| `s_terms_bound` | poslední krok Věty W (ciferný součet součtu mocnin trojky) | R-0360 |

Věta W sama v Leanu není, jen její poslední krok. Že znění vět v Leanu říkají to, co chceme, musí ještě přečíst člověk.

## 2. Co je ověřené počítačem (konečná tvrzení)

Platí jen pro čísla, která program skutečně prošel. O všech číslech nic neříkají.

- **Přesná tabulka složitostí do $4\cdot10^9$** (R-0303). Prošla nezávislou kontrolou.
- **Podíl čísel s viditelným zlevněním v blocích roste:** z 3,8 % na 6,2 % (čísla nedělitelná 3, jedno ztrojnásobení;
  R-0305). Jsou to jen dolní meze. Skutečný podíl nestabilních čísel nevidíme, protože o většině velkých čísel tabulka
  nerozhodne.
- **Nejmenší čísla s danou délkou zlevňování $K=2,\dots,8$:** 3 019, 1 787, 10 929, 3 643, 38 249, 249 779, 217 697
  (R-0327, R-0332, R-0337).
- **Nejmenší číslo s celkovým zlevněním 3 je 166 571** (R-0336). Pro zlevnění 2 je to 683 (R-0313). Pro zlevnění 4 víme
  jen, že leží mezi 590 399 a 4 721 323 (R-0335).
- **Přesná nejmenší čísla pro 27 z 31 sledovaných průběhů** (R-0335, R-0336).
- **Podmínky těchto výsledků.** Opírají se o vlastní certifikáty a vlastní kontrolní program (pravidlo B-6: kontrolor
  s pevným zněním tvrzení, podvržené kopie odmítnuty; ty se ale zkoušely na úrovni 34 a nepravdivá tvrzení na úrovních
  23–30, na úrovních 40–43 dodatečně v EXP-0013, kde byla všechna odmítnuta). Platí za předpokladu několika vět z literatury, které jsme
  nepřepočítali, a správnosti pravidel prořezávání. Ta pravidla prověřil jen AI oponent (tentýž model). Konstrukce pokrytí
  i kontrola existují ve dvou nezávislých implementacích (T0020, tentýž model v novém kontextu) a dávají všude stejné
  výsledky.
- **Kontrola vstupu Věty W** (R-0360): všech 36 „vůdců“ s defektem pod 1 do $4\cdot10^9$ odpovídá seznamu z literatury.
- **Data k T0037** (R-0362): u většiny z 2 568 členů rodiny s $\ell\le19$ existuje levně vypadající rozklad $a=d\cdot e$. Je to
  efekt malých čísel, s dokázanými větami to není v rozporu.
- **Testy hypotéz bez porušení:** H-0008 na 65 milionech čísel (R-0321), H-0009 na 20 447 dvojicích (R-0325), H-0010 na
  2,3 milionu čísel (R-0334). Hypotézy tím **nejsou** dokázané.

## 3. Co je jen hypotéza nebo pozorování

- **H-0005** (`OBSERVATION`): podíl čísel s viditelným zlevněním rostl v blocích $2^{12}$ až $2^{29}$ (jen dolní meze,
  konečná data). Šest předem zapsaných předpovědí vyšlo, ale
  růst se zpomaluje. Data nerozliší, jestli se blíží nějaké hranici, nebo roste dál.
- **H-0006, H-0007** (`OBSERVATION`, pracovní hypotézy podle dat do $4\cdot10^9$): nejmenší svědci rostou „jen“
  jednoexponenciálně; největší celkové zlevnění do $N$ roste jako $\log N$.
- **H-0008** (`REFUTED`, T0040): délka zlevňování *není* lineární v defektu. Pro čísla se stabilním defektem pod 4,61
  platí (R-0344), obecně ne: existuje $N$ s $K\ge14$ a $\delta_{st}<7{,}13$ a v rodině $a_m$ až $K\ge884$ při $\delta_{st}<16{,}11$
  (R-0365, R-0366). Horní mez zůstává $K\le2^{\delta_{st}+O(\log\delta_{st})}$ (R-0358). Pokud má rodina $a_m$ nekonečně mnoho
  prvočísel (H-0014), je i tato exponenciála v podstatě ostrá.
- **H-0009** (`CONJECTURE`): čísla těsně pod $a\cdot3^k$ nejsou levná. To by dalo „součtovou“ polovinu separace
  s lineárním prahem.
- **H-0010** (`CONJECTURE`): ciferný součet ve trojkové soustavě je nejvýš $2^{\delta(n)+3}$. Až na mnohočlen v $\delta$ je to už
  dokázané pro všechna čísla (R-0356) a pro defekt pod 4,61 i s konstantou 2,393 (R-0341). Otevřená je jen přesná konstanta.
- **H-0013** (`CONJECTURE`): nerovnost (L1\*) platí pro každé $k\ge\ell+\ell_{r-1}$. Prošla předregistrovaným testem (448 členů, žádné
  porušení). Pro členy s velkou mezerou by dala $X^c$.
- **R-0330** (`OBSERVATION`): „součinová“ polovina separace v doslovném znění v datech ($k\le20$) selhává u 1 118 z 9 600
  dvojic; o velkých $k$ to nic neříká.

## 4. Nejdůležitější otevřené otázky

1. **Hustota nestabilních čísel** (Altmanova otázka). Mají nestabilní čísla kladný podíl? Metody, které známe, to podle našich
   bariér rozhodnout nemohou. Potřebná by byla úplně nová metoda dolních mezí.
2. **Mocninný počet $X^c$.** Stačí dokázat (L1\*) (hypotéza H-0013), závěr je pak ověřený v Leanu. Podle T0036 a T0037 zbývá vyloučit
   (A) pro složená $a$ (přesně popsaná nerovnost o hustých dělitelích $a/d$) a (B) dlouhé přenosové mosty, kde chybí lemma
   o „sčítání defektů“ přes oddělené bloky číslic.
3. **$K$ proti $\delta_{st}$.** H-0008 neplatí (T0040). Otevřené zůstává, zda je $K$ aspoň polynomiální v $\delta_{st}$ (podle H-0014 ne)
   a zda je $K_{\max}(N)$ polylogaritmické v $N$.
4. **Hypotéza H-0010 s přesnou konstantou.** Základ exponenciály ve Větě A už je vyřešený (R-0358); zbývá jen konstanta.
5. **Lidská kontrola.** Důkazy R-0308, R-0317 a R-0356 (Věta W), znění vět v Leanu (oddíl 1a) a pravidla prořezávání u certifikátů zatím četla jen
   AI. Pro další krok (třeba sepsání článku) je potřeba recenzent – člověk. Také stojí za to zjistit, co obsahuje
   ohlášená práce Altmana a Ariase de Reyny „The Complexity of $q3^k+r$“, která se může s Větou A překrývat.
