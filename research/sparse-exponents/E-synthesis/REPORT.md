# Kdy je Balodisova mez pro Mersennova čísla těsná?

**Závěrečná syntéza E · RQ-9 · 19. prosince 2026**

**Podíl rovností na vrstvě délky $3r$ a váhy $r$ klesá exponenciálně.** Mimo exponenciálně malý podíl lze proti binární ceně ušetřit více než $133r/10000$ jedniček. Pro každé celé $r\ge883$ máme navíc samostatnou, číselně použitelnou mez pod 4 %. Rozhodnutí je **PUBLISHABLE CANDIDATE** pro jeden článek k externímu posouzení.

[Jedna strana pro recenzenta](SUMMARY-FOR-REFEREE.md) · [Úplný důkaz](PROOF.md) · [Mapa tvrzení a jejich závislostí](CLAIMS.md) · [B a hypotézy projektu](COMPLEMENTS.md) · [Prameny a originalita](SOURCES.md) · [Reprodukce](REPRODUCE.md) · [Návrh článku](ARTICLE.md)

## 1. Přesná odpověď

$C(m)$ je minimum počtu listů 1 v konečném stromu výrazu pro $m$ s operacemi $+$ a $\times$. Žádné sdílení podstromů, odčítání, dělení ani mocnění za jednotkovou cenu. Pišme $M_k=2^k-1$ a $A(k)=C(M_k)-2k$. Pro $k\ge2$ má exponent délku $n=\lfloor\log_2 k\rfloor+1$ a váhu $s=H(k)$ včetně první jedničky. Známá Balodisova mez je $A(k)\le B(k)=n+s-4$. Všechny pravděpodobnosti níže jsou rovnoměrné na **přesné** vrstvě

$$
 S(n,s)=\{2^{n-1}\le k<2^n:H(k)=s\},\qquad \#S(n,s)=\binom{n-1}{s-1}.
$$

**Věta A se zpřesněním D2.** Pro každý pevný neprázdný uzavřený interval $I\subset(0,1)$ existují $\gamma_I>0$ a celé $n_I$ tak, že pro všechna celá $n\ge n_I$ a $1\le s\le n$ s $s/n\in I$ platí

$$
 \Pr_{S(n,s)}\{A(k)\ge13289n/10000-4\}\le e^{-\gamma_I n}.
$$

Je-li navíc $s/n\ge3289/10000$, rovnost $A(k)=B(k)$ patří do této události **včetně levého kraje**. Mimo výjimku je úspora větší než $s-3289n/10000$. Pro menší hustoty samotné srovnání s tímto prahem rovnosti nevylučuje. Stejnoměrnost u hustot blížících se nule či jedné není doložena.

Pro celé $r\ge1$ označme $S_r=S(3r,r)$, $U(k)=2k+4r-4$, $E_r=\#\{k\in S_r:C(M_k)=U(k)\}$. Jelikož $4-3\cdot13289/10000=133/10000$, existuje $c>0$ tak, že pro všechna dost velká $r$

$$
 \boxed{\displaystyle
 \frac{E_r}{\binom{3r-1}{r-1}}\le
 \Pr_{S_r}\{C(M_k)\ge U(k)-133r/10000\}\le e^{-cr}.}
$$

Tím je $E_r/\#S_r\to0$. Mimo výjimky dosahuje úspora alespoň $\lfloor133r/10000\rfloor+1$ listů. Levnější strom vylučuje rovnost pro skutečné minimum. Neúspěch konkrétního postupu minimalitu nedokazuje.

**Stav důkazu.** Matematická implikace je `PROVEN` a její jediný konečný vstup `COMPUTATIONALLY VERIFIED`. Vstup byl přepočten. Cílová limita i rychlost jsou doloženy bez otevřené hypotézy. Velikost $c$ ani praktický začátek exponenciální nerovnosti zde nevyčíslujeme. Výstup vznikl pomocí AI. Neproběhlo nezávislé lidské recenzní řízení ani formální verifikace v Lean.

## 2. Rozhodující argument a námitky D2

1. **Strom a cena.** Rozklady geometrických součtů pro $p=2,3,5,7$ platí s $p-1$ plně zaplacenými kopiemi $2^q$. Dávají $A(pq+d)\le A(q)+a_p+d$ pro $q\ge1$, $0\le d<p$ a $a_p=1,2,3,4$ v uvedeném pořadí. Binární přípona přenese každou přísnou úsporu na předponě délky alespoň dvě.
2. **Ověřený konečný vstup.** [Přepočet E](verify.py) znovu vytvořil všech 20 160 stavů A. Změnu z původního prahu $A(k)>1329n/1000$ ověřuje přímo pro $13289/10000$ bitovými délkami celých mocnin. Nejmenší rezerva v celočíselné nerovnosti [§2 důkazu](PROOF.md) činí 178 ve stavu 16667. Po vydělení a sečtení máme vůči nové sazbě očekávaný rozdíl nejvýše $-t/160000+8$ za $t$ kroků.
3. **Jeden pevný základ.** Předepsané počty faktorů tvoří společný základ $D$ s lichým prvočinitelem. V rovnoměrné cifře se při každé povolené historii přesně realizuje pomocný řetězec. Přičteme cenu zbývajících faktorů i cenu náhradního pořadí při překročení kvóty. Výsledkem je realizovatelná cena $w$ s průměrem $\mu<(13289/10000)\log_2 D$. Na exponentu předepsané váhy se zákon řetězce nikde nepředpokládá.
4. **Přesná váha.** Pro pevné $D$ se průměr $w$ přes pozice exponenciálně soustředí u $\mu$. [§4 důkazu](PROOF.md) používá Fourierovy součty a postupné podmiňování od vyšších bitů. Teprve poté omezíme binomický pokus na přesný počet $s-1$ jedniček za vedoucí jedničkou. To stojí faktor nejvýše $n$. Kladná rezerva na každou cifru nakonec překoná cenu vedoucího podílu i konstantu 4. To odůvodňuje neostrou nerovnost uvnitř výjimečné události.

**Oprava A, verdikt D2 `ACCEPT MINOR CORRECTIONS`.** Původní Python při načtení CSV jen vypisoval krajní hodnoty potenciálu. Změna jediného řádku pro stav 23 zvýší rozpětí ze 74 655 na 1 031 476, přičemž všechny lokální nerovnosti stále procházejí. To znemožňuje zdůvodnit chybu 8 pouhým úspěšným návratem programu. Kanonická tabulka je v pořádku. [Patch](fix-certificate.patch) vyžaduje rozpětí ostře pod 80 000 a přidává pátou negativní kontrolu. [Regresní test](regression.py) reprodukuje původní přijetí, po opravě odmítá mutaci i přesnou hranici a přijímá 79 999 i společný posun všech hodnot. Generované CSV je po opravě bajtově totožné.

Soubor `certificate.py` vznikl až v A. Proto je oprava připravena jako aplikovatelný diff proti zadané revizi #14 a otestována na dočasné kopii. Větev A zůstala beze změny. Vlastní přepočet E kontrolu rozpětí už provádí. Původní ověřovač v Node.js odmítl mutaci díky pevnému intervalu hodnot.

## 3. Samostatný výsledek B a hranice závěrů

**Verdikt D2 `ACCEPT`.** [Odvození obou lemmat a číselných mezí](COMPLEMENTS.md) odděluje čtyři různé otázky.

| Otázka | Výsledek |
|---|---|
| Kolik úspor skutečně našly dvě rodiny výrazů? | Pro $r=3,4,5,6$ bez archivu po řadě 0, 23, 199, 1 582. S archivními počátky 25, 152, 939, 5 895. Zbývá $E_r\le3,13,62,293$. Jde o výpočetně ověřené horní meze. Trend je `OBSERVATION`. |
| Co platí od konkrétního $r$? | Přenos z předpon délky 138 dává **$25E_r<\#S_r$ pro všechna celá $r\ge883$**. D2 snížilo 1000 na 883. Přepočet E přes všech 138 vah potvrzuje, že tatáž horní mez je při 882 ještě nad $1/25$. Skutečný podíl při 882 může být nižší. |
| Co přidá nekonečné pokračování? | Pro strom uzavřený na předpony dává první lemma rovnost limsup podmíněných podílů s hmotností nekonečného přežití. Obecná záměna za limitu má protipříklad. Pokračování B s jedním podílem dává samostatně $\limsup E_r/\#S_r<38715/10^6$. Tento výpočet nedává číselný počátek exponenciální věty. |
| Kdy je omezení počtu ztrojení překážkou? | Pro pevné celé $K\ge0$ a strop $K+(H(v)-1)/10000$ měřený na předponě $v$ hned po posledním ztrojení má neúspěch v obou rodinách kladnou limitu. Při stropu $g(r)\to\infty$ až v cíli má neúspěch stejnou limsup jako v neomezené rodině s archivem. |

**Podmíněný a otevřený krok B.** Vezměme vedoucí jedničku a další bity nezávislé s pravděpodobností jedničky $1/3$. Skoro jistá úspora na nějaké předponě v neomezené rodině s děliteli 2 a 3 a archivními počátky by stačila pro nulovou limitu. Tato vlastnost konkrétní rodiny zůstává otevřená. Kladná četnost neúspěchů v omezené rodině nedává dolní mez na $E_r$. Pro všechny legální stromy otázku řeší §1 i s rychlostí. Tak se vysvětluje zdánlivý nesoulad úvodu B a závěru A.

**Co ukázal kratší test.** Ze 93 horních cen pro indexy 35 až 127 bylo přísných 87. Již v délce šest lze pro rovnost ponechat jen předpony 32, 33, 34. Jejich limitní hmotnost na $S_r$ je $(2/3)^5+2(1/3)(2/3)^4=64/243$. Pevný test sám nulovou limitu nedává. V E nevzniklo žádné nové přesné minimum.

## 4. Hypotézy projektu a oddělený výsledek D1

* **H-0004.** [Samostatná kontrola momentů](COMPLEMENTS.md) potvrzuje z EXP-0009 odhad $T(X)=\#\{2\le k\le X:A(k)=B(k)\}=O(X^{299/300})$. Sjednocení všech $S_r$ do $X$ má samo velikost $O(X^{\log_2 3-2/3})$ s menším exponentem. Globální mez by tedy připouštěla rovnost na každém $S_r$. Ani posun jediného prahu u původního bloku s průměrnou cenou přes 1,430 na bit tuto mezeru neuzavírá. V opačném směru §1 dává s binomickými ocasy nějakou globální mocninnou úsporu bez záruky konkrétního exponentu $299/300$.
* **H-0003.** Pro $k=2^j$ je $s/n=1/(j+1)$. Obecná rovnost $C(M_{2^j})=2^{j+1}+j-2$ pro $j\ge1$ zůstává `CONJECTURE`. Ani jedna z hustotních vět ji nerozhoduje.
* **[D1](D1.md) je `UNVERIFIED`.** Návrh se sazbou $166/125$, hustotou od $41/125$ a úsporou přes $2r/125$ používá jiný potenciál a jiný důkaz. Ověřena je shoda souboru mezi slepou verzí a #16. Audit D2 se vztahuje na A a B. Silnější číslo D1 nepoužívá žádný přijatý závěr ani návrh článku.

## 5. Originalita a rozhodnutí o článku

Balodisova mez, smíšené základy, optimalizace pořadí faktorů i rozhodování podle zbytku mají předchůdce. [Srovnání pramenů](SOURCES.md) rozlišuje cenu čísla a cenu přebytku na exponentu. Dva konkrétní Amanovy součty ani po přecenění nepřekonají $4/3$. Důležitou opravu posouzení novosti přináší D2. **Celé lemma o cifrách** včetně exponenciální rychlosti a stejnoměrnosti lze odvodit ze Shmerkinovy věty 1.11. Elementární důkaz souvisí s Hochmanovými metodami. Jakmile máme levný blok, pro pouhou limitu stačí také výsledek de la Bretèche, Stolla a Tenenbauma a následný přechod přes pevnou předponu.

Za možný vlastní přínos považuji **převod pravidla dělení exponentu na pevný blok s prokázanou průměrnou cenou pod $4/3$ a jeho použití pro skutečné rovnosti při přesné váze**. Změny konstant $1{,}329\to1{,}3289$ a $1000\to883$ jsou zpřesnění z týchž dat. Samy článek neodůvodňují. Srovnání bylo omezeno na předaný okruh zdrojů. Původní text Mauduita a Sárközyho se nepodařilo načíst. Podmínky jejich věty jsem ověřil v přesném převzetí v pozdějším článku. Priorita zůstává neověřená.

**PUBLISHABLE CANDIDATE.** [Návrh článku](ARTICLE.md) obsahuje pracovní název, abstrakt, šest oddílů a výpočetní přílohu. Jediný rozhodovací test je vyžádat při odborném posouzení konkrétní starší důkaz stejného jádra nebo dřívější realizovatelný blok pro $A$ s lichým faktorem a cenou pod $4/3$, který už s teorií cifer stačí. Pokud zbude jen lepší konstanta, samostatný článek uzavřít jako `PAUSE/CLOSE`. Jinak doporučuji lidskou matematickou recenzi. Na toto srovnání dává smysl jeden pracovní den, při příznivém výsledku další dva až tři na rukopis. Po dvou pokusech bez nového argumentu práci na překážce zastavit. Článek nebyl nikam odeslán.

## 6. Neměnné vstupy, rozsah práce a kontrolní běh

| PR a původ | Ověřený vrchol | Rozhodující dokumenty |
|---|---|---|
| [#13](https://github.com/Polik9000/integer-complexity-lab/pull/13), společný základ | `536c5ddab793c271b338a2e0a3aad023664e9319` | [§7](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/research/2026-12-18-mersenne-rank-cs.md) · [RQ-9](https://github.com/Polik9000/integer-complexity-lab/blob/536c5ddab793c271b338a2e0a3aad023664e9319/RESEARCH_QUESTIONS.md) |
| [#14](https://github.com/Polik9000/integer-complexity-lab/pull/14), A | `5209806eee480e0d86f4a0b855612caebd8df7e5` | [Závěr](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/REPORT.md) · [Blok](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/BLOCK.md) · [Cifry](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/DIGITS.md) |
| [#15](https://github.com/Polik9000/integer-complexity-lab/pull/15), B | `8bdfa203a14f51c1e2320ca29714ac12f4453423` | [Závěr](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/REPORT.md) · [Přenos](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/TRANSFER.md) · [Překážka](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/BARRIER.md) |
| [#16](https://github.com/Polik9000/integer-complexity-lab/pull/16), D | `8554515335f5cca3c240f685e500edfce37fe4ac` | [D2](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/REPORT.md) · [Prameny](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/SOURCES.md) · [D1](https://github.com/Polik9000/integer-complexity-lab/blob/8554515335f5cca3c240f685e500edfce37fe4ac/research/sparse-exponents/D-referee/BLIND.md) |

Při kontrole byl #13 otevřený na větvi `research/mersenne-root-certificates` šest commitů před `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. A, B a D byly otevřené a měly postupně 9, 11 a 8 commitů nad společným základem bez divergence. Větev `research/sparse-exponents-e-synthesis` byla založena přímo na uvedeném #13 a její PR směřuje do větve #13. Změny E jsou omezeny na `research/sparse-exponents/E-synthesis/`. Žádné sloučení, změny jiných větví ani změny centrálních statusů. Stav důkazů v [mapě tvrzení](CLAIMS.md) je hodnocení této syntézy.

Z kořene větve E lze jediný konečný vstup hlavní věty znovu vytvořit bez stažení dalších větví.

```bash
python3 -I research/sparse-exponents/E-synthesis/verify.py
```

[Úplný běh](reproduce.py) nad [21 ověřenými soubory](inputs.txt) skončil [výsledkem PASS](replay.txt) za 42,0094 s CPU. Nejvyšší RSS jednoho potomka bylo 162 208 KiB. Zahrnuje opravu, výpočet A, všech 13 testů B, kontrolu D2, 7 382 řádků a 2 479 710 přechodů. [Návod, časy, otisky, odkazy na kód a data](REPRODUCE.md) odděluje lokální běh nad exportem z GitHubu od připravené varianty pro klon. Celorepozitářový `pytest` v místním prostředí chyběl. Nebylo spuštěno nové hledání minim ani opakování dolních certifikátů.
