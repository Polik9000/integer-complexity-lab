# T0015 · Ověřitelný certifikát stability z Altmanova Algoritmu 8: plán

Zadání `…/loop/tasks/T0015.md`. Cíl: zvednout R-0327 ($w((0,0,1))=1787$, $w((0,0,0,1))=10929$, $w((0,0,0,0,1))=3643$) ze
štítku `CONJECTURE` na `COMPUTATIONALLY VERIFIED` podle B-6. K tomu je potřeba certifikát dolní meze $C_*(n)\ge v$
s pevným zněním a vlastní checker nezávislý na Altmanově kódu.

## Proč nestačí nic jednoduššího

- Altmanova Věta 9(2) (stabilita při $\delta<\delta(107)=3{,}24$) nestačí: vůdci $3^3\cdot1787$, $3^5\cdot3643$ mají
  $\delta\approx3{,}55$–$3{,}61$.
- Tabulka do $4\cdot10^9$ pokryje jen $j\le10$–$13$. Mez $K\le V(\delta_{st})$ i Leanová `uniform` jsou astronomické.

## Co je certifikát (Altman, TCS 652 (2016), arXiv:1603.06122, §2; A45 §6)

1. **Dobré pokrytí** $S$ množiny vůdců $B_r$ pro $r>\delta_{st}(n)$. Je to konečný seznam low-defect párů $(f,C)$
   (Def. 2.7: konstanty, $\otimes$, $f\otimes x+c$) takový, že každé $m\in B_r$ efektivně 3-reprezentuje nějaký pár z $S$
   (Def. 2.10). Altmanův `lowdefect k` vypisuje pokrytí $B_{k\delta(2)}$ po vrstvách. Pro $n=1787$ ($\delta_{st}=3{,}552$)
   stačí $k=34$, protože $34\delta(2)=3{,}645$.
2. **Vyloučení $n$**: pro každý pár $(f,C)\in S$ ověřit Algoritmem 7 (A45 §6.1), že $f$ nereprezentuje žádné $3^jn$
   s cenou $C+3\sum n_i<3j+v$. Pak $\delta(3^jn)\ge v-3\log_3n$ pro všechna $j$, tedy $C_*(n)\ge v$.

## Co musí checker ověřit

- (a) Syntax a platnost párů: striktní parser výrazů (žádný `eval`), $C\ge\|$konstant$\|$ podle naší tabulky a
  pravidla (1)–(3).
- (b) **Že $S$ je pokrytí $B_r$.** To je jádro. Indukční krok AZ2012, Věta 4.4: každé $n\in B_{(k+1)\alpha}$ má
  nejefektivnější tvar (1) dobrá faktorizace $u\cdot v$ z nižších vrstev, (2) těsný součet $a+b$ s „solid“ $b$ a
  $\delta(a)+\|b\|<(k+1)\alpha+3\log_32$, (3) $(a+b)v$, (4) $n\in T_\alpha$, nebo (5) $u\cdot v$, $u\in T_\alpha$. Checker
  přepočítá uzávěr těchto pravidel nad polynomy z nižších vrstev a ověří, že každého vzniklého kandidáta pokrývá (podle
  Altmanovy relace „supersedes“) některý pár z $S$, nebo že má defekt $\ge(k+1)\alpha$. Základní krok je Věta 2.18,
  konečnost $B_\alpha$. Literatura: AZ2012 Thm 4.4, Altman [Integer complexity and well-ordering] Thm 4.9 a Algoritmy 2–5,
  A45 Algoritmus 7 a 8. Tyto věty zůstávají `LITERATURE`, checker ověřuje jen výpočetní část.
- (c) Algoritmus 7 pro konkrétní $n$.
- (d) Zmanipulované kopie (vynechaný pár, změněná cena, upravený koeficient), které checker musí odmítnout.

**Validace checkeru** bez Altmanova kódu: pokrytí $B_{12\delta(2)}$ musí reprodukovat klasifikaci AZ2012 Thm 5.1, kterou
jsme přečetli doslovně (v T0014).

## Licence

Tarball `lowdefect` licenční soubor nemá. Altmanův kód ani jeho upravenou část proto do repozitáře nedáváme. Výstup
programu (seznam párů) je datový certifikát, ověřený naším kódem, a do repozitáře se dá uložit jen jeho otisk, případně
data samotná, pokud to bude rozumná velikost.

## Odhad a návrh dělení

Rozsah je druhá implementace Altmanova indukčního kroku nad polynomy, s certifikátem jako vodítkem, asi 600–1 000 řádků
Pythonu nebo C a 2–3 sezení. Návrh:
- **T0015a:** checker pokrytí ((a), (b), (d)), validovaný na Thm 5.1. To je samo o sobě užitečné: ověřitelná klasifikace
  $B_r$ pro malá $r$.
- **T0015b:** Algoritmus 7 pro 1787, 10929, 3643, uložení certifikátů a změna štítků v R-0327.
