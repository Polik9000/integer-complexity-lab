# Atlas II – přehled pro vedoucího projektu

*Interní dokument: nic odsud neodesílat (časopisy, arXiv, autoři). Tajný ale není, leží ve veřejném repozitáři. Stav
k 25. 12. 2026 po úkolech T0053, T0049-self, T0055, T0054 a T0057 (větev `research/loop`, řádky RESULTS.md R-0300 až R-0393) a po
dokončení T0049-self (R-0398, R-0399), T0060 (R-0400) a T0058 (R-0401 až R-0403). Řádky R-0394 až R-0397 (T0056, druhý výzkumník) tu zatím zapracované nejsou.
Podrobné anglické shrnutí s přesnými zněními je v `main.md`.*

## Shrnutí pro středoškoláka

Každé kladné celé číslo jde zapsat jen pomocí jedniček, sčítání, násobení a závorek, například $6=(1+1)\cdot(1+1+1)$.
**Složitost** $\|n\|$ je nejmenší počet jedniček, který na to stačí. Například $\|6\|=5$.

Protože $3=1+1+1$, vynásobit číslo třemi stojí nejvýš tři jedničky navíc. Většinou přesně tři, ale ne vždy:
- $\|107\|=16$, ale $\|321\|=\|3\cdot107\|=18$, ne $19$;
- číslu, u kterého se takové „zlevnění“ někdy stane (po jednom nebo více ztrojnásobeních), říkáme **nestabilní**;
- 107 je nejmenší číslo, u kterého takové zlevnění vidíme v naší přesné tabulce (do $4\cdot10^9$).

Atlas II se ptá, kolik nestabilních čísel je, jak dlouho zlevňování trvá a jak malá jsou nejmenší čísla s daným
chováním. Za dva dny smyčky (23.–25. 12.) jsme došli k tomuto:

1. **Nestabilních čísel je „hodně“.** Do hranice $X$ jich je víc než jakákoli mocnina $\log X$. I tak je to asi nepatrný
   zlomek všech čísel. Slabší verzi zkontroloval počítačový ověřovač důkazů Lean.
2. **Zlevňování může trvat dlouho.** Počet ztrojnásobení, po který se číslo ještě zlevňuje, umí být aspoň třetí mocnina
   jeho „nadváhy“ (o kolik jedniček je dražší, než by muselo). Domněnku, že roste jen lineárně, jsme vyvrátili. Obojí je
   ověřené v Leanu.
3. **Levná čísla mají ve trojkové soustavě málo číslic.** Kdo má malou nadváhu, má malý trojkový ciferný součet (Věta W).
4. **Hlavní otevřený cíl: aspoň $X^c$ nestabilních čísel.** Umíme ho převést na jedinou nerovnost (Q), přesněji na to,
   jak rychle roste její práh. Data ji nevyvracejí, ale ani nerozhodnou. Důkaz chybí. Je to jedna konkrétní věc, kterou
   by šlo zkoumat dál. Po třetím neúspěšném útoku (T0054) je tato cesta odložená, dokud nebude nová metoda pro dolní meze.

Nic z toho zatím nekontroloval žádný člověk. Kontroly dělala jen AI (tentýž model v novém kontextu) a počítač (Lean,
přesné tabulky).

**Důležité upozornění.** Kontroly „oponentů“ jsou nezávislé jen kontextem, ne modelem. Nic neprohlašujeme za nové. Můžeme
jen říct, že jsme to nenašli ve zdrojích, které jsme četli, a řadu z nich jsme četli jen zčásti (oddíl 7).

## 1. Hlavní dokázané věty

Štítek `PROVEN` znamená, že v repozitáři je písemný důkaz. Když důkaz stojí na něčem dalším (lemmata rukopisu, věta
z literatury, nedokázaná hypotéza), je to uvedeno.

### 1.1 Kolik je nestabilních čísel
- **Do $X$ je aspoň $\exp(0{,}155\,(\ln\ln X)^2)$ nestabilních čísel** (R-0350, dříve $0{,}077$ v R-0317). Je to víc než
  každá mocnina $\log X$. Dříve se znal jen řád $\log X$. O kladném podílu to neříká nic. Stojí to na Větě A a na lemmatech
  rukopisu.
- **V Leanu:** pro každé $r$ aspoň konst.$\cdot(\log X)^{r+1}$ (`many_unstable`, R-0331). Dále tvar s $\exp(c(\ln\ln X)^2)$,
  jen s menší konstantou $0{,}0076$ (`super_unstable`, R-0351).

### 1.2 Kdy začne platit vzorec pro $a\cdot3^k+b$ (Věta A)
- Rukopis říká „pro dost velká $k$“. Máme explicitní práh (R-0308).
- **Exponenciála je nutná a má základ přesně 2:**
  - práh je řádu $2^{\Lambda+O(\log\Lambda)}$ (R-0358, přes Větu W);
  - existují příklady, kdy vzorec selže ještě při $k\approx2^\Lambda$: pro $a=1$ (R-0329) i pro každé pevné $a\ge2$ (R-0333).
    Nerovnosti pro ceny jsou v Leanu (`dip`, `dipA`).

### 1.3 Ciferný součet a defekt (Věta W, R-0356)
- Číslo s defektem $\delta$ má trojkový ciferný součet nejvýš $2^{\delta+1}(\delta+2)^2(14{,}5+2{,}53\log_2(\delta+2))$, tedy
  $2^{\delta}$ až na mnohočlen v $\delta$. Stojí na Altmanově pokrytí (2015). Poslední kombinatorický krok je v Leanu
  (`s_terms_bound`, R-0360).
- Důsledky:
  - základ 2 v prahu Věty A (R-0358);
  - délka zlevňování je nejvýš $K\le N^{0{,}3503}$ (R-0358);
  - $\|2^a\|$ převyšuje dolní mez $3a\log_32$ aspoň o zhruba $\log_2\log a$, efektivně (R-0357, přes Bugeauda a Kaneka).
  - Neefektivně už dřív: rozdíl roste nade všechny meze (R-0349, S-jednotky).
- Dřívější úkoly T0022 a T0026 tvrdily, že tahle cesta je zablokovaná. To byla chyba, opravy jsou zapsané (R-0314, R-0342,
  R-0348).

### 1.4 Jak dlouho trvá zlevňování ($K$ proti stabilnímu defektu $\delta_{st}$)
Tady se za dva dny změnilo nejvíc.
- **H-0008 neplatí** (lineární mez $K\le2\delta_{st}-2$). Dvě nezávislá vyvrácení:
  - prvočíslo $a=482\cdot3^{14}-1$ dává číslo s $K\ge14$ a $\delta_{st}<7{,}13$ (R-0365; Lean `not_H0008'`, R-0375);
  - bez prvočísel: rodina s $K\ge(\delta_{st}-2)^2/8$ (R-0372, R-0373; Lean `quad_family`, `not_linear`, `not_H0008`).
- **Ani kvadratická mez neplatí:** hlavy, které jsou součinem dvou „semínek“, dávají $K\ge(\delta_{st}-2)^3/54$ (R-0376, R-0377;
  Lean `cubic_t2`, `not_quadratic`). Od T0057 je v Leanu i dolní mez $\delta_{st}$ v obou rodinách (R-0393), takže jde
  o růst ve skutečném $\delta_{st}$, které roste nade všechny meze.
- **Horní mez:** $K\le2^{\delta_{st}+O(\log\delta_{st})}$ (R-0358). T0048 ji znovu dokazuje kratší cestou s menší konstantou
  (R-0381). Části jsou v Leanu (`min_split`, `leader_no_three`).
- **Velké $K$ vynucuje „záporné sdílení“** (R-0382): v optimálním zápisu se objeví dlouhý blok dvojek, který je levnější než
  jeho vlastní hlava. Opačný směr je otevřený.
- **Podmíněně exponenciální $K$:** pokud má rodina $a_m$ nekonečně mnoho prvočísel (hypotéza H-0014), je $K$ v podstatě
  exponenciální v $\delta_{st}$. Dokázaná prvočísla ($m=5,7,18,155,295$) dávají až $K\ge884$ při $\delta_{st}<16{,}11$
  (R-0366).
- **Bariéra pro polynomiální horní mez** (T0052, R-0385): polynomiální mez pro $K$ (i každá s bází pod $\sqrt2$) by
  znamenala, že čísla $a_m$ jsou od jistého $m$ všechna složená. Heuristika čeká nekonečně mnoho prvočísel $a_m$ (do $m=1400$
  čeká 3,4, nalezeno 5), takže taková mez nejspíš neplatí. Podle téže heuristiky to platí i pro báze pod $2^{2/3}$.
  První krok bariéry je v Leanu (`barrier_family`, R-0391).
- **Exponenciální dolní mez pro $K$ bez prvočísel** (T0049-self, R-0398, R-0399): $K_{\max}(D)\ge3^{\lfloor D/3\rfloor-1}$ pro
  $D\ge9$, tedy $3^{D/3-O(1)}\le K_{\max}(D)\le2^{D+O(\log D)}$.
  - Stav: `PROVEN` relativně k ručnímu důkazu, každou část prošla nezávislá AI oponentura. Pro $r=2$ ($D\le11$) je výsledek v Leanu.
  - Hlava je součin $r$ „semínek“ $3^{\ell_k}+c_k$ s úrovněmi daleko od sebe. Klíčem je ciferná nerovnost (N) pro všechna
    pořadí odloupnutí (Věta Z). Kroky řetězce se sečtou do jedné identity a cifra v mezeře by vynutila dlouhý, drahý běh
    dvojek. Zbytek je zobecnění dvousemínkového důkazu z T0046.
  - Důsledky: H-0014 už pro „$K$ není polynomiální“ nepotřebujeme a báze $3^{1/3}\approx1{,}442$ je lepší než $\sqrt2$.
    Předpoklad bariéry T0052 ($\beta<1/2$) je nepravdivý. Otevřená zůstává skutečná báze mezi $3^{1/3}$ a 2.

### 1.5 Bariéry známých metod
- Metody založené na „separačním lemmatu“ (i metoda rukopisu) pokryjí jen množinu nulové hustoty (R-0306, R-0307). Celkem
  pokryjí nejvýš zhruba $\exp(1{,}5\,(\ln\ln X)^2)$ čísel (R-0319). Tvar z R-0317 je pro tuto metodu nejlepší možný, až na
  konstantu ($0{,}155$ proti $1{,}524$).
- Nestabilní čísla neobsahují žádnou nekonečnou aritmetickou posloupnost (R-0323).
- R-0307 stojí na Větě 2 Konyagina a Oganesyana, jejíž důkaz jsme nekontrolovali.
- **Horní strana hustoty** (T0058, R-0401):
  - Kdyby nestabilních čísel byl nulový podíl, muselo by pro skoro všechna $n$ platit $\|3n\|=\|n\|+3$. Pro každé nestabilní
    $x$ by navíc skoro žádné $y$ nesplňovalo $\|xy\|=\|x\|+\|y\|$.
  - Počítací dolní mez Konyagina–Oganesyana nestabilitu v omezeném počtu kroků neprokáže, s výjimkou množiny nulové hustoty.
  - Známé metody tedy rozhodnou jen nulový podíl čísel. Nevyloučená zůstává „agregátní“ cesta: porovnat počty čísel na
    jednotlivých hladinách složitosti, bez určení složitosti jednotlivých čísel.

### 1.6 Dlouhé úseky (R-0352, R-0355)
- Pro každé $L$ existuje $L$ po sobě jdoucích nestabilních čísel i $L$ po sobě jdoucích stabilních. Platí to i uvnitř každé
  aritmetické posloupnosti. V Leanu kvalitativně (`unstable_runs`, `stable_runs`, `…_progression`).
- V tabulce je nejdelší úsek nestabilních čísel dlouhý 22 (od 169 866 667; R-0353).

### 1.7 Cesta k $X^c$: co je dokázané podmíněně
Cíl: dokázat, že nestabilních čísel do $X$ je aspoň $X^c$. Postupně jsme ho zúžili:
1. **(L1\*) stačí** (R-0346, R-0359). Stačí jediná nerovnost $C(a3^k+b)\ge3k+C(a)+3$ v jednom bodě $k=P(\ell,r)$ pro členy
   rodiny z T0007. Lean: lineární práh dává $X^c$, polynomiální stupně $d$ dává $\exp(c(\log X)^{1/d})$ (`l1star_count`,
   `l1star_power`). Stačí to i pro vybranou podrodinu s polynomiálním podílem (`l1star_count_sub`, R-0364).
2. **(A) je vyloučené pro prvočíselné $a$** (R-0362, R-0363; Lean `F_mu_lower`, R-0367). Selhání (L1\*) má dvě možné příčiny,
   (A) levné navázání hlavy na ocas a (B) „most“ přes dlouhý úsek nul. Pro prvočíselné $a$ zbývá jen (B).
3. **Mosty mají strukturu** (T0041, T0047; R-0368–R-0370, R-0378, R-0379; algebraické kroky v Leanu, `Bridge.lean`,
   `TwoBlock.lean`). Optimální zápis buď dědí blok až dolů, nebo narazí na jediný „součinový most“. Proto stačí podmínka (Q),
   viz oddíl 6.1 (Věta 6′, R-0379).
4. **T0050 (25. 12.; R-0383, R-0384):**
   - (Q) platí s exponenciálním prahem $T\approx2^{\delta}$, ale to nic nového nedává;
   - lineární práh $T=O(\delta)$ by stačil na $X^c$, polynomiální na $\exp(c(\log X)^{1/e})$;
   - data (hlavy do 19 683, $\delta\le6{,}7$) jsou v souladu s lineárním i s exponenciálním prahem a nerozhodnou.
     Předregistrovaný test neselhal, ale podle oponenta neměl téměř žádnou sílu;
   - důkaz polynomiálního prahu chybí. Zbývá jediná překážka: relativní dolní mez pro čísla s periodickým blokem, která
     roste s délkou úseku.
5. **T0053 (25. 12.; R-0387, R-0388):** podmínka na $F(a,b)$ a podíl členů s omezeným $\Delta$ odpadají.
   - Hlava s $\Delta(a)\ge1$ je sama nestabilní, takže se započítá přímo (dichotomie). Stabilní hlava má konstantní práh.
   - Jako hlavy stačí vzít všechna prvočísla $a\equiv2\pmod3$. Pro ně je $F(a,b)=C_*(a)+s(b)$ (R-0338) a jejich počet dává věta
     o prvočíslech v aritmetických posloupnostech.
   - Platí-li (Q) s lineárním prahem pro polynomiální podíl prvočísel každé úrovně, je $\#U(X)\ge X^c$ pro každé
     $c<1/(22/3+A_1)$.
   - Výhrada oponenta: díru jsme obešli, ne uzavřeli. (Q) zůstává a týká se teď *hustých* hlav, u kterých se dřív ukázalo sdílení.
   - Počítací část je v Leanu, pro blokovou rodinu (`dichotomy_count_sub`, R-0389) i pro libovolnou konečnou množinu hlav
     (`dichotomy_count`, R-0391). Krok od (Q) k (L1*) v Leanu není.
6. **T0054 (25. 12.; R-0392):** (Q) s lineárním prahem pro prvočíselné hlavy jsme nerozhodli.
   - Vyvrátit ji konstrukcí nejde: muselo by být skoro každé prvočíslo stabilní, a přitom 16–20 % prvočísel $a\equiv2\pmod3$
     na úrovních 8–15 je certifikovaně nestabilních.
   - Periodické certifikáty přidají jen omezeně mnoho period (Věta 2), dlouhé periody dávají jen řídké rodiny.
   - Předregistrované hledání ($\ell\le15$) našlo porušení na každé úrovni, ale jen 0–20 relevantních hlav na úroveň;
     předpovědi neměly sílu, data jsou omezená tabulkou.
   - Altmanova a Ariasova teorie dává vypočitatelný práh pro jednotlivou hlavu, ne stejnoměrný (`LITERATURE`).
   - Třetí útok na stejnou překážku: cesta přes (Q) je odložená.

### 1.8 Menší výsledky
- Obrovské, ale explicitní horní meze pro nejmenší čísla s daným průběhem (R-0309, R-0310).
- Ekvivalence dvou forem H-0008 (R-0320).
- H-0009 platí pro nekonečnou třídu čísel, za předpokladu jedné věty z literatury (R-0328).
- Meze pro $K$ a $\Delta$ dosazením Konyagina–Oganesyana (R-0314).

## 2. Vyvrácené hypotézy

| Hypotéza | Co tvrdila | Vyvrácení | Štítek |
|---|---|---|---|
| **H-0008** | délka zlevňování je lineární v defektu: $K\le2\delta_{st}-2$ | prvočíslo $482\cdot3^{14}-1$ (R-0365); bez prvočísel kvadratická rodina (R-0372, R-0373) | `REFUTED`, v Leanu (`not_H0008`, `not_H0008'`) |
| každá mez $K\le c\,\delta_{st}$ | — | R-0373 | `FORMALLY VERIFIED` (`not_linear`) |
| každá mez $K\le c\,\delta_{st}^2$ | — | kubická rodina (R-0377) | `FORMALLY VERIFIED` (`not_quadratic`, `not_quadratic_large`) |
| **(L1) pro pevné $a$** (T0011) | vzorec Věty A platí od prahu lineárního v $\delta_{st}(a)+s(b)$, pro všechna $a$ a $b$ | $a=1$ (R-0329), každé pevné $a\ge2$ (R-0333): selhání při exponenciálně velkém $k$ | `REFUTED`; nerovnosti v Leanu (`dip`, `dipA`), závěr o prazích ručně |
| (L1) pro rodinu T0007 v obecném tvaru (H-0011) | lineární nástup vzorce pro členy rodiny | člen s $r=72$ má selhání až do $k\approx3{,}4\cdot10^{15}$ (R-0339) | `REFUTED` |
| **H-0012** | (L1\*) pro rodinu T0007 už od $k\ge\ell+6$ | předregistrovaný test T1: 16 porušení (EXP-0017, certifikát ověřen `verify.py`) | `REFUTED` |
| aditivita defektu přes bloky | $\delta(A3^K+B)\ge\delta_{st}(A)+\delta(B)-O(1)$ | $A=B=(3^m-1)/2$ (R-0362) | `REFUTED` |
| relativní aditivita bez podmínky na délku hlavy | — | bloky se záporným sdílením délky $\gtrsim D^2/504$ (R-0382) | `REFUTED` (vyvrácení `PROVEN` relativně k AZ2012) |

Všechny záznamy zůstávají v repozitáři, nic se nemaže.

## 3. Co je ověřené v Leanu

Lean kontroluje důkazy krok za krokem. Všechny věty níže jsou v `lean/IntegerComplexity/Atlas2/`, Lean 4.35.0 bez
Mathlibu, bez `sorry`, bez `native_decide`, bez nových axiomů. Axiomy vypsal `lake env lean scripts/CheckAxioms.lean`
25. 12. 2026 po `lake build` (44 úloh):
- **pCQ** = `propext, Classical.choice, Quot.sound` (standardní);
- **pQ** = `propext, Quot.sound`;
- **p** = jen `propext`.

Celkem 105 vypsaných vět: 76× pCQ, 26× pQ, 3× p a 3 bez axiomů. Žádná nepoužívá `sorryAx`. T0060 přidává 10 vět (8× pCQ, 2× pQ), v tomto počtu nejsou.

| Věta v Leanu | Soubor | Co říká | Řádek | Axiomy |
|---|---|---|---|---|
| `many_unstable` | `Count.lean` | pro každé $r$: aspoň konst.$\cdot(\log X)^{r+1}$ nestabilních čísel do $X$ | R-0331 | pCQ |
| `super_unstable` | `SuperCount.lean` | aspoň $\exp(0{,}0076(\ln\ln X)^2)$ | R-0351 | pCQ |
| `capture_explicit`, `affine_explicit` | `Onset.lean` | explicitní Věta A (hrubé konstanty) | R-0331 | pCQ |
| `dip`, `dipA`, `dipG`, `F_prime` | `Dips*.lean` | nerovnosti pro ceny za protipříklady k lineárním prahům; $F(a,b)=C_*(a)+s(b)$ pro prvočíselné $a$ | R-0329, R-0333, R-0338 | pCQ |
| `unstable_runs`, `stable_runs`, `…_progression` | `Runs.lean` | libovolně dlouhé úseky, i v posloupnostech | R-0352, R-0355 | pCQ |
| `triple_cost`, `l1star_count`, `l1star_power` | `Reduction.lean` | **podmíněně:** (L1\*) ⇒ $X^c$, resp. $\exp(c(\log X)^{1/d})$ | R-0359 | pCQ |
| `l1star_count_sub` / `goodBlk_all` | `SubCount.lean` | totéž pro vybranou podrodinu | R-0364 | pCQ / pQ |
| `s_terms_bound` | `Weight.lean` | poslední krok Věty W | R-0360 | pQ |
| `Path.mu_lower`, `F_mu_lower` / `muGe_two`, `muGe_prime` | `MuBound.lean` | dolní mez pro $F(a,b)$ přes aritmetické $\mu(a)$ (vylučuje (A) pro prvočísla) | R-0367 | pCQ / pQ |
| `prod_block`, `prod_bridge`, `path_or_bridge`, `F_of_digit_bounds` / `sum_bridge` / `prod_inherit` | `Bridge.lean` | struktura mostů přes blok nul | R-0368 | pCQ / pQ / p |
| `quad_family`, `not_linear`, `not_H0008` | `Quadratic.lean` | kvadratická rodina pro $K$; vyvrácení H-0008 | R-0372, R-0373 | pCQ |
| `shift_family`, `a482_family`, `not_H0008'` / `a482_prime` / `a482_chk` | `ShiftPrime.lean` | posunutá konstrukce; $482\cdot3^{14}-1$ je prvočíslo (jádrem Leanu) | R-0375 | pCQ / pQ / žádné |
| `cubic_family`, `cubic_t2`, `not_quadratic`, `not_quadratic_large` | `Cubic.lean` | kubická rodina; žádná kvadratická mez | R-0376, R-0377 | pCQ |
| `quad_family_two`, `cubic_family_two`, `cubic_t2_two`, `cubic_head_lower` | `StableLower.lean` | dolní meze $\delta_{st}$ v obou rodinách | R-0393 | pCQ |
| `prod_block_neg`, `prod_bridge_neg` / `sum_neg`, `pow_inherit_neg` / `prod_inherit_neg` | `TwoBlock.lean` | algebraické kroky pro bloky dvojek | R-0378 | pCQ / pQ / p |
| `min_split`, `leader_no_three` | `Leader.lean` | koncové činitele „vůdce“ jsou minimalizátory | R-0381 | pCQ |
| `horner_minus`, `horner_minus_delta`, `alt_plus`, `alt_plus_delta`, `horner_cert`, `alt_cert`, … / `horner_eq`, `alt_eq` | `Horner.lean` | Hornerův certifikát z T0054 prodlouží úsek jen o omezený počet period | R-0400 | pCQ / pQ |

**Co tabulka neříká:**
- Že znění v Leanu říkají to, co chceme, musí ještě přečíst člověk (oddíl 7).
- `l1star_*` jsou podmíněné, jejich předpoklad (L1\*) je otevřený.
- Věta W sama v Leanu není, jen její poslední krok.
- Konstanty $0{,}155$, $1/54$ a další z ručních důkazů v Leanu nejsou.

## 4. Co je ověřené počítačem (konečná tvrzení)

Platí jen pro čísla, která program skutečně prošel.
- **Přesná tabulka složitostí do $4\cdot10^9$** (R-0303), nezávisle zkontrolovaná.
- **Nejmenší čísla s danou délkou zlevňování** $K=2,\dots,8$: 3 019, 1 787, 10 929, 3 643, 38 249, 249 779, 217 697 (R-0327,
  R-0332, R-0337).
- **Nejmenší číslo s celkovým zlevněním 3** je 166 571 (R-0336), se zlevněním 2 je to 683 (R-0313). Pro zlevnění 4 jen
  interval [590 399, 4 721 323] (R-0335). Přesná minima pro 27 z 31 sledovaných průběhů.
- **Podmínky těchto výsledků:**
  - vlastní certifikáty a kontrolor podle pravidla B-6;
  - věty z literatury, které jsme nepřepočítali;
  - pravidla prořezávání, která prověřil jen AI oponent;
  - dvě nezávislé implementace (T0020).
- **Testy hypotéz bez porušení:** H-0009 (R-0325), H-0010 (R-0334), H-0013 (EXP-0018, 448 členů). Testy hypotézy
  nedokazují.
- **Testy aditivity a (Q):**
  - porušení při malých délkách bloku jsou tisíce (R-0371, R-0380);
  - vedlejší režim (Q⁻) nestačí: 101 porušení v tabulce (R-0384);
  - délka nejdelšího porušujícího úseku sedí na $4\delta+O(1)$ stejně jako na $2^\delta+O(1)$, takže data nerozhodnou (R-0384).

## 5. Co je jen hypotéza nebo pozorování

- **H-0005** (`OBSERVATION`): podíl čísel s viditelným zlevněním rostl v blocích $2^{12}$ až $2^{29}$ (3,8 % → 6,2 %, jen
  dolní meze). Růst se zpomaluje.
- **H-0006, H-0007** (`OBSERVATION`): nejmenší svědci rostou jednoexponenciálně; největší celkové zlevnění do $N$ roste jako
  $\log N$.
- **H-0009** (`CONJECTURE`): čísla těsně pod $a\cdot3^k$ nejsou levná (součtová polovina separace).
- **H-0013** (`CONJECTURE`): viz oddíl 6.2.
- **H-0014** (`CONJECTURE`): rodina $a_m$ obsahuje nekonečně mnoho prvočísel. Dala by exponenciální $K$ v $\delta_{st}$; to už
  platí i bez ní (R-0399), s lepší bází.
- **H-0016** (`CONJECTURE`, T0058, R-0402, R-0403): nestabilní čísla mají kladný podíl.
  - Opora: u čísel o něco dražších, než je pro jejich velikost obvyklé, je šance na pokles v prvním kroku přibližně stejná pro
    všechny velikosti. Prošlo to předregistrovaným interpolačním testem.
  - U „levných“ čísel šance s velikostí roste.
  - Do $4\cdot10^9$ je nestabilních aspoň 7,9 % čísel nedělitelných třemi.
  - Předpovědi pro větší tabulku jsou zapsané.
- **R-0374** (`CONJECTURE`, obecná verze): jednoduchý „obal“ s hlavou-semínkem nedá víc než kvadratické $K$.

## 6. Otevřené cíle s přesnou formulací

Značení: $C(n)=\|n\|$, $\delta(n)=C(n)-3\log_3n$, $C_*(n)=\min_kC(3^kn)-3k$ (stabilní cena), $\delta_{st}$ je stabilní
defekt, $\Delta=C-C_*$, $s$ je trojkový ciferný součet.

### 6.1 Podmínka (Q) (T0047, Věta 6′; R-0379)
Pro prvočíselnou hlavu $a$ a práh $T$:
- **(Q⁻)** pro každé $K$ a $1\le c<3^K$ s $K-\mathrm{len}_3c\ge T$: každý rozklad $a3^K-c=xy$, $2\le x\le y$, kde trojkově volné
  části obou činitelů nejsou 1 ani $a$, splňuje $C(x)+C(y)\ge3K+C(a)+2$;
- **(Q⁺)** pro každé $\beta$ a $L$ s $\beta-\mathrm{len}_3L\ge T$: každý rozklad $a3^\beta+L=xy$, $2\le x\le y$, kde trojkově volná
  část $x$ není 1 ani $a$, splňuje $C(x)+C(y)\ge3\beta+C(a)+3$.

Obojí se žádá i ve „vedlejším režimu“ délek z T0047. Složené $a$ mají obecnou verzi pro každý dělitel $H$ hlavy, s rezervou
$\delta_{st}(H)+\Delta(a)+2$.

**Co by to dalo.** S podmínkou $F(a,b)\ge C_*(a)+\Delta(a)+3$ a s polynomiálním podílem dobrých členů blokové rodiny
dostaneme podle prahu:
- $T$ lineární v $\delta(a)$ nebo v $\ell$: $\#U(X)\ge X^c$;
- $T$ polynomiální stupně $e$: $\#U(X)\ge\exp(c(\log X)^{1/e})$;
- $T$ exponenciální (dokázané, T0050 Tvrzení 1, R-0383): nic nového.

Od T0053 (R-0387) není podmínka na $F(a,b)$ ani podíl členů s omezeným $\Delta$ potřeba: nestabilní hlavy se počítají přímo. Pro
prvočíselné hlavy stačí $s(b)\ge3$ a (Q) pro polynomiální podíl hlav dané úrovně.

**Stav:**
- (Q⁻) při malém $T$ selhává (101 porušení i ve vedlejším režimu);
- data jsou v souladu s lineárním i s exponenciálním prahem a mezi nimi nerozhodnou;
- doporučení: omezit v (Q⁻) délku ocasu $c$ na $O(\delta)$, víc Věta 6′ nepotřebuje;
- *vyvrátil by ji* rozklad s levnými činiteli při délce úseku nad každou lineární funkcí $\delta(a)$;
- T0054 (R-0392): pro (Q_lin) by to muselo platit u skoro všech prvočísel úrovně, takže konstrukcí ji vyvrátit nejde; data
  ($\ell\le15$) jsou omezená pokrytím a práh $O(\delta)$ pro všechny hlavy vypadá nepravděpodobně, $O(\ell)$ ne; cesta odložena.

### 6.2 H-0013 (`CONJECTURE`)
Pro $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$ ($3\le\ell_1<\dots<\ell_{r-1}<\ell$) a $b=(a+1)/3$ platí
$C(a3^k+b)\ge3k+C(a)+3$ pro každé $k\ge\ell+\ell_{r-1}$.
- Pro členy s mezerou $\ell\ge c\,\ell_{r-1}$ je to lineární práh, takže dává $X^c$, a to strojově ověřeně přes
  `l1star_power`.
- Prošla předregistrovaným testem (448 členů).
- Je to přímo (L1\*) pro všechny členy. (Q) mluví jen o mostech a (L1\*) dává jen pro „dobré“ členy, spolu s dalšími
  podmínkami.

### 6.3 H-0010 až na mnohočlen
**H-0010:** $s(n)\le2^{\delta(n)+3}$ pro všechna $n$.
- **Dokázáno** až na mnohočlen: $s(n)\le2^{\delta(n)+1}(\delta(n)+2)^2(14{,}5+2{,}53\log_2(\delta(n)+2))$ (Věta W, R-0356,
  relativně k Altmanovi 2015).
- Pro $\delta<4{,}61$ dokázáno i s konstantou: $s(n)\le2^{\delta(n)+2{,}393}$ (R-0341).
- Otevřené: odstranit mnohočlen, tj. $\log_2s(n)-\delta(n)\le O(1)$. Důkaz se musí vyhnout násobnému zacházení s malými
  činiteli (R-0348).

### 6.4 Další otevřené otázky
1. **Hustota** (Altmanova otázka): mají nestabilní čísla kladný podíl? Podle bariér na to známé metody nestačí (R-0306,
   R-0307, R-0401). Data a heuristika ukazují na kladný podíl (H-0016).
2. **$K$ proti $\delta_{st}$:** $K$ není polynomiální v $\delta_{st}$ (R-0399). Víme $3^{D/3-O(1)}\le K_{\max}(D)\le2^{D+O(\log D)}$. Otevřená je báze exponenciály (mezi $3^{1/3}$ a 2) a formalizace pro $r\ge3$.
3. **Konstanta** v $\exp(c(\ln\ln X)^2)$ pro separační metodu: $c\in[0{,}155;\,1{,}524]$.
4. **Nejmenší svědci:** čtyři zbývající průběhy, nejmenší $n$ se zlevněním 4.

## 7. Co čeká na člověka

1. **Přečíst znění definic v Leanu.** Strojová kontrola ověřuje jen to, že důkaz odpovídá znění. Že znění říká, co chceme,
   musí potvrdit člověk. Týká se definic `C`, `L`, `star` ($C_*$), `len3`, `s`, `Unstable`, `Stable`, `ManyUnstable`
   (`Target.lean`), `L1StarAt`/`L1StarOn`, `goodBlk`, `Gap`, `MuGe`, `Path`. Dále znění `not_H0008`, `not_linear`,
   `not_quadratic`, `a482_prime`. Recenzent smyčky (AI) část z nich četl.
2. **Ověřit citované zdroje, které jsme nečetli celé:**
   - Stewart 1980 (nečteno, plný text nedostupný; jen citace v Altman–Zelinsky 2012 a Mittal–Sharma 2024);
   - Evertse–Schlickewei–Schmidt 2002 (jen abstrakt; použito v R-0349);
   - Konyagin–Oganesyan 2026 (Věta 2 použita v R-0307 a R-0314, důkaz nekontrolován);
   - Guy 1986, Mahler–Popken 1953, Iraids a kol. 2014 (nečteno);
   - Bugeaud–Kaneko 2017 (čtena Věta 1.2 a Důsledek 1.5);
   - ohlášená práce Altmana a Ariase de Reyny „The Complexity of $q3^k+r$“, která se může překrývat s Větou A (nedostupná).

   Seznam se stavem čtení je v `BIBLIOGRAPHY.md`.
3. **Originalita.** Nic jsme neprohlásili za nové. Kdyby se výsledky měly někam posílat, musí člověk projít literaturu,
   hlavně práce Altmana a Ariase de Reyny a Konyagina–Oganesyana.
4. **Ruční důkazy, které četla jen AI**, seřazeno podle důležitosti:
   - Věta A (R-0308);
   - hlavní počítací věta (R-0317, R-0350);
   - Věta W (R-0356);
   - posunutá konstrukce (R-0365);
   - mosty a bloky dvojek (R-0369, R-0378, R-0379);
   - horní mez pro $K$ (R-0381, R-0382).
5. **Pravidla prořezávání** u certifikátů nejmenších svědků (pravidlo B-6) prověřil jen AI oponent.
6. **Rozhodnutí pro Tobiáše:**
   - sloučit, nebo nesloučit PR #32 (větev `research/loop`) do `main`;
   - zda a koho kontaktovat (nikoho jsme nekontaktovali, nic jsme neodeslali);
   - zda hledat lidského recenzenta.
