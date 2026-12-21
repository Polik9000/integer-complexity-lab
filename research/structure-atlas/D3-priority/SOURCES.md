# Prameny a jejich matematický dosah

Stav 21. 12. 2026. Hranaté značky v ostatních dokumentech označují níže uvedené prameny. Čísla vět u preprintů patří uvedené verzi. Tištěná stránka se zejména u disertace liší od pořadí strany PDF. Uvádím obsah vlastními slovy. „Plný text“ znamená přístup k textu a kontrolu příslušných pasáží, bez opakování historických výpočtů.

## Původ otázky a metod

**[AR00]** Juan Arias de Reyna, [*Complejidad de los números naturales*](https://gaceta.rsme.es/abrir.php?id=258), La Gaceta de la RSME **3** (2000), 230–250, zvláště Conjeturas 1 a 2 na s. 247. [Anglická verze s dodatkem](https://math.colgate.edu/~integers/y19/y19.pdf), *Complexity of Natural Numbers*, Integers **24** (2024), A19, Conjectures 1–2, dodatek a tabulka 2, též [arXiv:2111.03345](https://arxiv.org/abs/2111.03345). Plné texty. První domněnka předpovídá eventualitu přírůstku 3, druhá očekává přirozenou cenu $p(q3^j+1)$. Druhá ve své původní obecnosti neplatí, viz [SS] s. 6, $p=2,q=1094$. Jde o předchůdce afinní otázky. Už ve španělském textu je příklad 107 a 321.

**[AZ]** Harry Altman a Joshua Zelinsky, [*Numbers with Integer Complexity Close to the Lower Bound*](https://math.colgate.edu/~integers/a1self/a1self.pdf), Integers **12A** (2012), John Selfridge Memorial Issue, A1, též **12**(6), 1093–1125, [DOI](https://doi.org/10.1515/integers-2012-0031), [arXiv:1207.4841](https://arxiv.org/abs/1207.4841). Plné texty. Číslování podle Colgate.

* S. 2, vzorec pro maximum $E(k)$ před větou 1. Zejména $E(3j+2)=2\cdot3^j$. Propozice 9 na s. 7 dává nezápornost defektu a jeho monotónnost při násobení třemi. Věta 13 na s. 7–8 dokazuje stabilizaci pro každé číslo. Definice 15 a propozice 16 na s. 9 identifikují lídry.
* Definice 17–18 a propozice 19–20 na s. 10–11 zavádějí aditivní nerozložitelnost a dovolují seskupit faktory libovolné optimální faktorizace. Za propozicí 22 je $4838=2\cdot41\cdot59$. Všechny tři dvojné řezy jsou optimální, plný trojčlen ne. Propozice 23–25 na s. 11–12 přenášejí vlastnosti lídra a stabilitu. Jde o základ pro kontrolu dělitelů, nikoli o tvrzení, že množina řezů tvoří svaz.
* [Starší delší autorský draft](https://hjaltman.github.io/onegendraft.pdf), §§8–11, zvláště Corollary 8.2, Proposition 9.2 a s. 20. Konečné pokrytí pomocí „ternary families“, práce s oddělenými pozicemi a diskuse $p(q3^k+1)$. Autor jej na webu označuje za zastaralý. Slouží jako stopa k metodě.

**[D14]** Harry J. Altman, [*Integer Complexity, Addition Chains, and Well-Ordering*](https://hjaltman.github.io/thesis-FIXED.pdf), PhD, University of Michigan, 2014, [Deep Blue 2027.42/108986](https://hdl.handle.net/2027.42/108986). Kontrola v autorově kopii, dále záznam a části univerzitní kopie.

* Věty 3.4.10 a 3.4.15 předcházejí [W]. Otázky 5.1.11 a 6.5.1 na s. 121 a 183 obsahují všechny tři části pozdější [A18], tabulky 5.1 a 6.1 na s. 122 a 183 již pracují s posloupností poklesů. [S. 182–184](https://hjaltman.github.io/thesis-FIXED.pdf#page=194) oddělují Conjecture 6.4.1 o stabilitě speciálních afinních rodin, analogii pro sčítací řetězce a hustoty. Odkaz [6] v bibliografii je na budoucí *Stability and Self-Similarity*.
* Výsledek E nelze prezentovat jako zavedení pojmu *drop pattern*. Změna kvantifikátoru spočívá v konstrukci vstupu pro libovolný požadovaný vzor.

**[W]** Harry Altman, [*Integer Complexity and Well-Ordering*](https://doi.org/10.1307/mmj/1441116656), Michigan Mathematical Journal **64**(3) (2015), 509–538. Plný text [arXiv:1310.2894v2](https://arxiv.org/pdf/1310.2894), Def. 4.1 a Prop. 4.2, věty 4.10 a 4.15 (s. 13 a 15), věta 1.3. Kladné koeficienty u přítomných monomů, konečné pokrytí lídrů a všech čísel s omezeným defektem včetně přípustné vnější mocniny tří. Odtud plyne omezenost trojkového ciferného součtu při omezeném defektu. Dobré uspořádání typu $\omega^\omega$ samo nekóduje dráhu konkrétního vstupu.

**[R]** Harry Altman, [*Integer Complexity: Representing Numbers of Bounded Defect*](https://doi.org/10.1016/j.tcs.2016.09.005), Theoretical Computer Science **652** (2016), 64–85. Plný text [arXiv:1603.06122](https://arxiv.org/pdf/1603.06122), věta 1.5 (s. 2–3), Def. 2.7, Prop. 2.8–2.9 (s. 8), Prop. 3.14 (s. 17–18), věta 4.9 (s. 28–29). Přesné pokrytí, stromy a omezení stupně. Reprezentace hodnoty některým optimálním výrazem nemusí vyjmenovat všechny možné poslední operace. K tomu je v [REPORT.md](REPORT.md) další argument.

**[A18]** Harry Altman, [*Integer Complexity: Algorithms and Computational Results*](https://math.colgate.edu/~integers/s45/s45.pdf), Integers **18** (2018), A45, 42 stran, vydáno 18. 5. 2018, [Zbl 1448.11019](https://zbmath.org/1448.11019). [arXiv:1606.03635](https://arxiv.org/abs/1606.03635), v1 z 11. 6. 2016, kontrolovaný [plný text v2](https://arxiv.org/pdf/1606.03635) z 21. 12. 2017, 34 stran. Zkontrolovány obě níže srovnávané verze.

| Obsah | arXiv v2 | Integers |
|---|---|---|
| Definice $K,C_*$ a jejich vyčíslitelnost | Def. 1.3–1.4, věta 1.5, s. 2–3 | Def. 2–3, věta 2, s. 3 |
| $\Delta$, hustota, horní meze, neomezenost | §2.4, [otázka 2.5](https://arxiv.org/pdf/1606.03635#page=8), tab. 1, s. 8–9 | §2.4, [otázka 2](https://math.colgate.edu/~integers/s45/s45.pdf#page=10), tab. 1, s. 10–11 |
| Pokrytí lídrů a odhad $v_3$ vyhodnocení | věta 3.23, s. 16 a lemma 6.1, s. 22 | věta 6, s. 20 a lemma 1, s. 27 |
| Kompletní dráha pro zadané $n$ | §6.3, algoritmus 9, od s. 26 | §6.3, algoritmus 9, od s. 32 |
| Minimum nestability kromě 1 podle hodnoty a defektu, 107 | věta 8.2(1)–(2), s. 30 | věta 9(1)–(2), s. 37 |

Autorova tabulka pozoruje např. $4$ u 4 721 323, $(1,2)$ u 1 081 079 a $(1,0,0,1)$ u 153 071 a 169 199. Vzorkování do $3^{15}$ připouští neviděné konce. V textu zmiňuje samostatné dolní svědky $K\ge5$ a $\Delta\ge4$ a absenci viditelného souběhu obou alespoň 3 v tomto výpočtu. Věta o algoritmu a tabulka mají různé důkazní postavení.

**[ID]** Harry Altman, [*Integer Complexity: The Integer Defect*](https://doi.org/10.2140/moscow.2019.8.193), Moscow Journal of Combinatorics and Number Theory **8**(3) (2019), 193–217. [Článek](https://msp.org/cnt/2019/8-3/moscow-v8-n3-p01-p.pdf), [arXiv:1804.07446](https://arxiv.org/pdf/1804.07446), Def. 1.2–1.3 a §1 (preprint s. 2, 6), Def. 2.5–2.6. Odlišuje celočíselný defekt $C(n)-L(n)$ definovaný inverzí maxima od reálného defektu a od rozdílu stabilní a běžné ceny. Znovu uvádí $C(3n)<C(n)$ u 4 721 323.

## Nejtěsnější překryv

**[SS]** Harry Altman a Juan Arias de Reyna, [*Integer complexity: Stability and self-similarity*](https://www.worldscientific.com/doi/10.1142/S1793042126500697), International Journal of Number Theory **22**(6) (2026), 1281–1326, [DOI 10.1142/S1793042126500697](https://doi.org/10.1142/S1793042126500697). [Titulní strana vydavatele v náhledu](https://www.researchgate.net/publication/400986646_Integer_complexity_Stability_and_self-similarity) uvádí 23. 3. 2026, Crossref uvádí číslo z července 2026. Kontroloval jsem metadata, abstrakt a záložku **References** přímo u World Scientific. Plný časopisecký text byl uzamčen. Níže uvedené věty odkazuji výhradně podle [PDF arXiv:2111.00671v6](https://arxiv.org/pdf/2111.00671), [historie verzí](https://arxiv.org/abs/2111.00671) od 1. 11. 2021 do 17. 10. 2025.

* Věty 1.3, 1.9, 1.11 a 1.15 na s. 2–4 popisují derivaci a uzávěr množin defektů. Rozlišují limity, defekty výrazů a realizované optimální ceny.
* §1.3, s. 5–7, věta 1.18 dává přesnou cenu včetně všech vnějších trojek u $a3^k+1$ pro stabilní $a$ a u $b(a3^k+1)$ pro stabilní optimálně rozložené $ab$. Věta 1.20 řeší jednotkový přebytek ceny rozkladu při stabilitě $ab,a$ a pro všechny vnější trojky také při stabilitě $b$.
* Def. 3.1, Prop. 3.9 (s. 18 a 20), Prop. 4.3 (s. 22), věta 5.3 (s. 28–29). Podstatnost je rovnost základní ceny se stabilní cenou vedoucího koeficientu plus stupeň. Výjimečná množina má menší typ uspořádání. Popis úseků stabilních defektů až na konečný symetrický rozdíl neurčuje jednotlivé kroky před stabilizací.
* **Corollary 5.4(1)–(3) a 5.5(1)–(2), s. 32, 36.** Uvolnění hypotéz pomocí stabilních cen. Zejména 5.5(1) má běžnou cenu $b$ a podmínku $b\ne1$, kdežto 5.4(3) řídí ocas od $K(b)$. Jejich kombinace již opakuje vzory s celkovou úsporou jedna, jakmile máme jediný vstup větší než jedna. Důkaz je v reportu.

**[Q]** Harry Altman a Juan Arias de Reyna, *The Complexity of* $q3^k+r$. **Ohlášená práce, bez nalezeného samostatného textu nebo spolehlivě přiřazeného DOI.** Doložitelné jsou níže uvedené záznamy. Neznám čísla vět, dataci ani rozsah jejího rukopisu.

| Doklad | Přesné místo | Co osvědčuje |
|---|---|---|
| [AR23] | [§5.2, s. 11–12](https://arxiv.org/pdf/2302.06224#page=11), bibliografie [12] na s. 12 | Výslovné připsání eventuality běžné ceny $73(3^k+1)+6$ této práci. |
| [AR24] | [§4.2, s. 13–14](https://math.colgate.edu/~integers/y21/y21.pdf#page=13) | Věta o dřívějším důkazu má chybějící odkaz. Položka [8] tohoto článku je soukromá komunikace o jiné části argumentu. |
| [SS] v6 | [§1.3.2, s. 6 a pokračování s. 7](https://arxiv.org/pdf/2111.00671#page=6), [bibliografie [8], s. 38](https://arxiv.org/pdf/2111.00671#page=38) | Autoři avizují obecnější případ stupně jedna. Sousední [9] je jiný projekt o podstatných polynomech. |
| [SS] časopis | [World Scientific, References, položka **[7]**](https://www.worldscientific.com/doi/10.1142/S1793042126500697) | I publikovaná verze ji vede jako *in preparation*. Zde je [8] už *Substantial polynomials are usually most-efficient*. |

**[AR23]** Juan Arias de Reyna, [*Complexity of natural numbers and arithmetic compact sets*](https://arxiv.org/abs/2302.06224), arXiv:2302.06224v1, 13. 2. 2023, [§5.2](https://arxiv.org/pdf/2302.06224#page=11). **[AR24]** Týž, [*Arithmetical Self-Similar Compact Sets*](https://math.colgate.edu/~integers/y21/y21.pdf), Integers **24** (2024), A21, věta 2 s. 8, §4 s. 11 a §4.2 s. 13–14 včetně Remark 2. Plné relevantní oddíly obou verzí. Toto je doložená změna názvu článku o kompaktech. [AR23] uvádí [Q] jako oddělenou práci dvou autorů. Pro $\mathcal K$ je dokázána identifikace s běžnou stabilní cenou. Konstrukci $\mathcal H$ pro pravidlo $+1$ připisuje autor Altmanovi. Pozor na rozdíl mezi běžnou cenou $3k+19$, její stabilitou, srovnáním obou gramatik a konečnou kontrolou jediného $k=21$.
