# Původnost exponenciálního odhadu pro Mersennova čísla

**G · Nezávislá rešerše pro RQ-9 · 19. 12. 2026**

[Odvození a bibliografie](SOURCES.md) · [Konečné testy](FINITE.md) · [Kód](check_priority.py) · [Výpis včetně nerozhodnutých základů](replay.txt)

**Doporučuji připravit jeden krátký odborný článek k lidské recenzi.** V prozkoumaných pramenech jsem nenašel starší důkaz exponenciální vzácnosti rovností na vrstvě délky $3r$ a váhy $r$ ani předchozí konstrukci s doloženou cenou, která by k tomu stačila. Světové prvenství zůstává `UNVERIFIED`. U analytického lemmatu o cifrách naopak existuje odvození z práce z roku 2019. Hlavní nárok bych omezil na **levný pevný blok pro přebytek složitosti Mersennova čísla a jeho aplikaci na přesnou váhu exponentu**.

Předmětem je [PR #17](https://github.com/Polik9000/integer-complexity-lab/pull/17), revize [62d59f0ca8ad8e1309e49e47d6f2b5e417a49604](https://github.com/Polik9000/integer-complexity-lab/commit/62d59f0ca8ad8e1309e49e47d6f2b5e417a49604). Četl jsem [PROOF.md](../E-synthesis/PROOF.md), [ARTICLE.md](../E-synthesis/ARTICLE.md), [SOURCES.md](../E-synthesis/SOURCES.md) a [CLAIMS.md](../E-synthesis/CLAIMS.md). Níže rozlišuji chronologii uvnitř projektu od priority vůči literatuře. Jde o výzkumný posudek vytvořený s AI, bez externí lidské recenze.

## Co se vlastně rozhoduje

$C(m)$ je minimum počtu jedniček ve stromu s operacemi $+$ a $\times$. Pro $n$-bitové $k$ s $s$ jedničkami, včetně vedoucí, položme $A(k)=C(2^k-1)-2k$. Pro $k>1$ Balodisova mez říká $A(k)\le n+s-4$. Na rovnoměrné vrstvě $S_r$ délky $3r$ a váhy $r$ označuje $E_r$ počet exponentů, pro něž **skutečné minimum** dosáhne meze $U(k)=2k+4r-4$. E1 v #17 dává pro nějaké $c>0$ a všechna dost velká $r$

$$
\frac{E_r}{\binom{3r-1}{r-1}}
\le \Pr_{S_r}\!\left\{ C(2^k-1)\ge U(k)-\frac{133r}{10000}\right\}
\le e^{-cr}.
$$

Status v E je `PROVEN` jako implikace z konečného vstupu `COMPUTATIONALLY VERIFIED`. Lokálně jsem znovu spustil ověření [konečné premisy E](../E-synthesis/verify.py). Zde neposkytuji formální verifikaci ani nový dolní certifikát. Jeden levnější strom vylučuje rovnost pro minimum všech stromů. Neúspěšné hledání levnějšího stromu rovnost nepotvrzuje.

## Co se podařilo zpochybnit

| Tvrzení o novosti | Závěr kontroly | Rozhodující místo |
|---|---|---|
| Binární cena, přepis exponentu a zachování úspory při připojení bitu | Známé přímo nebo bezprostředním důsledkem | Iraids a kol. (2012), věta 8, důsledek 2 od Balodise. V preprintu věta 6 |
| Pevná báze s cenou podle zbytku, optimalizace pořadí a volba malých prvočísel | Známé pro obecnou složitost. Samy nedávají číselný práh pro $A$ | Arias de Reyna a van de Lune, tvrzení 8, 9, 12. Cordwell a kol., (7)–(9). Amano, věty 3–4 |
| Řízení podle zbytku a poměr stacionárních průměrů | Starší metoda pro jinou cenu a jinou hustotu | Steinerberger, §2. Shriver, věta 4.7 a dodatek D. Amano, věta 9 |
| Exponenciální koncentrace cifer A4 | Dostupná jako důsledek starší věty. Vlastní elementární důkaz může být užitečný | Shmerkin, věta 1.11, (1.6). Srov. Glasscock, Moreira a Richter, věty 2.15–2.16 a Hochman, věty 1.1 a 2.1–2.2 |
| Levný blok pro $A$ a přesná vrstva A3 + A6 + E1 | Předchozí doklad jsem nenašel. Zde je věcný kandidát na přínos | [Důkaz E, §§2–5](../E-synthesis/PROOF.md), [srovnání s literaturou](SOURCES.md), [G1 a G2](FINITE.md) |

**Uvnitř projektu** exponenciální pokles předcházel #17. Už [A, #14, §§1 a 4](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/REPORT.md) má práh $1{,}329n$ pro událost s ostrou nerovností. Na $S_r$ je $4r-4>3\cdot1{,}329r$ pro $r>4/0{,}013$, takže kvalitativní E1 již plyne. [D2, #16, §5](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/REPORT.md) využívá rezervu v témže svědkovi. E sjednocuje důkaz a kontroluje $1{,}3289n-4$ včetně rovnosti na hranici. [Samostatné D1](../E-synthesis/D1.md) do verdiktu nevstupuje. Další zpřesnění konstanty nemění otázku priority.

## Nejsilnější pokus o vyvrácení

Pro $D$ s lichým faktorem by stačila starší realizovatelná cena $w$ s $A(Dq+d)\le A(q)+w(d)$ a průměrem $\sum w(d)/(D\log_2D)<4/3$. [§1 rešerše](SOURCES.md) dokazuje implikaci a probírá i dvě cesty bez pevného bloku. [§3](SOURCES.md) kontroluje měnící se směrnici, přechod od projektované míry k celým číslům a cenu podmínění na přesnou váhu.

* **Pevné bloky.** Pro obě velké báze z Amanových vět 3–4 dává přepočet publikovaných součtů asi $1{,}47149$ a $1{,}45848$ na bit. Nezávisle na těchto součtech dokládá G2 alespoň $1{,}383$ a $1{,}378$. G2 také vylučuje všech 527 netriviálních dvojic $2^a3^b$ s $a+b\le31$. Jde o minimum přes všechna pořadí v této konkrétní konstrukci.
* **Starší pravidla podle zbytku.** G1 ohraničuje cenu zdola pro každou volbu dělitelů na modulech $6,2310,27720$, pokud použijeme uvedené ceny a přechody. U posledního modulu vychází kladná rezerva nejméně $94/10000$ **na krok** po odečtení $\tfrac43\log_2 p$ a přičtení změny potenciálu. Tím lze prověřit přímé přecenění i bez nedostupného vektoru Amanových voleb. Závěr nevylučuje dodatečnou optimalizaci s větší informací o vstupu.
* **Meze vyloučení.** V širší mřížce 14 854 základů z $2,3,5,7$ do $2^{40}$ je 14 532 přímých konstrukcí vyloučeno, [322 zbývá nerozhodnutých](replay.txt). Dílčí neúspěchy jsou zaznamenány v [protokolu](FINITE.md). Nenalezl jsem publikovaný výrok s postačující cenou pro některou z těchto 322 hodnot. Počty nejsou pravděpodobností originality. Test neomezuje všechny možné konstrukce. Konečné závěry G mají stav `COMPUTATIONALLY VERIFIED`.

Klíčový matematický krok projektu spočívá v převodu adaptivní volby dělitele na **jeden předem pevný základ**. Potenciál na 20 160 stavech dává záporný průměrný rozdíl pro vhodné akce. Pevné počty faktorů a odhad nákladů při jejich vyčerpání umožní realizaci na jediné rovnoměrné cifře. Teprve pak smí přijít změna základu u exponentů s přesným počtem jedniček. Předpokládat přímo na této vrstvě rovnoměrné přechody by byla mezera. Počet stavů nelze srovnávat jen podle velikosti, protože $20160$ nese jinou informaci o zbytku než $27720$.

## Význam a doporučený článek

**Hodnocení je příznivé, ale úzce vymezené.** Zájem spočívá v relativní větě na exponenciálně řídké množině. Předchozí globální odhad z projektu připouští dokonce všechny tyto vrstvy mezi výjimkami. Výsledek E navíc oddělí typickou cenu od hranice o řád $\log k$. Vedoucí člen horní meze $2k$ se nemění. Nevíme, zda je $A(k)$ omezené, nezískáváme nové přesné minimum, tvrzení pro všechna $k$, speciálně pro prvočíselná $k$, ani případ pevné váhy 1. Pro obecný práh se držíme pevného kompaktního intervalu hustot uvnitř $(0,1)$, pro rovnosti vyžaduje E navíc $s/n\ge0{,}3289$. Číselný počátek exponenciálního odhadu není prakticky stanoven. Mez pod 4 % od $r=883$ používá jiný důkaz B.

Doporučuji jediný rukopis s důrazem na obecné lemma o převodu pravidla se záporným průměrným rozdílem na pevné počty faktorů. Hlavní text má obsahovat úplné účtování stromů, volbu kvót, zachování rovnoměrnosti po celé historii a doplatek za selhání. Stačí jedna úplná cesta ke koncentraci a výslovná citace alternativy. Přiložit malý spustitelný ověřovač a přesný popis generování svědka. G1 a G2 slouží ke srovnání s předchůdci. Neradil bych rozšiřovat rukopis o celé prohledání mřížky ani z něj dělat druhý článek.

Před podáním by měl lidský autor sám rekonstruovat důkaz, ověřit bibliografii a převzít odpovědnost za výpočty a text. Pokud se objeví dřívější blok pod $4/3$, je nutné nárok na kvalitativní výsledek přehodnotit. Samotné posunutí desetinné konstanty bych za dostatečný důvod pro článek nepovažoval. Nově nalezený blok v pozdějším výpočtu by mohl zjednodušit důkaz, sám však nedokládá dřívější publikaci.

## Komu by dávalo smysl výsledek ukázat

| Odborník podle tématu publikace | Přesná otázka |
|---|---|
| **Kazuyuki Amano**, následně **Christopher E. Shriver** nebo **David Bevan** | Existuje starší tabulka dělitelů, argument s předepsanými počty faktorů či cena mimo pravidla G1 a G2, která na exponentu dává méně než $4/3$ na bit? |
| **Jānis Iraids a Kaspars Balodis** | Byl po původním důsledku 2 studován počet rovností, třeba v lotyšských textech nebo v neindexovaných pokračováních? |
| **Harry Altman** nebo **Joshua Zelinsky** | Existuje účinnější obecná nerovnost přímo pro $C(2^k-1)-2k$? Kterou část by považovali za přínos pro celočíselnou složitost? |
| **Michael Drmota a Lukas Spiegelhofer**, případně **Pablo Shmerkin** | Existuje přímá publikovaná formulace exponenciálního odhadu pro libovolnou cenu cifry na přesné vrstvě? Je správné použití stejnoměrnosti v parametru? |

Volbu odůvodňují jejich [konkrétní práce](SOURCES.md). Jako první bych oslovil Amana a Iraidsův okruh. Nejde o potvrzené recenzenty. Nikoho jsem nekontaktoval.

## Kam by rukopis tematicky patřil

Stav veřejných pokynů ověřen 19. 12. 2026. Pořadí vyjadřuje odborný úsudek, nikoli odhad pravděpodobnosti přijetí.

| Časopis | Vhodnost a podmínka |
|---|---|
| [INTEGERS](https://math.colgate.edu/~integers/) | Nejbližší čtenářský okruh, publikoval i práci Cordwellové a kol. [Aktuální pokyny, oddíly I–II](https://math.colgate.edu/~integers/submit.html) požadují vlastní vyprávění a veškeré formulace lidských autorů, přiznání použití AI nad rámec kontroly jazyka a potvrzení souladu. Při rozsahu zapojení AI v projektu bych před podáním ověřil přijatelnost u redakce. Dříve indexovaná verze měla přísnější znění. |
| [Contributions to Discrete Mathematics](https://cdm.ucalgary.ca/about) | Přirozená alternativa pro algoritmickou verzi s kombinatorickým důkazem a reprodukovatelným výpočtem. Přímo zde vyšla [Steinerbergerova práce](https://cdm.ucalgary.ca/article/view/62145). Z [pokynů](https://cdm.ucalgary.ca/about/submissions) nevyvozuji předběžnou přípustnost tohoto konkrétního využití AI. |
| [Bulletin of the London Mathematical Society](https://www.lms.ac.uk/publications/blms) | Ambiciózní možnost pro krátký výsledek do 20 stran, pokud bude přesvědčivý přesah obecné metody. [Pravidla LMS](https://www.lms.ac.uk/publications/policies/AI) řeší i AI při formulaci důkazů. Vyžadují plnou lidskou kontrolu, otevřený popis metod včetně role a identifikace modelů a dostupnost podkladů k výpočetnímu důkazu ve vhodném externím archivu. |
| [Journal of Integer Sequences](https://cs.uwaterloo.ca/journals/JIS/) | Tematicky příbuzný, aktuálně má moratorium na nová podání. Zmínka o roce 2027 je výhled redakce. |

Tento posudek ani texty AI z projektu nejsou rukopisem připraveným k odeslání. Nebyl podán článek ani změněn status hypotéz či hlavních výsledků.
