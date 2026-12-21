# Atlas C • Které posloupnosti úspor jsou možné?

**Každou konečnou posloupnost úspor lze předepsat přesně, včetně nul mezi poklesy.** Pro každou posloupnost vychází nekonečně mnoho vstupů nedělitelných třemi. Důkaz pokrývá také všechny následující kroky. Jde o výsledek po experimentální fázi, který potřebuje nezávislou matematickou kontrolu.

Zde $C(n)$ označuje nejmenší počet jedniček ve výrazu z 1, součtů a součinů. Normalizovaná cena
$$L_j(n)=C(3^j n)-3j$$
nemůže růst, protože další faktor 3 stojí tři jedničky. Nakonec se ustálí. Označme $C_*(n)$ její konečnou hodnotu, $K(n)$ první index s touto hodnotou a $\Delta(n)=C(n)-C_*(n)$. První přísný pokles a poslední přísný pokles mohou nastat v různých krocích.

## Věta E • PROVED, k nezávislé oponentuře

Pro každou posloupnost nezáporných celých čísel $d_1,d_2,\ldots$, v níž je pouze konečně mnoho nenulových členů, existuje nekonečně mnoho kladných celých $n$ nedělitelných třemi, pro která
$$
 L_{j-1}(n)-L_j(n)=d_j \quad\text{pro všechna }j\ge1.
$$
Například lze žádat úsporu jedné jedničky ve druhém kroku, čtyř v pátém a nulovou ve všech ostatních. Pak $K=5$ a $\Delta=5$. Také každá dvojice kladných hodnot $K,\Delta$ je dosažitelná jediným poklesem. Počáteční cenu si nevolíme. Lze navíc požadovat libovolně mnoho různých prvočíselných dělitelů vstupu.

[Úplný důkaz E](PATTERNS.md) z 21. prosince řeší hypotézu z [prvního reportu](https://github.com/Polik9000/integer-complexity-lab/blob/5b1aa2a54661a3bea475b8d8a735b13846f4a310/research/structure-atlas/C-patterns/REPORT.md). Pro jediný pokles stačí první dva oddíly. Místo předpokladu o výskytu stabilních prvočísel používám čísla $a=3^\ell+c$, pro něž každý netriviální rozklad na součin stojí příliš mnoho i při stabilních cenách. U více poklesů se nová úspora vkládá před již zkonstruovanou posloupnost. Podstatný je vzorec (4). Z dosavadních cen $C(3^v a)$ se zachovají jen nová minima, a při čekání q kroků se proto velikost zděděného poklesu zmenší o $3q$. Konstrukce tuto ztrátu předem započítá. Závěr je analytický a nezávisí na tabulkách.

## Věta B • nezávislá konstrukce po větě A a odhad velikosti (PROVED)

Pro každá celá $h,G\ge1$ existuje nekonečně mnoho kladných celých n takových, že
$$
 L_0(n)=\cdots=L_{h-1}(n),\qquad L_h(n)\le L_0(n)-G.
$$
Zejména jsou $K(n)$ i $\Delta(n)$ současně neomezené. Na vhodné nekonečné posloupnosti jsou obě veličiny alespoň řádu $\log\log n$. Jde o odpověď na část [Altmanovy otázky 2.5](https://arxiv.org/pdf/1606.03635) o omezenosti, v [časopisecké verzi](https://math.colgate.edu/~integers/s45/s45.pdf) otázky 2. Hustotu nestabilních čísel tím neurčujeme.

**Příklad mechanismu.** Pro $n=71\cdot3^{10}+8=4\,192\,487$ dává atlas tento výřez.

| j | $3^j n$ | Cena | Normalizovaná cena |
|---:|---:|---:|---:|
| 0 | 4 192 487 | 48 | 48 |
| 1 | 12 577 461 | 51 | 48 |
| 2 | 37 732 383 | 52 | 46 |
| 3 | 113 197 149 | 55 | 46 |
| 4 | 339 591 447 | 58 | 46 |

V druhém kroku je $9\cdot8=72=71+1$. Lze tedy použít $71(3^{12}+1)+1$. Cena tohoto výrazu je $14+36+1+1=52$. Přesnost minima pro tento příklad zajišťuje úplná tabulka. Poslední dva řádky samy nevylučují pozdější pokles.

### Jak fungují důkazy A a B

1. [Věta A](RIGIDITY.md) využívá nerovnost $s_3(n)\le2^{\delta(n)/\delta(2)}$, kde $s_3$ je trojkový ciferný součet a $\delta(n)=C(n)-3\log_3n$. Při omezeném defektu mají v optimálním součinu oba činitelé omezený počet trojkových jednotek. Při roznásobení a přenosech nepřekročí žádná z nich libovolně dlouhou mezeru mezi dvěma skupinami číslic.
2. Pro pevná $a,b>0$ tak u $a3^k+b$ pro dostatečně velké k každý optimální součet odebírá nejvýše b a menší činitel každého optimálního součinu dělí b i $a3^k$. Z toho plyne konečná rekurence pro cenu i všechny těsné kořeny. Je-li $a=p>3$ prvočíslo a $b<p$, výsledek se zjednoduší na $3k+C_*(p)+s_3(b)$.
3. Zvolíme $b=\lceil p/3^h\rceil$. Před krokem h zůstává $3^j b<p$ a trojkový ciferný součet se nemění. V kroku h se nabízí $p(3^{k+h}+1)+(3^h b-p)$. Zbytek je malý. [Důkaz B](THEOREMS.md) pomocí čtvrtého momentu číslic a prvočíselné věty najde vhodná p. Nepotřebuje předpoklad, že p je stabilní. Parametry p,b se fixují před volbou dostatečně velkého k.

## Další výsledky a jejich meze

| Výsledek | Co přesně plyne |
|---|---|
| [C • předepsaný sčítanec](THEOREMS.md) | Pro pevné t existuje nekonečně mnoho složených $n>2t$ s jediným optimálním kořenem $t+(n-t)$ právě tehdy, když t nemá žádný optimální součet. Patří sem t=1 i libovolně velké mocniny tří. |
| [D • omezení na přírůstky](THEOREMS.md) | Povolíme-li vedle násobení pouze přičítání 1, rozdíl stabilních cen je neomezený. U $N_k=73\cdot3^k+79$ vycházejí pro všechna dost velká k a všechna $j\ge0$ ceny $3(k+j)+19$ a $3(k+j)+20$. Potřebná jednotnost v j je samostatné lemma. |
| [Další důsledky B](THEOREMS.md) | Pro každé pevné $d\ge2$ je $C(n)-C(dn)$ shora neomezené. Tím vychází nekonečnost OEIS A380464. Sousední propady u $3^k$ jsou také neomezené. Tento kvalitativní závěr lze získat už ze známé teorie nízkého defektu. |
| [E • sousední čísla](PATTERNS.md) | Každá celá hodnota $g\ge-1$ nastává nekonečně často jako $C(m-1)-C(m)$. |
| [Graf rozkladů](TRANSFER.md) | U každého $230\cdot3^j$ jsou 2 a 5 optimální činitelé, ale 10 není. Zde se používá publikovaný výsledek o stabilitě. |
| [H-0003 a certifikáty](TRANSFER.md) | Přesná rovnost vynucuje první ztrojnásobení bez úspory i pro alternativní optimální dělitele vybraných součinů. Žádné vyvrácení H-0003. Krátký celočíselný test zvýšil základní logaritmickou dolní mez u 372 301 z 999 999 čísel od 2 do milionu. |

### Co ukázalo oddělené testování

[Registrace před testem](https://github.com/Polik9000/integer-complexity-lab/commit/7e7f6e03a083743d9b3bb4122437b2b2280c2c0e) • [data s jmenovateli](MEASUREMENTS.md) • [nejmenší protipříklady](COUNTEREXAMPLES.md).

- **Kořeny.** Na odložených číslech 200 001 až 1 000 000 předpověděla rekurence cenu v 495 z 640 případů a cenu i celý seznam kořenů v 370 z 640. V předem zvolené části $b\le8$ šlo o 62 ze 64 úplných shod. U 478 960 vyšla správná cena, přesto předpověď vynechala devět násobných rozkladů.
- **První úspora.** V odloženém pásmu končícím na 400 milionech bylo u malých prvočísel 13 z 26 úspěchů pro první krok a 2 ze 4 pro druhý krok, pokud předpověď vyžadovala kladný zisk a správnou předchozí cenu. Pro třetí krok nebyl žádný takový případ. Napříč tabulkou se u 14 počátečních čísel nedělitelných třemi první úspora objevila až v šestém kroku.
- **Dodatečné hledání podle literatury.** Z 9 876 542 vstupů nedělitelných třemi s alespoň třemi pozorovatelnými přechody má 27 současně doloženo $K(n)\ge3$ a $\Delta(n)\ge3$. Nejmenší zachycený vstup je 1 150 763. U 1 377 359 je dokonce $K(n)\ge4$. Jde o dolní meze v [samostatné tabulce](data/joint.txt).
- **Mez platnosti důkazu.** Ve vzorci (4) věty E nelze vynechat požadavek na dostatečně velký koeficient. Při $a=79$, $t=53$ dává výpočet posunů $6,6,4$ místo $6,6,6$. Příčinou je $9\cdot44=79\cdot5+1$. Jde o [protipříklad k zesílení](COUNTEREXAMPLES.md), který přetrvává i pro libovolně velké k při tomto pevném a.
- **Prvočíselné vstupy.** V [dodatečném průchodu](MEASUREMENTS.md) se z 30 různých začátků posloupností končících kladnou úsporou objevilo 29 u prvočísel a 27 u složených čísel. Jediný vzor chybějící u prvočísel, $(0,4)$, se objevil u 40 324 589. Další krok je mimo dosah tabulky. Zde se počítají jen známé začátky, žádný konečný počet nul nedokazuje stabilitu.
- **Rodina 73.** Žádný ze 14 dostupných exponentů ještě nedává předpovězenou asymptotickou cenu. Samotnou běžnou cenu pro velká k už oznamuje Arias de Reyna. Zajímavý je přechod ke stabilním cenám a druhé sadě povolených operací. Přesný počátek platnosti ani stabilitu při k=21 práce neurčuje.
- **Výběr dat.** Všech 4 275 220 kořenových dvojic do milionu je z úplné databáze. Pro velkou souvislou vrstvu se používá cena a čtyři příznaky. Jednotlivé vyšší rozklady se dopočítávají pouze pro uvedené výběry. V řídkém archivu se použilo 606 nezávisle přijatých minim, z toho 282 nad 400 milionů. U žádného řídkého seznamu se z pouhé absence kořene nic nevyvozuje.

## Co musí projít oponenturou

**Doporučuji samostatnou fázi Atlas D před sloučením i před tvrzením o původnosti.** Největší důkazní váhu má rozdělení roznásobených ciferných jednotek, jednotná mez stabilizace a přechod od vážených součtů k přesnému vzorci (4) ve větě E. U samostatného odhadu velikosti ve větě B je třeba prověřit i výběr prvočísel. [Rešerše](SOURCES.md) našla výslovný odkaz na připravovanou práci Altmana a Ariase de Reyny o $q3^k+r$. Její plné znění jsem nedohledal. Priorita obecného vzorce je nevyjasněná. Topologický závěr o množinách H a K je oddělený a podmíněný převodem v citované práci.

**Nejsilnější zbývající hypotéza** požaduje, aby se každá předepsaná posloupnost z věty E vyskytovala také u nekonečně mnoha prvočíselných vstupů n. V důkazu neumím zaručit prvočíselnost výsledného n. [Tři další otázky](NEXT.md) • [statusy](CLAIMS.md) • [reprodukce](README.md).
