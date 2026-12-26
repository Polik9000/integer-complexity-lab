# Publikační posouzení

Hodnocení stromu `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Doporučuji připravit **dva rukopisy**. První je prioritní. Před vnějším rozesláním bych provedl opravy a samostatnou lidskou kontrolu popsanou níže. Tento posudek žádné rozeslání ani uveřejnění neiniciuje.

## 1. Délka stabilizace při omezeném stabilním defektu

Hlavní výrok bych formuloval pro reálné $D\ge9$ a $K_{\max}^{st}(D)=\sup_{\delta_{st}(n)\le D}K(n)$.

$$3^{\lfloor D/3\rfloor-1}\le K_{\max}^{st}(D)\le 2^{D+O(\log(D+2))}.$$

To určuje řád logaritmu extremální funkce a vyvrací každou polynomiální horní mez. Dolní mez nepotřebuje prvočíselnou hypotézu, výpočet tabulky ani předpoklad o typickém chování. Lze ji realizovat libovolně velkými čísly při každém pevném počtu semínek. V horním směru lze zařadit jako pomocnou větu W a ukázat kratší důkaz odhadu přes valuaci koeficientů. Zpřesnění z auditu nejdřív samostatně zkontrolovat.

**Navržené pořadí textu**

1. Definice celočíselné složitosti a stabilního konce. Přesný výčet potřebných předpokladů kvalitativní afinní věty. Výslovný odkaz na závislost na starším rukopisu o poklesech, případně úplný důkaz použité části.
2. Vlastní horní odhad přes Altmanovu konstrukci. Dát čtenáři parametr $\alpha$ i důkaz uniformity při $\alpha\to1$.
3. Dvě semínka jako úvod k problému dělitelů. Následuje plný důkaz pro všechny konečné počty semínek. Odlišit cenu cesty, cenu součinu a ztrátu každé skupiny.
4. Samostatná věta Z s formulací přes nezáporné $X_t$, oddělené zacházení s přenosy a výpůjčkami a vysvětlení, proč se vždy účtuje poslední člen. Přidat příklad z COUNTEREXAMPLES do poznámky za definicí.
5. Optimalizace celočíselných parametrů a otázka přesné exponenciální rychlosti. Kubickou formalizaci uvést jako nezávislou kontrolu omezeného případu.

Nejsilnější indicie původnosti se týká právě obecné konstrukce. Samotná neomezenost $K$ i současná neomezenost s $\Delta$ jsou již v předchozí fázi projektu. Kvadratický a kubický důsledek nedoporučuji oddělovat do dalších článků. Hlavní riziko recenze je případné ztotožnění ručního přechodu na všechny skupiny s hotovou formalizací dvou faktorů.

## 2. Kolik je nestabilních čísel a jak se vyskytují v intervalech

Hlavními výsledky jsou R-0350 a existence libovolně dlouhých intervalů nestability už při prvním kroku. Doplnit stabilní intervaly a důsledek pro každou aritmetickou posloupnost. Vysvětlit, že přirozená hustota zůstává otevřena. Při zařazení W lze usilovat o silnější formulaci z PROOF-CHECK

$$\liminf_{X\to\infty}\frac{\ln\#\{n\le X:C(3n)<C(n)+3\}}{(\ln\ln X)^2}\ge\frac1{\ln2}.$$

Tento poslední tvar vyžaduje i argument se stabilním podvýběrem. Není součástí ověřeného znění R-0350 nebo R-0351. K samostatné oponentuře předat zejména důkaz uniformity prahu při rostoucím $r$, oddělení poslední pozice a přechod od poklesu někdy k poklesu hned. Konzervativní verze s $e/\ln 2$ má vlastní doložený důkaz. Vysvětlení bariéry R-0319 vázat vždy na starý separační práh.

Publikační zajímavost spočívá ve spojení asymptotického počtu s čistě lokálním extrémem. Podmíněné redukce na mocninný počet bych zkrátil na jednu, s opravenou doménou a jasným otevřeným předpokladem. H-0013 lze použít jen jako příklad toho, že přesná hodnota prahu je citlivá na malé hlavy.

## Možný třetí výstup

Pro větu W, její ostrou bázi a optimální konstanty na intervalech defektu lze uvažovat o samostatné početní práci, pokud bude mít veřejně kontrolovatelný malý certifikát úplnosti a horních mezí pro všechny listy. Zatím bych dal W do první práce, přesné konstanty do dodatku a kód s tabulkou do reprodukční přílohy. Zda existuje obecná aditivní konstanta a zda jí může být $c_\infty$, je podstatně silnější otázka. Při důkazu by se samostatný článek vyplatil.

Náklady na sestavení tabulky, samotný počet agentů nebo počet záznamů v registru nejsou měřítkem originality. Pro přehled autorům ponechat doložitelnou historii AI a lidské kontroly, v rukopisu oddělit literární věty, vlastní analytické argumenty, počítačové důkazy a hypotézy. Dohledané zdroje a omezení rešerše jsou v [ORIGINALITY.md](ORIGINALITY.md).
