# Prameny a audit přenosu tvrzení

Pracovní větev A, 18. 12. 2026. U každé položky uvádím přečtené místo v plném textu. Čísla stran u arXivu jsou stránky PDF číslované od jedné. Značka `LITERATURE` se vztahuje na původní tvrzení. Kontrola jeho znění nezahrnuje reprodukci všech výpočtů autorů.

## Složitost a konstrukce

**[I] J. Iraids, K. Balodis, J. Čerņenoks, M. Opmanis, R. Opmanis, K. Podnieks.** [Integer Complexity: Experimental and Analytical Results](https://arxiv.org/pdf/1203.6462v1#page=9), arXiv:1203.6462v1 (2012), §3.1, věta 6 a důsledky 2–3, s. 9–10. Píší $B(n)=C(2^n+1)-2n$. Dosazení $B(n)\le1$ ve větě 6 dává náklady 1, 2 a 1 pro zdvojení, ztrojení a následníka exponentu. Důsledek 2 (K. Balodis) platí pro $n>1$ a počítá všechny jedničky včetně vedoucí. Je to přímo použitelná horní mez na každém exponentu. Neobsahuje odhad četnosti rovnosti.

**[AV] J. Arias de Reyna a J. van de Lune.** [Algorithms for Determining Integer Complexity](https://arxiv.org/pdf/1404.2183v2#page=16), arXiv:1404.2183v2 (2014), s. 16, (9)–(11), tvrzení 8–9. Cena přechodu $n\mapsto bn+r$ se sčítá po cifrách, při rozkladu $b$ se kombinuje přes mezizbytky. Zde se mění funkce z $C(n)$ na $C(2^n-1)-2n$. Krok pro každý násobitel proto vyžaduje samostatný strom.

**[A] K. Amano.** [Integer Complexity and Mixed Binary-Ternary Representation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf#page=7), [ISAAC 2022, DOI 10.4230/LIPIcs.ISAAC.2022.29](https://doi.org/10.4230/LIPIcs.ISAAC.2022.29), vydaná verze.

- §4.1, věta 3 a (7), s. 29:7–8. Pro omezenou Hornerovu cenu $f(n)$ vychází $f(n)\le3{,}587\log_3 n$ na množině přirozené hustoty jedna. Základ $2^a3^b$ má za blok cenu $2a+3b+\min_t d_t(r)$, kde $d_t$ sčítá cifry v pořadí $t$. Při přenosu pomocí [I] je cena $a+2b+\min_t d_t(r)$. I při převzetí autorova výpočtu $E_{17,14}=7941127132545/(2^{17}3^{14})$ by poměr $(45+E_{17,14})/\log_2(2^{17}3^{14})$ byl nad $4/3$. Samotná věta se netýká dané vrstvy.
- Věta 4, s. 29:8, přidává pětku pro horní mez na $C(n)$. Nelze automaticky převzít její cenu pro exponent.
- [§5, s. 29:11–12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol248-isaac2022/LIPIcs.ISAAC.2022.29/LIPIcs.ISAAC.2022.29.pdf#page=11) popisuje volbu dělitele podle zbytku a poměr stacionárních průměrů. Věta 9 dává $C(n)\le3{,}4713\log_3 n$ na množině **logaritmické** hustoty jedna. Algoritmus má 27 720 stavů. Jeho tabulku nepřebírám.

**[S] C. E. Shriver.** [An Application of Markov Chain Analysis to Integer Complexity](https://arxiv.org/pdf/1511.07842v2#page=3), arXiv:1511.07842v2 (2017), věta 2.1, s. 3, lemma 4.1, s. 5–6, tvrzení 4.4 a §4.4, s. 7–8, §6.2, s. 13. Mez $3{,}52\log_3 n$ je opět pro logaritmickou hustotu jedna. Podstatný je rozdíl mezi řetězcem reziduí a dělením konkrétního celého čísla až k jedničce. V této práci se využije jen konečný úsek na rovnoměrném **zbytku** s předem zajištěnou zásobou faktorů, bez podmiňování na koncový stav.

**[KO] S. Konyagin a K. Oganesyan.** [Upper and lower estimates for integer complexity](https://arxiv.org/pdf/2603.20876v2#page=2), arXiv:2603.20876v2 (29. 4. 2026), věty 1–2, s. 2–3, a věta 3 s důkazem v §2, s. 3 a dále. Verze 2 pracuje s $C_{\rm avg}\approx3{,}236$ a přirozeným logaritmem. Uniformní horní mez z věty 1 po dosazení $2^k-1$ má vedoucí koeficient $C_{\rm avg}\ln2>2$ u $k$. Dolní mez z věty 2 pro skoro všechna čísla nelze vztáhnout na samotné Mersennovy hodnoty. Věta 3 průměruje přes mnoho pomocných dělitelů. Obnova z podílu vyžaduje levně vyjádřit zbytek. U exponentu může $r$ následníků stát $r$, což není logaritmické v děliteli. Tento krok zůstává mimo dosah pouhého dosazení.

## Primární data projektu

Zdrojem je [PR #13](https://github.com/Polik9000/integer-complexity-lab/pull/13) na [neměnné revizi 536c5dd](https://github.com/Polik9000/integer-complexity-lab/tree/536c5ddab793c271b338a2e0a3aad023664e9319). Relevantní jsou [§7.2–7.4](../../2026-12-18-mersenne-rank-cs.md), [H-0004](../../../hypotheses/H-0004-rare-tight-exponents.md), [záznam EXP-0009](../../../experiments/EXP-0009-mersenne-rank/README.md), jeho [zpětná](../../../experiments/EXP-0009-mersenne-rank/structures.py) a [dopředná](../../../experiments/EXP-0009-mersenne-rank/density.py) rekurence a [R-0213–R-0214](../../../RESULTS.md). R-0214 je při převzetí označeno `CONJECTURE`. Zde neměním stav centrálních záznamů.
