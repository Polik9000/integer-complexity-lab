# Atlas F1 — nezávislá matematická oponentura věty E: závěrečná zpráva

| | |
|---|---|
| **Posuzovaný text** | `research/structure-atlas/E-synthesis/PROOF.md`, PR #27, SHA `6dfb0af8a752e8113a3c94cca9c653ac443e9076` |
| **Posuzovatel** | Claude Code (Anthropic). Jiná rodina modelů a jiná konverzace než ChatGPT použitý v Atlasu A–E |
| **Datum** | 2026-12-21 |
| **Větev** | `research/structure-atlas-f1-independent-audit` (z `main` @ `3a50dea`) |
| **Slepý posudek (fáze 1)** | [`BLIND.md`](BLIND.md), commit `86c76a7`. Zapsán před čtením C, D1, D2, D3 a zprávy E; poté nezměněn |
| **Verdikt** | **ACCEPT MINOR CORRECTIONS** |

## 1. Verdikt v kostce

* **Věta E je dokázána.** Důkaz v PROOF.md jsem celý nezávisle zrekonstruoval a je matematicky
  správný. Tvrzení: každá konečně nesená posloupnost nezáporných celých čísel je posloupností poklesů
  $d_j(n)$ pro všechna dost velká $k$ v pevné rodině $n=a3^k+b$ s $3\nmid b$. Kontrola krok za krokem
  je v [`PROOF-CHECK.md`](PROOF-CHECK.md).
* **Nenašel jsem žádnou chybu, kterou by bylo nutné opravit.** Nejsilnější přežívající výrok je věta E
  přesně v plném znění PROOF.md. Netřeba ji oslabovat, ani zavádět vlastní opravený důkaz.
* Všech 13 nálezů k textu E ([`ISSUES.md`](ISSUES.md); F1-14 je erratum mého slepého posudku) je
  střední nebo nízké závažnosti: rigor zápisu,
  značení, evidenční status, priorita a interpretace. Čtyři střední nálezy o zápisu a evidenci
  (F1-01 až F1-04) je třeba vyřešit před externí lidskou recenzí.
* **Nárok na možný původní přínos je oprávněný jen pro větu E**, ne pro větu A. Pro větu A je reálné
  riziko překryvu s ohlášenou prací Altmana a Ariase de Reyny [8]. E to samo správně uvádí (F1-12).
* **Připravenost pro externí lidskou recenzi:** podmíněně připraveno. Po doplnění tří zhuštěných míst
  a sjednocení značení (RECOMMENDATIONS §1, zhruba 50 řádků textu) bych text poslal odbornému
  recenzentovi bez obav.

Proč ne ACCEPT: tři klíčové kroky jsou zapsány tak hutně, že je lidský recenzent bez doplnění
neověří v rozumném čase. Status „PROVEN“ navíc předbíhá lidskou kontrolu. Proč ne MAJOR REVISION:
žádný z doplňovaných kroků neskrývá matematickou mezeru. Všechny jsem doplnil sám, v BLIND §4.1, §7
a §9, bez nového nápadu.

## 2. Metoda a nezávislost

**Fáze 1 (slepá).** Četl jsem jen PROOF.md. Každý krok jsem odvodil sám a zapsal do BLIND.md. Napsal
jsem vlastní numerické kontroly ([`checks/`](checks/README.md)):

* vlastní tabulku $C(n)$ do $3^{18}$, byte po bytu shodnou s nezávislou implementací v repozitáři;
* přesný vyhodnocovač rekurence $F$;
* orákulum zpětného plánování;
* konstrukci z §8 s velkými celými čísly.

Celkem pod 5 min CPU. Výsledek fáze 1 jsem commitnul (`86c76a7`) dřív, než jsem otevřel cokoli
dalšího.

**Fáze 2.** Přečetl jsem:

* C (`PATTERNS.md`, `RIGIDITY.md`, `THEOREMS.md` @ `48f5a47`);
* D1 (`REPORT`, `ISSUES` @ `341dba2`);
* D2 (`REPORT`, `BLIND`, `ATTACKS`, `COUNTEREXAMPLES` @ `cafce77`);
* D3 (`REPORT` @ `14f494b`);
* zbytek E (`REPORT`, `CORRECTIONS`, `DEPENDENCIES`, `BOUNDARIES`, `ALTMAN-QUESTION`, `PRIORITY`,
  `CLAIMS`).

Primární zdroje jsem sám stáhl a prohledal:

* Altman, arXiv:1606.03635v2;
* Altman, *Integers* 18 (2018) A45, PDF časopisu, 42 stran;
* Altman a Arias de Reyna, arXiv:2111.00671v6, 39 stran.

Doplnil jsem vlastní cílené webové vyhledávání. Práci F2 jsem nečetl. Nikoho jsem nekontaktoval a nic
jsem nepublikoval.

**Co nezávislost neznamená.** Jsem jeden AI posuzovatel. Numerické kontroly jsou konečné a
asymptotická tvrzení nedokazují. Závěry D1, D2 a E jsem za důkaz nepovažoval. Ve fázi 2 jsem je jen
porovnal s vlastní rekonstrukcí.

## 3. Shrnutí fáze 1 (podrobně v BLIND.md)

* Všech 15 bodů kontrolního seznamu zadání je splněno (BLIND §10):
  * úplnost závislostí a dolní meze;
  * vyloučení alternativních optim, běžná i stabilní rekurence, uniformita;
  * pořadí kvantifikátorů, závislosti parametrů;
  * číslicová konstrukce, indukce a zpětné plánování;
  * zachování nulových poklesů, přesný stabilní konec, současnost pro všechna $j$;
  * nekonečnost realizací, $3\nmid b$, prázdná posloupnost.
* Kritické oddíly:
  * **§3** (separace a věta A): argument přenosů je správný. Rekonstruoval jsem ho v pěti krocích.
    „Jeden práh“ pro celou trajektorii je korektní: identita $F(a,3^jb)=F(a,3^Vb)$ pro $j>V$
    nezávisí na $k$, takže se nebere maximum přes nekonečně mnoho prahů.
  * **§6** (vkládací lemma (4)): identita podél cesty platí, $w\ge1$ platí, podíl je vynucen jako
    $3^u$ i pro liché $WS$. Hornerovo účtování s exponenty $\le r-v$ přesně kompenzuje člen
    $-3v$ v ceně násobitele.
  * **§8** (číslice): poziční invariant $(\mathrm I_i)$ platí. Přenosy jsou přesně $h+\epsilon_i$.
    Pořadí voleb je $m\to t_i\to\ell\to k_1\to\dots\to k_R$ bez zpětných závislostí.
* Numerika (9 sekcí): žádný protipříklad. Zároveň ukazuje, že prahy jsou astronomické i ve
  skutečnosti. Pro $(1,17)$ trajektorie do $3^{18}$ ještě osciluje pod limitní hodnotou $F=5$.

Erratum k BLIND.md: F1-14 (překlep v odstavci o prázdné posloupnosti; závěr je správný).

## 4. Fáze 2: původní důkaz (C) a závěrečná syntéza (E)

Podrobná tabulka změn je v PROOF-CHECK.md, oddíl B. Hlavní zjištění:

1. **Syntéza E nezavedla chybu.** Každou změnu oproti C jsem ověřil. U separace a digitální
   konstrukce jsem ověřil i původní verzi C.
2. **Změny převzaté z D2** byly auditovány v D2 a nyní znovu v F1:
   * separace přes rozpětí bloku;
   * zostřená uniformita $B+\lfloor M/2\rfloor$;
   * explicitní práh v (4).
3. **Změny nové až v E** nikdo kromě vlastních testů E neauditoval, než je ve fázi 1 ověřil F1
   (F1-11):
   * jeden práh pro trajektorii;
   * nízký blok $U_{Q_0}+1$ a $W_0=m+Q_0+2$;
   * úpravy $0,2,8$ a $S_i=W_{i-1}+1-h_i$;
   * přímý případ $R=0$.

   Ověřil jsem je ručně. Číslicovou část jsem ověřil i numericky (939 konstrukcí). Pro dvě z nich
   existuje ověřená záložní cesta v C (DEPENDENCIES §5).
4. **Jediná regrese formulace:** §5 (F1-10). C psal správně „$a\nmid3^jb$“. E to zúžilo na
   „$a\nmid3^{j-h}(a+1)$“. §5 není pro větu E potřeba.
5. **Shoda s dřívějšími audity:**
   * D1 (ACCEPT MINOR CORRECTIONS; jediná chyba I1, uzávěr dělitelů, nesouvisí s A ani E): souhlasím.
   * D2 (důkaz správný; hraniční protipříklady silnějších variant): souhlasím. Protipříklady jsem
     nepřepočítával. Vyvracejí jiné výroky než větu E.
   * D3 (kandidát přínosu je předepsání celé posloupnosti; hlavní riziko je [8]): souhlasím.
   * Verdikt E „PUBLISHABLE CANDIDATE“: souhlasím s ním jako s *kandidaturou*. Jednou podmínkou je
     lidská kontrola, druhou porovnání s [8].
6. **Co dřívější audity nezachytily:**
   * F1-10 (zúžení formulace v E);
   * F1-11 (nové části E mimo dosah D1/D2);
   * F1-06 (implicitní invariant v §8.2, který je potřeba pro novou verzi číslic);
   * nesoulad statusu PROVEN s definicí v CLAUDE.md (F1-04).

## 5. Původní důkaz a moje opravy

Nebylo nutné nic opravovat. Věta E platí v plném znění PROOF.md a důkaz v PROOF.md je úplný až na
míru zápisu. Doplnění v BLIND.md nejsou opravy, jen rozepsání kroků, které PROOF ponechává čtenáři:

* přenosy v separaci;
* identita podél cesty;
* invariant $(\mathrm I_i)$.

Neformuluji žádný vlastní opravený důkaz ani slabší náhradní výrok.

Výroky silnější než E jsou podle D2 a E (BOUNDARIES, CLAIMS C13 a C22) nepravdivé:

* prahy stejnoměrné v pohyblivých koeficientech;
* (4) bez podmínky velikosti;
* přečtení konečných prefixů jako certifikovaných konců.

Věta E si je nenárokuje.

## 6. Vztah k Altmanově publikované otázce

Znění jsem ověřil v primárních zdrojích:

* arXiv:1606.03635v2, §2.4, Question 2.5, s. 8;
* *Integers* 18 (2018) A45, §2.4, Question 2, s. 10.

Otázka zní: „What is the natural density of the set of unstable numbers? What is an explicit upper
bound on $K(n)$, or on $\Delta(n)$? Can $K(n)$ and $\Delta(n)$ get arbitrarily large, or are they
bounded?“

| Část otázky | Co dává E | Hodnocení F1 |
|---|---|---|
| hustota nestabilních čísel | nic | otevřené; E to správně uvádí |
| explicitní horní mez $K$, $\Delta$ | $K(n)\le V(\delta(n))$, $\Delta(n)\le\delta(n)\le3\log_2n-3\log_3n$ | jen doslovně. Mez je astronomická. Efektivní mez plynula už z Altmana 2018 (leader, Theorem 6, Lemma 1). Odvození v ALTMAN-QUESTION E jsem ověřil jako správné. |
| mohou být $K$, $\Delta$ libovolně velké? | **ano, i současně**: každá dvojice $K_0,\Delta_0\ge1$ nastává pro nekonečně mnoho $n$, $3\nmid n$; dokonce každý konečný „drop pattern“ | úplná odpověď, silnější než otázka. Altman uvádí, že výpočty nenašly $n$ s $K\ge3$ a $\Delta\ge3$ současně; E taková $n$ dává (existenčně). |

Všechny stránkové odkazy E na Altmana 2018 jsem ověřil v PDF časopisu (ISSUES F1-13).

## 7. Oprávněnost tvrzení o původním přínosu

* **Věta A** (cena $C(a3^k+b)$ pro pevná $a,b$): nárok na původnost **není oprávněný** a E ho
  nevznáší. SS v6 (s. 6) výslovně odkládá „more general degree-1 low-defect polynomials“ do
  připravované práce [8]. AR23 jí připisuje případ $73\cdot3^k+79$. D3 ukázala odvození z pokrytí.
  Hodnota elementárního samonosného důkazu s explicitními prahy a se separací se stabilním přebytkem
  je technická, ne prioritní.
* **Věta E** (inverzní konstrukce celé posloupnosti v pevné rodině): **kandidát oprávněný.** Můj
  kontrolní průzkum potvrdil, že v Altmanovi 2018 ani v SS v6 není nic ekvivalentního:
  * celý text SS v6 jsem prohledal na „arbitrarily large“, „unbounded“, $K(n)$, „drop“ a „stabiliz“;
  * jeho věty 1.18 a 1.20 se týkají jen rodin $b(a3^k+1)$ s naivní složitostí;
  * cílené webové vyhledávání ekvivalentní výsledek nenašlo.

  Negativní vyhledávání ale prioritu neprokazuje a obsah [8] není veřejný. Formulace „Suggested
  priority language“ v PRIORITY E je přiměřená.
* **Argument „kopírování“ přes SS, Cor. 5.4 a 5.5** v PRIORITY E (pro $\Delta\le1$) je srovnávací
  úvaha, ne součást důkazu. Neověřoval jsem ho.

## 8. Připravenost na externí lidskou recenzi

| Kritérium | Stav |
|---|---|
| matematická správnost | ✔ podle F1 (a D1, D2) |
| samonosnost | ✔ bez výpočtů a bez vnějších vět |
| úplnost zápisu | ✗ tři zhuštěná místa (F1-01, F1-02, F1-06) |
| čitelnost a značení | ✗ přetížené symboly (F1-03) |
| evidenční poctivost | částečně: status PROVEN předbíhá lidskou kontrolu (F1-04) |
| vymezení priority | ✔ přiměřené (F1-12, F1-13) |
| ověřitelnost výpočtem | ✗ principiálně nemožná (F1-05); recenze musí být čistě analytická |

**Závěr:** po provedení bodů 1–5 z RECOMMENDATIONS je text připraven pro odborného recenzenta
z oboru kombinatorické teorie čísel. Doporučené pořadí čtení pro recenzenta: §6, §8.2, §3, §2.
Nejde o článek a tento audit žádný nevytváří.

## 9. Omezení tohoto auditu

* Jeden AI posuzovatel; lidská kontrola chybí.
* Nekontroloval jsem alternativní důkaz věty A přes pokrytí (D3), argument „kopírování“ přes SS,
  hraniční protipříklady D2 ani vedlejší výsledky E v `ADDITIONAL.md` (C3–C9, C18). Ze
  souvisejících výsledků jsem zkontroloval jen §9 v PROOF (C20).
* Obsah ohlášené práce [8] není veřejný, takže otázka priority zůstává otevřená.
* Numerické kontroly pokrývají $n\le3^{18}$ a malé parametry. Asymptotiku nepotvrzují.

## 10. Soubory

| Soubor | Obsah |
|---|---|
| [`BLIND.md`](BLIND.md) | slepý posudek fáze 1 (nezměněn od `86c76a7`) |
| `REPORT.md` | tato zpráva |
| [`PROOF-CHECK.md`](PROOF-CHECK.md) | kontrola 35 kroků; změny C → E; přepočtené konstanty |
| [`ISSUES.md`](ISSUES.md) | nálezy F1-01 až F1-14 s nejmenšími opravami |
| [`DEPENDENCIES.md`](DEPENDENCIES.md) | vlastní graf závislostí, kruhovost, co padne, když padne uzel |
| [`RECOMMENDATIONS.md`](RECOMMENDATIONS.md) | doporučení podle priority |
| [`checks/`](checks/README.md) | vlastní kód a výsledky numerických kontrol |

## 11. Zdroje použité ve fázi 2

| Zdroj | Co jsem ověřil |
|---|---|
| H. Altman, *Integer Complexity: Algorithms and Computational Results*, arXiv:1606.03635v2 | znění Question 2.5 (s. 8), tabulka 1 (s. 9) |
| H. Altman, týž název, *Integers* 18 (2018) A45 (PDF časopisu, 42 s.) | Question 2 (s. 10), tabulka (s. 11), Def. 14 (s. 19), Def. 17 a Thm 6 (s. 20), Lemma 1 (s. 27), Algorithm 8 (s. 30), mez $\delta\le3\log_2n-3\log_3n$ (s. 9) |
| H. Altman, J. Arias de Reyna, *Integer complexity: Stability and self-similarity*, arXiv:2111.00671v6 | Thm 1.18 a 1.20 (rodiny $b(a3^k+1)$); odklad obecného stupně 1 do [8] (s. 6); [8] „in preparation“ |

Stažené soubory se do repozitáře neukládají (autorská práva). Jsou volně dostupné na arXiv a na webu
časopisu *Integers*.
