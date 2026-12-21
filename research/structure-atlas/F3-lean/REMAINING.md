# Rozsah a doporučené pokračování

**V důkazu samotné věty E nezůstává žádné nedokázané lemma.** Závislosti `fixed_family` a `tree_family` jsou uzavřené. K přezkoumání doporučuji především věrnost specifikace a převod mezi matematickým textem a odlišnými pomocnými odhady.

## Co tato formalizace nepokrývá

| Tvrzení nebo úkol | Vztah k formálnímu důkazu |
|---|---|
| Přesné reálné funkce $M(D),T(D),B(D),V(D)$ z §2 a ostré konstanty v tamních odhadech | `defect` a `uniform` poskytují jiné dostačující celočíselné meze. Výsledek E tyto přesnější odhady nepotřebuje. |
| Verze přípravných vět pro gramatiku $I$, ve které má jeden sčítanec vždy hodnotu 1 | `roots` a `trajectory` jsou pro běžnou složitost $C$. Přenos na jinou gramatiku vyžaduje novou definici optimálního stromu a opakování argumentů pro přípustné kořeny. |
| Každá vedlejší klasifikace z §4, zvláště charakterizace rovnosti $s(x)=C(x)$ a speciální popis remíz pro prvočíselný koeficient | Používáme $s(x)\le C(x)$, `roots` a rozklad `paths`. Přesná klasifikace těchto zvláštních případů není potřebná. |
| Kvantitativní věta B, hustoty, prvočíselní svědci a výpočetní tvrzení z jiných balíčků | `many_primes` se týká počtu různých dělitelů. Nedává svědka, který je sám prvočíslem. |
| Praktický generátor malých svědků | Parametry a minima jsou existenční. Efektivní a rozumně rychlý algoritmus by potřeboval zvláštní práci na prahových hodnotách. |
| Nezávislé ověření každého řádku původní prózy a otázka původnosti | Jádro kontroluje formální tvrzení a jejich formální důkazy. Literární priorita a přiměřenost tvrzení rukopisu vyžadují další recenzi. |

## Oddělená zadání pro paralelní oponenturu

Každá úloha může začít stejnou revizí hotového PR a používat vlastní pracovní větev. Původní důkazy zachovejte jako pevný vstup. Níže uvedené názvy souborů jsou návrhy pro budoucí práci, nikoli součást tohoto PR.

### A · Sémantika a kvantifikátory

Nový soubor `lean/scripts/AuditAtlasMeaning.lean`. Nejprve zadefinujte vlastní cílový predikát pouze nad `Expr.eval` a `Expr.ones`, včetně minimality obou stromů a podmínek $a,b,k_0>0$. Potom jej odvoďte z `tree_family`. Ověřte též obrat k rovnosti minim, nezávislost na $d_0$, vyloučení vstupu nula a plnou specifikaci v celých číslech. Výstupem má být ekvivalence a samostatný výpis axiomů.

### B · Přesnější jednotná mez a oddělení

Nový soubor `lean/IntegerComplexity/Review/Sharper.lean`. Vycházejte z `cube`, `root`, `borrow` a `Reduced`. Odvoďte ostřejší váhový odhad či přímo prahovou funkci z §2. Porovnejte podmínky s `uniform` a `sep_weight`. Zkontrolujte výjimky 1, 2, 3 a součin shodných faktorů. Při použití Mathlibu vyčleňte další projekt, aby se neměnil původní překlad. Výstupem je přesný přehled implikací, zejména podmínek vyžadovaných pro pevnou rezervu.

### C · Jiná kontrola vkládání a číslic

Nový soubor `lean/IntegerComplexity/Review/Insertion.lean`. Importujte `IntegerComplexity.Atlas.Results`. Zapište přímo vzorec (4) jako minimum množiny cen se stráží $h+v\le j$ a odvoďte jej z `insertion` při $B=\lceil S/3\rceil$ a $s(a)\le W$. Zkontrolujte zápis $r+v$ v `Full` a cenu nulového odečtu. Rekonstruujte příklad $(2,1),(3,4)$ jako výrok o všech krocích s přesným koncem od kroku 5. Vymezte každou odlišnost od §8, která se týká pořadí voleb.

### D · Reprodukce nástroji

Vlastní protokol `research/structure-atlas/review-runtime/REPORT.md`. V čisté kopii spusťte [úplnou reprodukci](REPRODUCE.md), porovnejte typy a strom důkazů s [AXIOMS.md](AXIOMS.md), otestujte negativní kontrolu. Volitelně najděte kompatibilní sestavení `lean4lean` bez úpravy hlaviček nebo důkazových termů. Rozlišujte chybu načtení, tiskárny a zamítnutí důkazu. Kontroly A–C mohou probíhat nezávisle.
