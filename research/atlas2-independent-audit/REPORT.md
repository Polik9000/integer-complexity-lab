# Atlas II · nezávislý matematický posudek

26. prosince 2026 · [PR 32](https://github.com/Polik9000/integer-complexity-lab/pull/32) · [auditovaný strom ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4](https://github.com/Polik9000/integer-complexity-lab/tree/ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4)

**Obecná exponenciální dolní mez délky stabilizace obstála.** Jde o nejsilnější potvrzený výsledek projektu Atlas II. V definici ciferné nerovnosti je nutné výslovně započítat cenu posledního kroku i tehdy, když po odebrání všech faktorů zbývá hlava 1. V samotné aplikaci je již započtena. Nalezl jsem protipříklad k doslovné zkrácené formulaci a rekonstruoval důkaz se správnou konvencí. U výsledku pro libovolně mnoho semínek jde o ruční matematický důkaz.

**Doporučení pro rozhodnutí o rukopisu** je připravit dva samostatné texty. Před předáním k vnější recenzi opravit zejména nesplnitelnou premisu v jedné formální redukci, chybnou větu o exponentech monomů, chybné tvrzení o stabilitě a zastaralé statusy. Tyto problémy nevyvracejí hlavní výsledek. Neoznačoval bych současný soubor materiálů jako celek za bezchybný nebo plně formalizovaný.

## Co bylo kontrolováno

Zdrojem je větev `research/loop` na výše uvedeném SHA. Vlastní větev `research/atlas2-independent-audit` je odvozena přímo z této revize. [První samostatný commit](https://github.com/Polik9000/integer-complexity-lab/commit/1b04bc981935a459e541c20f598cff781eb9aadd) obsahuje [první verdikty](FIRST-PASS.md) a nezávislý generátor tabulky před otevřením oddělených posudků. Některé původní poznámky obsahují komentáře starších oponentů přímo v důkazu. To omezuje zaslepení, i když jsem oddělené posudky použil až následně. Jde o další AI oponenturu, externí lidská kontrola zůstává žádoucí.

[Katalog](CLAIMS.md) pokrývá souvisle všech 107 záznamů R-0300 až R-0406 s odkazy na přesné řádky a hypotézy H-0005 až H-0016. Pozdější záznamy v tomto stromu nejsou. Verdikty hodnotí hlavní výrok každého řádku, ne každý dílčí výrok jako samostatnou jednotku.

| CORRECT | CORRECT WITH MINOR CORRECTIONS | CONDITIONAL | MAJOR GAP | FALSE | NOT VERIFIED |
|---|---|---|---|---|---|
| 74 | 18 | 12 | 1 | 1 | 1 |

Tato čísla nejsou procentem správnosti. Například samostatný chybný krok v T0036 lze vynechat zpřísněním podmínky, a proto je hlavní redukce R-0361 opravitelná. Přesto je příslušná vedlejší věta nepravdivá. Další vyvrácené hypotézy mají vlastní tabulku. Úplná evidence záznamů neznamená opakování každého historického běhu a všech variant cizího kódu.

## 1 a 2. Co je nejsilnější a proč obecná dolní mez obstála

Píšu $C(n)$ pro minimální počet jedniček, $L_j=C(3^jn)-3j$, $C_*=\min_{j\ge0} L_j$, $K$ pro první index tohoto minima a $\Delta=C-C_*$. Rozpočet defektu je $D$ a $\delta_{st}=C_*-3\log_3n$. Pro všechna reálná $D\ge9$ platí

$$3^{\lfloor D/3\rfloor-1}\le K_{\max}^{st}(D):=\sup_{\delta_{st}(n)\le D}K(n)\le2^{D+O(\log(D+2))}.$$

Pro každé pevné $r\ge2$ vznikají libovolně velká čísla $N$ s $K(N)\ge3^r$ a $\delta_{st}(N)\le3r+3$. Žádný polynom v tomto defektu tedy univerzálně nestačí. Rychlost růstu je mezi bázemi $3^{1/3}$ a 2 ve smyslu dolní a horní limity. Existence jediné přesné exponenciální báze dokázána není. Tyto meze nelze číst jako exponenciální růst v samotném $n$.

[Rekonstrukce](PROOF-CHECK.md) pracuje s libovolnou uspořádanou posloupností skupin. Používá společnou identitu pro všechny kroky. Výpůjčky v dlouhých mezerách by spotřebovaly příliš mnoho cifer. Přenosy uvnitř součtu je přitom nutné zkontrolovat ještě před odvozováním poloh jednotlivých sčítanců. Pro zpětný rozklad používám jednoznačnost malých podepsaných koeficientů a kopii každého bloku ve vyšším okně. Důkaz nepředpokládá pravdivost vyvrácené krokové podmínky (P).

Úrovně se volí postupně až po určení všech $q_i$ a společného rozestupu. Při nové úrovni je potřeba jen konečně mnoho starších podsoučinů. Poslední vnější exponent přijde až po zafixování celé hlavy. Dřívější pokles před $h$ je přípustný. Stačí, že všechny sloupce před $h$ jsou dražší než výslovný sloupec v $h$. Z toho plyne $K\ge h$, nikoli nutně rovnost. Doplňková kontrola 728 uspořádaných rozdělení v [chains.txt](chains.txt) je konečným testem.

## Další výsledky a zesílení

| Oblast | Co přijímám v kontrolované revizi | Co jsem doplnil v tomto auditu |
|---|---|---|
| Počet nestabilních čísel | R-0350 s koeficientem $e/\ln 2=0{,}1546724\ldots$, kde $e=2-3\log_3 2$. R-0351 v Leanu jen $1/(120\ln3)$. | Z W a výběru pozic vychází ruční důkaz koeficientu $1/\ln 2=1{,}442695\ldots$. Pro pokles již v prvním kroku používám zvlášť podvýběr se stabilní hlavou. |
| Místní struktura | Libovolně dlouhé intervaly obou druhů, a tedy úseky v každé aritmetické posloupnosti s kladným krokem. | Formální převod na přímo vyjádřené nerovnosti v C. |
| Věta W | $s_3(n)\le2^{\delta(n)+1}P(\delta(n))$ s explicitním faktorem řádu $D^2\log(D+2)$. Bázi 2 nelze snížit. | Kratší indukce a odhad přes valuaci dávají pro W i horní mez K faktor řádu $(D+2)\log(D+2)$ u $2^D$. |
| H-0010 | Přesné konstanty do defektu 1,98, 2,97 a 3,96, zejména $C(6746754873363660800)=122$. | Vlastní pokrytí do 4,75 a maximum $c_5=7-243+3\log_3 N_5$ pro $N_5=82024788684617382726280562119678361600$, $C(N_5)=243$. |
| T0056 | Stabilita hlav se dvěma pozicemi a příslušný lineární práh. | [AllHeads.lean](AllHeads.lean) dokazuje $F(a,(a+1)/3)\ge C_*(a)+3$ pro $a=27t+11$, $t>0$, včetně všech počtů pozic. Pro stabilní hlavu následuje při všech dost velkých k pokles rodiny hned v prvním kroku. |

Nové argumenty v pravém sloupci doporučuji před převzetím zvlášť oponovat. Nejsou součástí SHA kontrolované práce. Pro počet je přesný význam výroku následující. Pro každé $\varepsilon>0$ a všechna dost velká $X$ má dolní mez tvar $\exp((c-\varepsilon)(\ln\ln X)^2)$. Ani s větším koeficientem to nedává pevnou mocninu $X$.

**Přirozená hustota zůstává otevřená.** Horní Banachova hustota nestabilních i stabilních čísel je 1, dolní 0, také relativně v každé nekonečné aritmetické posloupnosti. H-0016 vyžaduje kladnou dolní přirozenou hustotu, což je silnější než pouhé popření $o(X)$. T0058 vymezuje nedostatečnost konkrétních metod, ne nemožnost jiného důkazu. Z konečné tabulky známe četnosti při daném horizontu. V ní nejdelší souvislý běh s prokázaným poklesem začíná u 169 866 667 a má délku 22.

## Nezávislé výpočty a formální kontrola

* Celá tabulka až do čtyř miliard vznikla znovu jiným programem se shodným otiskem. Do 20 000 ověřena i úplnou rekurencí bez ořezávání. Pro vyvrácení H-0006 jsem ji lokálně rozšířil o dalších 50 milionů hodnot.
* Přepočítal jsem i původní úroveň 44 a samostatné pokrytí s jiným parametrem. Výsledky se shodují včetně přesných konců 30 ze 34 nalezených minim prefixů. Pro vzory 12, 22, 31 a 111 zůstává pouze prefix. Minima $K=1,\ldots,8$ jsou 1, 3019, 1787, 10929, 3643, 38249, 249779 a 217697. Minima $\Delta=2,3$ jsou 683 a 166571. Minimum $\Delta=4$ je zatím v intervalu [1081079, 4721323].
* U nesledovaných posunů v závorce R-0312 zůstalo 1839 vstupů bez úplného důkazu. U T0056 jsem změnil pokrytí, ale použil původní symbolický řešič. Neopakoval jsem externí program T0009 ani každý negativní, časově omezený pokus. Přesné hranice ověření, kladné certifikáty a negativní kontroly jsou v [COMPUTATION](COMPUTATION.md).
* Čistý build Lean 4.35.0 i `leanchecker` prošly. U 243 pojmenovaných vět jsem našel pouze `propext`, `Classical.choice` a `Quot.sound`. Přeložily se i vlastní cíle, důkaz nemožnosti původní premisy a opravené implikace. [LEAN-AUDIT](LEAN-AUDIT.md) uvádí přesný rozsah. Zvláště pro dva faktory vyžaduje původní kubická věta $2q_1+1\le q_2\le2q_1n-1$. Pro obecnou exponenciální větu to nestačí.

## 3 až 6. Priorita, opravy, Lean a články

Nejlepší kandidát na původní výsledek je konstrukce pro libovolný počet semínek. Následuje kvantitativní počet a dlouhé úseky poklesů v prvním kroku. U W vidím přínos v uniformním odhadu velikosti koeficientů, ostré bázi a přesných konstantách. Samotné pokrytí je starší a některé důsledky jsou krátké. [Rešerše](ORIGINALITY.md) neprokazuje světovou prioritu.

Nejprve opravit doménu R-0359 a koncovou konvenci (N). Dále T0036, R-0386, H-0006 a záznam H-0013, která je vyvrácena. Všechna tato místa rozepisují [protipříklady](COUNTEREXAMPLES.md), [návrhy oprav](CORRECTIONS.md) a [mapa závislostí](DEPENDENCIES.md). V Leanu má nejvyšší hodnotu úplná Z, poté N*, obecná věta o cestách, součinech a výběru prahů. Druhou prioritou je nezávislý kontrolor pokrytí a konečných nerovností. Formálně potvrzená kvadratická a kubická rodina už samy vyvracejí univerzální lineární a kvadratické horní meze.

Pro první článek navrhuji oboustranné exponenciální meze $K_{\max}^{st}$. Druhý může spojit počet s dlouhými úseky nestability. [Publikační posouzení](PUBLICATION-ASSESSMENT.md) odděluje nezbytné argumenty od doplňků a navrhuje, kdy by měl smysl další článek o W.

## 7. Nejpřínosnější další otázky

1. Existuje limita $\ln K_{\max}^{st}(D)/D$ a je rovna $\ln(3)/3$? U konkrétní rodiny zkusit odhadnout skutečný stabilní defekt oběma směry.
2. Lze na dost početné rodině dosáhnout jediného vhodného bodu s lineárním prahem? Stačí řešit stabilní hlavy. H-0015 je silnější cíl, než potřebuje počítací argument.
3. Je $\sup_n(\log_2s_3(n)-\delta(n))$ konečné? Pokud ano, je rovno limitě $c_\infty$ z R-0406? Určení $c_5$ tuto otázku nerozhoduje.
4. Má $U$ přirozenou hustotu, případně kladnou dolní hustotu? Oddělit chování prvního kroku od dlouhých odkladů bez poklesu. U modelu relativního defektu je potřeba kontrolovat také podíl čísel v příslušném pásmu.
5. Jaký je skutečný růst nejmenšího svědka zadaného vzoru? Konkrétní dosažitelný test je uzavření konce u 1081079 a zúžení intervalu pro $\Delta=4$.

[Reprodukční příkazy a index všech příloh](README.md)
