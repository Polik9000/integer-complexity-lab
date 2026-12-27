# Dodatek · jak PR #37 a #38 mění význam oponovaných tvrzení

Napsáno až po uložení nezávislého verdiktu v commitu `8851718` (větev `research/atlas2-audit-extensions`,
odeslán před otevřením obou PR). Četl jsem tyto materiály:

* [PR #37](https://github.com/Polik9000/integer-complexity-lab/pull/37) na `5f70f55f5094d9b7a996cf289ef8db4226c8d86f`:
  `research/atlas3-digit-bound/` README, PROOF §1–3, FAMILIES, CHECKS;
* [PR #38](https://github.com/Polik9000/integer-complexity-lab/pull/38) na `bbb67d7c34416c108c598e1b4310a346c00a39a6`:
  `research/atlas3-density/` README, BASELINE, ENDPOINT a úvod PATTERNS.

**Důkazy z PR #37 a #38 jsem neoponoval.** Oba PR je samy označují jako autorsky zkontrolované ruční důkazy
(`PROVEN` podle projektu) bez nezávislé oponentury a bez Leanu. Závěry níže jsou proto podmíněné jejich správností.
Verdikty o správnosti z [posudku](POSUDEK.md) se nemění. Mění se jejich váha a role.

## Přehled

| # | Verdikt (beze změny) | Co se mění, pokud PR #37/#38 obstojí |
|---|---|---|
| 1 | CORRECT | PR #38 (16) dává řádově silnější mez. Bod 1 přestává být nejsilnějším výsledkem o počtu. PR #38 nezávisle potvrzuje obě jeho varianty. PR #37 by umožnil odstranit závislost na Altmanově pokrytí. |
| 2 | CORRECT, CONDITIONAL | Je to přesně jeden schod věty PR #37. Stal by se `PROVEN` bez pokrytí, včetně $C(N_5)=243$. Výpočet z PR #33 a mé kontroly jsou naopak nezávislým výpočetním potvrzením PR #37 pro $\delta<4{,}75$. |
| 3 | CORRECT, není nové | 25 certifikovaných minim splňuje podmínku (27) PR #38. Jsou to tedy explicitní semínka pro jeho přenosovou větu. |
| 4 | CORRECT | Hlavní výsledky PR #38 Lemma P ani `allHeads` nepotřebují. Formální lemma zůstává užitečné jen pro trasu bodu 1. |
| 5 | implikace CORRECT, premisa otevřená | PR #38 potvrzuje, že mez $X^c$ je otevřená, a ukazuje překážku pro lineární počet pozic. Rozhraní formální redukce by mělo odpovídat jeho metodě počítání výjimek. |

## Bod 1 · koeficient $1/\ln2$

* **Řádově překonáno.** PR #38 tvrdí
  $\#\{n\le X:3\nmid n,\ C(3n)<C(n)+3\}\ge\exp(\kappa\sqrt{\ln X}\,\ln\ln X)$
  s existenčním $\kappa>0$ (ENDPOINT, (16)). To převyšuje $\exp(A(\ln\ln X)^2)$ pro každé pevné $A$. Množina je
  stejná jako ve variantě $F_1$ z bodu 1, protože $3\nmid N=a3^k+b$. Bod 1 by pak měl hodnotu hlavně jako
  krátká, téměř formalizovaná trasa s explicitní konstantou. Patřil by nanejvýš do poznámky nebo úvodní části
  článku s (16), ne jako samostatná věta. Moje publikační doporučení z posudku tím oslabuji.
* **Nezávislá shoda.** BASELINE v PR #38 rekonstruuje obě varianty se stejnými parametry
  ($\ell=\lfloor L/8\rfloor$, $k=6\ell$, $r=\lfloor\theta\log_2L\rfloor$, podvýběr $[3,\lfloor\ell/10\rfloor]$)
  a se stejnými závislostmi (R-0356, R-0358, R-0394). Krok $F(1,3^jc)=s_3(c)$ zdůvodňuje stejně jako já
  (Hornerova cesta, $s_3\le C$, násobitele jen mocniny 3). Můj `Review.F_one` je jeho formální verzí.
  Rozpor s mým verdiktem jsem nenašel.
* **Literatura.** PR #37 dává ruční důkazy $s(n)<2^{\delta(n)+c_\infty}$ a $K_{\max}(D)<(T/4)2^D$ bez pokrytí.
  Těmi lze v prahu $\kappa_W$ nahradit W i $V_W$ a odstranit závislost bodu 1 na Altman 2015 Thm 4.10.
  Koeficient se nezmění. Báze 2 zůstává a PR #37 ji dokonce zpřesňuje až na konstantu. $1/\ln2$ tak zůstává
  stropem této metody.

## Bod 2 · konstanta $c_5$

* **Speciální případ.** Věta PR #37 tvrdí pro $d_r\le D<d_{r+1}$
  $\max_{\delta(n)\le D}(\log_2s-\delta)=c_{r+2}$ s maximy právě $3^jX_r$. Pro $r=3$ je
  $X_3=N_5$, $d_3\approx4{,}6081\le4{,}75<d_4\approx5{,}6081$, takže bod 2 je přesně tento schod.
  Kdyby PR #37 obstál, platil by bod 2 jako `PROVEN` bez Altmanovy věty a bez `cover.py`.
* **$C(N_5)=243$.** Argument „jedné jednotky rezervy“ z FAMILIES dává pro $s(N_5)=2^7$ a $l=243$ postačující
  test $N_5^3\ge3^{238}$. Ověřil jsem ho (platí $3\log_3N_5\approx238{,}39$). Úspora jedné jedničky by
  zdvojnásobila váhu nad $2^{c_\infty}$. Za předpokladu PR #37 je tedy $C(3^jN_5)=243+3j$ dokázáno.
  Odpadá i výhrada B-6 z posudku.
* **Opačný směr.** Výpočet z PR #33 a moje kontroly (`ubound.py`, `covercheck.py`, režim `strict`) potvrzují
  zcela jinou metodou první čtyři schody věty PR #37 pro **všechna** $n$ s $\delta(n)<4{,}75$. Podmínkou je
  Altmanova věta a úplnost pokrytí. CHECKS v PR #37 tuto shodu uvádí z opačné strany.
* **Nová konečná kontrola.** [h0010scan.c](h0010scan.c) prošel všech $n\le4\cdot10^9$. Maximum
  $\log_2s-\delta$ je $2{,}391885155267701$ v jediném bodě $n=1934950400=N_3$, tedy $c_3$. Žádné jiné $n$ není
  v toleranci $10^{-6}$. Rezerva pod $c_\infty$ je $7{,}83\cdot10^{-10}$ (44,5 s). Jde o `COMPUTATIONALLY VERIFIED`
  pro konečný rozsah a o nutnou, nikoli postačující podmínku.
* **Zastarání důsledků.** Důsledky „H-0010 pro $n<3^{107}$“ a „ostrá forma pro $n<3^{70}$“ z posudku by
  pohltilo univerzální tvrzení PR #37. Nadále je uvádím jen jako podmíněné výsledky pro případ, že PR #37
  neobstojí.

**Doporučený status:** do nezávislé oponentury PR #37 ponechat u bodu 2 CONDITIONAL. Po přijetí PR #37
převést na `PROVEN` s odkazem na PR #37 a výpočet ponechat jako křížovou kontrolu.

## Bod 3 · minima vzorů

PR #38 (PATTERNS) dokazuje pro každý pevný vzor poklesů s konečným nosičem alespoň
$\exp(\lambda(\ln X)^{1/3}\ln\ln X)$ realizací. Podmínkou je semínko $a\ge2$, $3\nmid a$ s
$$\gamma(a)\ge\Delta(a),\qquad s_3(a)\ge1+\Delta(a). \tag{27}$$
Existenci semínek bere z věty E z PR #30. Certifikovaná minima z bodu 3 jsou přirozenými explicitními semínky.
Mají totiž certifikovaný celý vzor včetně stabilního konce. Podmínku (27) jsem ověřil u 27 přesných svědků
s $3\nmid w$. Svědci 10929 a 44812401 jsou násobky 3 a vypadávají.

* $s_3(w)\ge7>1+\Delta(w)$ platí u všech.
* 23 svědků je prvočísel, takže $\gamma=+\infty$.
* $2657849=1511\cdot1759$: $\gamma=24+24-44=4\ge\Delta=3$. $40324589=23\cdot1753243$: $\gamma=11+45-52=4\ge4$.
  Dolní meze $C_*(1511)\ge24$, $C_*(1759)\ge24$, $C_*(23)\ge11$ a $C_*(1753243)\ge45$ certifikoval `tailcert.py`
  nad `alt5`.
* $93019847=251\cdot370597$ a $36727331=307\cdot119633$ zůstávají nerozhodnuté. Viditelné $\gamma$ se rovná
  přesně $\Delta$ (4 a 3), ale potřebné meze $C_*(370597)\ge41$ a $C_*(119633)\ge38$ leží mimo rozsah pokrytí.
  Vyžadovaly by defekt $5{,}02$ a $5{,}09$, tedy více než $4{,}75$.

Pro 25 vzorů tak (29) z PR #38 plyne bez věty E, podmíněně jen jeho přenosovou větou a pokrytím `alt5`.
Hlava 107 z PR #38 je mimochodem jeden z „dalších přesných“ výsledků auditu: $C_*(107)=15$, tedy $K=\Delta=1$,
shodně s $C(321)=18$. Samotná minima PR #38 nemění.

## Bod 4 · `AllHeads.lean`

PR #38 počítá na jiné rodině, $107H_P$ s $H_P=3^L+\sum_{p\in P}3^p$. Výslovně uvádí, že (16) nepotřebuje vstupy
z Atlasu II. Lemma P a `allHeads` používá jen BASELINE pro kontrolu bodu 1. Formální výsledek je dál správný.
Jeho role se ale zužuje na formalizaci trasy, která je řádově překonaná.

## Bod 5 · opravená redukce

* PR #38 výslovně uvádí, že dolní mez $X^c$ s pevným $c>0$ dokázat nedokázal. Premisa `DomainMargin` tedy
  zůstává otevřená i po PR #38.
* Na konci ENDPOINT PR #38 popisuje překážku: faktor $(r^2/W)^d$ brání lineárnímu počtu volných pozic. To
  potvrzuje závěr posudku. Jádrem otevřeného problému je přechod od $r\approx\sqrt L$ (případně $\log L$ v bodě 1)
  k $r\asymp L$, a to `DomainMargin` přesouvá do předpokladu.
* Metoda PR #38 nevyžaduje rezervu pro každý člen. Počítá výjimečné masky a dokazuje závěr pro podíl $1-o(1)$
  z nich. Pro další formální práci proto doporučuji rozhraní ve stylu `SubCount`: rezerva jen na dané podmnožině
  masek s dolní mezí její velikosti. Zároveň je třeba zobecnit rodinu z $a3^k+b$ s hlavou $3^\ell+\dots+11$ na
  součiny typu $107H_P$. Oprava domény ze sekce 5 posudku platí beze změny.

## Reprodukce

```
gcc -O2 -o h0010scan h0010scan.c -lm
./h0010scan "$T"      # 44,5 s; max 2.391885155267701 v n = 1934950400, BELOW c_inf
python3 tailcert.py "$T" "$COV/alt5" 5 19 20 1511:24 1759:24 23:11 1753243:45 251:18 307:18   # vše certifikováno
python3 tailcert.py "$T" "$COV/alt5" 5 19 20 370597:41    # odmítnuto: mimo rozsah pokrytí
python3 tailcert.py "$T" "$COV/alt5" 5 19 20 119633:38    # odmítnuto: mimo rozsah pokrytí
```

`T` a `COV` jsou definovány ve [VYPOCTY.md](VYPOCTY.md). Viditelné hodnoty $C$, $C_*$ a $s_3$ svědků jsem
četl přímo z tabulky. U svědků jde o hodnoty certifikované v bodě 3.
