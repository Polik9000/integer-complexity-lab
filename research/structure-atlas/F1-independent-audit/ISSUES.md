# F1 — seznam nálezů

**Předmět:** Atlas E, `PROOF.md` a doprovodné soubory @ `6dfb0af` (PR #27).

**Závažnost:**

* *kritická* = věta E neplatí nebo není dokázána;
* *vysoká* = mezera v důkazu, kterou nejde zaplnit rutinně;
* *střední* = správné, ale pro lidskou recenzi nedostatečně zapsané, nebo procesní či evidenční riziko;
* *nízká* = formulace a drobnosti.

**Výsledek:** žádný kritický ani vysoký nález. F1-01 až F1-10 vznikly ve slepé fázi 1 (`BLIND.md`,
commit `86c76a7`). F1-11 až F1-14 vznikly ve fázi 2. U každého nálezu je navržena nejmenší oprava.

## Přehled

| ID | Závažnost | Typ | Místo | Krátce |
|---|---|---|---|---|
| F1-01 | střední | rigor | PROOF §4, §6 | pojem „cesty“ a identita podél cesty nejsou formálně zavedeny |
| F1-02 | střední | rigor | PROOF §3 | argument přenosů v separaci je jedna věta |
| F1-03 | střední | prezentace | celý PROOF | přetížené symboly |
| F1-04 | střední | evidence | PROOF hlavička, CLAIMS C17 | „PROVEN“ bez lidské kontroly |
| F1-05 | nízká | interpretace | §3–§8 | prahy jsou astronomické; realizace nejsou ověřitelné výpočtem |
| F1-06 | nízká | rigor | PROOF §8.2 | poziční invariant číslic je jen naznačen |
| F1-07 | nízká | formulace | PROOF §2 | „expansion by tight product roots“ je nejednoznačné |
| F1-08 | nízká | rigor | PROOF §6 | implicitní $S\ge1\Rightarrow a\ge3t$, $t<2a$ |
| F1-09 | nízká | rozsah | PROOF §3 | tvrzení o remízách není pro E potřeba |
| F1-10 | nízká | rigor | PROOF §5 | „$a\nmid3^{j-h}(a+1)$“ pokrývá jen část případů |
| F1-11 | střední | proces | PROOF §3, §8 | části nové v E auditoval nezávisle jen F1 |
| F1-12 | střední | priorita | PRIORITY, REPORT E | věta A pravděpodobně spadá do ohlášené práce Q |
| F1-13 | nízká | interpretace | ALTMAN-QUESTION, budoucí abstrakt | rozsah odpovědi na Altmanovu otázku |
| F1-14 | nízká | erratum F1 | `BLIND.md` §9 | překlep v mém slepém posudku |

---

## F1-01 — neformální pojem cesty (střední, rigor)

**Místo.** PROOF §4 (horní mez v (1), „pure paths“, odhad prvního nečistého násobitele) a §6
(klasifikace cest a identita $3^{j-h}(a+t)=a3^ry+\sum_i3^{r_i}x_i$).

**Problém.** Důkaz pracuje s „cestami“ v rekurenci $F$, tj. s posloupnostmi štítků od $(a,b)$ po
$(a',0)$. Používá rovnost $F(a,b)=\min$ ceny cest a řadu proměnných ($r$, $r_i$, $x_i$, $y$, $v$,
$u$) zavedených jen slovy. Identita podél cesty je ponechána čtenáři. Je pravdivá; ověřil jsem ji
indukcí v BLIND §7, krok 4. Na této identitě ale stojí celý důkaz (4).

**Proč na tom záleží.** Lidský recenzent bude právě tady nejvíc pochybovat. Bez definice nejde
zkontrolovat, že $r_i\le r-v$, a toto omezení je jádrem účtování v kroku 7.

**Nejmenší oprava.** Na začátek §4 přidat definici: cesta je konečná posloupnost štítků; offset,
koeficient a vydělený exponent se po každém štítku aktualizují takto (tři řádky); cena cesty je součet
skóre plus $P_*$ v koncovém bodě; $F$ je minimum cen cest (okamžitě z definice indukcí podle $b$).
Do §6 doplnit dvouřádkovou indukci identity podél cesty. Rozsah zhruba 15–20 řádků.

## F1-02 — argument přenosů v separaci (střední, rigor)

**Místo.** PROOF §3, separační lemma, odstavec „Expand the product … at most $M'$ places higher“.

**Problém.** Klíčový krok, že nízké a vysoké jednotky se nikdy nesetkají, takže součet nízkých
jednotek je přesně $b$, je napsán jednou větou. Chybí:

* explicitní model slévání (tři jednotky v jednu o pozici výš);
* odhad počtu slití $\le(M'-1)/2$;
* fakt, že linie stoupá jen při slití;
* oddělení nízkých linií (všechny pozice $\le L$) od vysokých (všechny $>k-M'$);
* fakt, že hodnota se slitím zachovává.

**Stav.** Správné; kroky 1–5 jsou rekonstruovány v BLIND §4.1. Původní argument v C (extrémní
exponenty) je také správný a lze ho použít jako alternativu.

**Nejmenší oprava.** Přepsat odstavec na pět očíslovaných kroků podle BLIND §4.1.

## F1-03 — přetížené značení (střední, prezentace)

**Místo.** Celý PROOF.

**Problém.** Tyto symboly mají v textu více významů:

* $M$ ($M(D)$ vs. $M=(2^R+2)m$);
* $H$ (stabilní přebytek vs. $\sum h_i$);
* $B$ ($B(D)$, $\lceil S/3\rceil$, $B_0$ v §5);
* $L$ ($\lfloor\log_3 b\rfloor$ vs. $L_j$);
* $D$ (mez defektu vs. $D_i$);
* $r$ / $r_i$ (exponent v §6 vs. nízká část v §8; PROOF na to sám upozorňuje);
* $k$ / $K$ / $k_0$ / $k_i$;
* $T$, $U$ ($U_q$ v §8 vs. $U$ v ALTMAN-QUESTION).

**Nejmenší oprava.** Přejmenovat lokální symboly v §5–§8 (např. $\mathsf M$, $\Sigma h$, $\beta$,
$\Lambda$, $\rho_i$) a přidat tabulku značení.

## F1-04 — status „PROVEN“ před lidskou kontrolou (střední, evidence)

**Místo.** Hlavička PROOF („PROVEN in the sense of a written analytic argument“), CLAIMS C17
(„PROVEN … subject to human review“), REPORT E („PUBLISHABLE CANDIDATE“).

**Problém.** CLAUDE.md §4 definuje `PROVEN` jako „a complete human-readable proof exists *and has
been checked*“. Dosud důkaz kontrolovaly jen AI (D1, D2, E, nyní F1). Formulace E je poctivá
(„subject to human review“), ale není v souladu s definicí v pravidlech projektu.

**Nejmenší oprava.** V `RESULTS.md` a v CLAIMS uvádět „PROVEN (AI-checked: D1, D2, F1; human check
pending)“, nebo do lidské kontroly použít slabší status. Vhodnější pojmenování rozhodne vedoucí
projektu. Tento audit status v `RESULTS.md` nemění.

## F1-05 — astronomické prahy (nízká, interpretace)

**Problém.** Všechny prahy jsou explicitní, ale prakticky nedosažitelné. Pro $(a,b)=(1,17)$ dává
separace práh řádu $2^{94}$ (se zostřenou mezí defektu stále $\approx2{,}2\cdot10^{14}$). Tabulka do
$3^{18}$ přitom ukazuje, že $C(3^k+17)-3k$ ještě osciluje mezi 4 a 5, kdežto $F(1,17)=5$. Vstupy z §8
zhruba zdvojnásobují počet číslic v každé fázi. Věta E je proto čistě existenční; žádnou její
realizaci nelze ověřit výpočtem.

**Nejmenší oprava.** Jedna věta v úvodu PROOF a v každém shrnutí.

## F1-06 — implicitní poziční invariant v §8.2 (nízká, rigor)

**Problém.** Věta „regard division … as a right shift“ zastupuje invariant, který jsem zapsal jako
$(\mathrm I_i)$ v BLIND §9. Popisuje polohu nízkého bloku, středních jednotek
$z_l-\sum_{l'=l}^{i}h_{l'}$ a vysoké části $\ge M-H$. Bez něj nelze zkontrolovat, že přičtení
$3^{z_i}$ je bez přenosu.

**Nejmenší oprava.** Vložit $(\mathrm I_i)$ jako lemma s důkazem indukcí (asi 10 řádků).

## F1-07 — „expansion by tight product roots“ (nízká, formulace)

**Problém.** Není jasné, zda jde o pevný strom optimální formule, nebo o libovolné opakované těsné
rozklady. Argument funguje v obou čteních.

**Nejmenší oprava.** Napsat například: „Opakovaně rozkládej libovolného činitele, který má těsný
součinový rozklad; proces skončí, protože činitelé klesají.“

## F1-08 — implicitní nerovnosti v §6 (nízká, rigor)

**Problém.** Použité nerovnosti $a>t$ a $t<2a$ (offset pro $j<h$ je $<a$) plynou z $S\ge1\Rightarrow
B\ge1\Rightarrow a\ge3t$. V textu to není řečeno.

**Nejmenší oprava.** Jedna věta.

## F1-09 — tvrzení o remízách (nízká, rozsah)

**Problém.** Věta A tvrdí, že minimalizující štítky dávají přesně všechny optimální kořenové
operace. To je správné, ale pro větu E se to nepoužívá. Numericky se remízy ustalují později než cena
(4 páry s $b=17$ v mém rozsahu). Rozšiřuje to plochu, kterou musí recenzent kontrolovat.

**Nejmenší oprava.** Přesunout do poznámky nebo do samostatného lemmatu mimo hlavní linii.

## F1-10 — formulace v §5 (nízká, rigor)

**Problém.** PROOF §5 zdůvodňuje nutnost předchozího odečtení podmínkou „$a\nmid3^{j-h}(a+1)$“. To
pokrývá jen případ bez dodatečného dělení. Obecně je potřeba $a\nmid3^xb$ pro všechna $x$, což plyne
z $\gcd(a,b)\mid\gcd(a,a+1)=1$ a $3\nmid a$. Původní text C psal správně „$a\nmid3^jb$“; syntéza E
formulaci zúžila.

**Nejmenší oprava.** Nahradit odkazem na $\gcd(a,b)=1$, $3\nmid a$. §5 není pro větu E potřeba.

---

## F1-11 — části nové v E prošly jen jedním nezávislým auditem (střední, proces)

**Zjištění z fáze 2.** Syntéza E změnila oproti C (a tedy oproti textu, který auditovaly D1 a D2) tyto
části:

1. §3, „one onset for the whole trajectory“: identita $F(a,3^jb)=F(a,3^Vb)$ pro $j>V$. C a D2
   porovnávaly sloupce do $\max(V,h+K(a))$.
2. §8, nízký blok $U_{Q_0}+1$ od začátku a $W_0=m+Q_0+2$.
3. §8, úpravy $3^\epsilon-1\in\{0,2,8\}$ s $r_i=U_h+(3^\epsilon-1)3^{p_i}$ a rekurence
   $S_i=W_{i-1}+1-h_i$. V C bylo $\lambda\in\{0,2,5\}$ a $S_i=W_{i-1}+1+s(r_i)-2(h+\epsilon)$.
4. §8.3, přímý případ $R=0$ přes $3^k+1$.

E to samo přiznává (DEPENDENCIES E: „D2 tested the historical version. E's tests exercise the
changed version.“). Kromě vlastních testů E je F1 první nezávislá kontrola těchto částí. Ve fázi 1
jsem je ověřil ručně, ještě bez znalosti, že jsou nové. Numericky jsem je ověřil v 939 konstrukcích
s velkými čísly.

**Riziko.** Nízké, protože jsem nenašel chybu. Je to ale přesně ten typ změny, který při syntéze
uniká. Starou verzi z C jsem také ověřil jako správnou, takže při pochybnostech je k dispozici
záložní cesta.

**Doporučení.** Lidský recenzent by měl přednostně zkontrolovat §8.2 (s invariantem z F1-06) a
§3, „one onset“.

## F1-12 — překryv věty A s ohlášenou prací Altmana a Ariase de Reyny (střední, priorita)

**Zjištění.** Altman a Arias de Reyna v *Integer complexity: Stability and self-similarity*
(arXiv:2111.00671 v6, s. 6) píší: „We will address the case of more general degree-1 low-defect
polynomials in a future paper [8]“. Položka [8] je *The Complexity of $q3^k+r$*, „in preparation“.
Věta A (cena $C(a3^k+b)$ pro pevná $a,b$) je přesně tento obecný případ stupně 1. AR23 (§5.2)
navíc práci [8] výslovně připisuje rovnost $C(73\cdot3^k+79)=3k+19$. D3 ukázala, že věta A plyne z
Altmanových pokrytí (W, Thm 4.15) a separačního argumentu. Věta A je tedy blízko starší literatuře.

**Stav v E.** PRIORITY E toto riziko pojmenovává správně a nenárokuje si prioritu pro A ani pro
příklad 73/79. Kandidátem na původní přínos je jen inverzní konstrukce (věta E). S tím souhlasím.

**Doporučení.** V jakémkoli textu pro veřejnost uvádět větu A jako pomocné lemma s explicitními
prahy, ne jako výsledek. Nárok na původnost omezit na větu E a výslovně uvést ohlášenou práci [8].
Před podáním článku je nutné porovnání s [8], až bude dostupná. Kontakt s autory vyžaduje souhlas
vedoucího projektu (CLAUDE.md §3.10).

## F1-13 — rozsah odpovědi na Altmanovu otázku (nízká, interpretace)

**Ověřené znění.**

* Preprint arXiv:1606.03635v2, §2.4, Question 2.5, s. 8.
* *Integers* 18 (2018) A45, §2.4, Question 2, s. 10.

Znění otázky: „What is the natural density of the set of unstable numbers? What is an explicit upper
bound on $K(n)$, or on $\Delta(n)$? Can $K(n)$ and $\Delta(n)$ get arbitrarily large, or are they
bounded?“

**Co věta E skutečně dává** (můj vlastní rozbor):

* **Třetí věta otázky:** úplná kladná odpověď, a to i současně. Pro libovolné $K_0\ge1$, $\Delta_0\ge1$
  existuje nekonečně mnoho $n$, $3\nmid n$, s $K(n)=K_0$ a $\Delta(n)=\Delta_0$. Stačí vzít
  posloupnost s $d_{K_0}=\Delta_0$ a jinak nulami. Realizovat lze dokonce každý „drop pattern“ ve
  smyslu Altmanovy tabulky 1 (s. 11), včetně vnitřních nul jako $(1,0,0,1)$. Altman poznamenává, že
  výpočty nenašly $n$ s $K\ge3$ a $\Delta\ge3$ současně; věta E taková $n$ dává.
* **Druhá věta otázky:** jen v doslovném smyslu. Explicitní mez je $K(n)\le V(\delta(n))$ a
  $\Delta(n)\le\delta(n)\le3\log_2n-3\log_3n$. Je astronomicky slabá. Efektivní (vyčíslitelná) mez
  plynula už z Altmana 2018 (viz níže). E to samo uvádí.
* **První věta otázky (hustota):** neřešeno. E to také uvádí.

**Ověření odvození v E (ALTMAN-QUESTION, „Index“).** Je-li $K>0$, je $3^Kn$ leader (Definition 14,
A18 s. 19) s defektem $\delta_{st}(n)<r$. Dobré pokrytí (Definition 17, Theorem 6, s. 20) ho tedy
reprezentuje přímo jako $f(3^{n_1},\dots)$ bez vnějšího $3^{k_{r+1}}$. Lemma 1 (s. 27) dává
$\nu_3\le R_f$. Odvození je správné. Všechny stránkové odkazy E na A18 jsem ověřil v PDF časopisu
(42 stran): Thm 2 a Def. 2–3 na s. 3, Question 2 na s. 10, tabulka na s. 11, Thm 6 na s. 20,
Lemma 1 na s. 27, Algorithm 8 na s. 30 (§6.2 začíná na s. 29), §6.3 na s. 32, mez
$\delta\le3\log_2n-3\log_3n$ na s. 9.

**Doporučení.** Formulace v ALTMAN-QUESTION E je přesná. Ve shrnutí nebo abstraktu nepsat, že
„E řeší Altmanovu otázku“, ale „E odpovídá na její třetí část (neomezenost, i současnou)“.

## F1-14 — erratum mého slepého posudku (nízká)

`BLIND.md` §9, odstavec „Prázdná posloupnost“, píše „konstrukce $3^{j+k}+1$“. Správně má být
„konstrukce $3^j\cdot(3^k+1)$ s cenou $3j+3k+1$“. Závěr $C(3^j n)=3(j+k)+1$ (dolní mez z
$3\log_3(3^{j+k}+3^j)>3(j+k)$) je správný. `BLIND.md` se po fázi 1 záměrně nemění; oprava je
zaznamenána zde.

---

## Co jsem hledal a nenašel

Tyto pokusy o protipříklad nebo mezeru selhaly:

* kruhovost mezi uniformitou, větou A a (4);
* maximum přes nekonečně mnoho prahů v „eventually for all $j$“;
* závislost $m$ na budoucích realizovaných složitostech;
* přenos přes pozici $z_i$ nebo $Q_{i-1}$;
* $3\mid b_i$;
* $b_i\ge a_{i-1}$;
* lichá hodnota $WS$ v (4);
* $w=0$ v §6;
* $t\ge a$;
* shodné činitele nebo remízy v separaci;
* prázdná posloupnost a $n=1$;
* oscilace před prahem v rozporu s horní mezí (0 porušení v $3\,600$ párech).

Hraniční protipříklady D2 (např. $a=79$, $t=53$, $h=1$, kde (4) bez podmínky velikosti selže) jsem
nepřepočítával. Vyvracejí silnější varianty, ne větu E.
