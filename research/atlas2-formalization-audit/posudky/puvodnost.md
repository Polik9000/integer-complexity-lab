# Původnost a kontrola literatury k PR #34

Posudek k 26. 12. 2026 (UTC). Auditovaná revize je `afaa260b3f3eb2186c1112396678a887c81560f2` (PR #34, větev
`research/atlas2-exponential-lean`). Srovnávací revize jsou PR #32 `55a658676d225ed96fc865cfdc28e9222249f496`
a PR #33 `63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35`. Část auditu: originalita a literatura. Nikoho jsem nekontaktoval
a nic jsem nikam neodesílal. Soubory PR #34 ani `BIBLIOGRAPHY.md` jsem neměnil.

Posuzuji dvě hlavní věty PR #34:

- **(D)** dolní mez $K_{\max}(D)\ge 3^{\lfloor D/3\rfloor-1}$ pro reálné $D\ge9$ (R-0399),
- **(H)** horní mez $K_{\max}(D)\le 4096(D+2)^2\,2^D$ pro reálné $D\ge0$, bodově
  $K(m)\le4096(\delta_{\rm st}(m)+2)^2\,2^{\delta_{\rm st}(m)}$ (`UPPER.md`).

Správnost důkazů ani formalizace v tomto posudku nehodnotím. To dělají jiné části auditu. Zde jde jen o to, co
už stojí v literatuře, co z ní krátce plyne a co zůstává nerozhodnuté.

## Shrnutí

1. **Explicitní horní mez pro $K$ v literatuře není.** Altman ji opakovaně uvádí jako otevřenou otázku (disertace
   2014, Question 5.1.11 a 6.5.1; arXiv:1606.03635v2, §2.4, Question 2.5; Integers 18 (2018) A45, Question 2).
   Ani v novějších pracích z let 2022–2026, které jsem našel, žádná taková mez není. Výsledek hledání, `OBSERVATION`.
2. **Neexplicitní omezení $K$ funkcí $\delta_{\rm st}$ zřejmě plyne už z Altmana 2018.** Opírá se o Lemma 6.1,
   důkaz správnosti algoritmu 8 a konečnost pokrytí. Altman to nevyslovuje. Odvození je moje (oddíl 3.2) a nikdo
   ho nezávisle nezkontroloval, proto `UNVERIFIED`. Pokud platí, novinkou (H) není samotná existence meze. Novinkou
   je explicitní tvar s konstantou, důkaz bez pokrývací věty a bez klasifikace a formalizace v Leanu.
3. **Tvar $2^{\delta+O(\log\delta)}$ se dal čekat.** Altmanovy nízkodefektní polynomy stupně $\le\lfloor r\rfloor$
   jsou multilineární, mají tedy nejvýše $2^{\lfloor r\rfloor}$ monomů. Projekt tuto kvantifikaci provedl už
   v R-0356/R-0358, jde o vnitřní výsledek s návazností na literaturu. Strom `Pack` v `UPPER.md` je vlastně tatáž
   struktura, jen sestavená zvlášť pro každé číslo indukcí přes optimální výraz.
4. **Na neomezenost $K$ se Altman výslovně ptá.** V literatuře jsem nenašel výsledek, který by ji dokazoval. Tím
   méně exponenciální růst v $\delta_{\rm st}$. Výsledek (D) se proto podle nalezené literatury jeví jako nový.
   Rodiny Altmana a Ariase de Reyny (arXiv:2111.00671v6, Cor. 5.4 a 5.5) dávají nestabilní čísla, ale nedávají
   velké $K$.
5. **Prioritní riziko není rozhodnuto.** Altman a Arias de Reyna ohlašují dvě nepublikované práce (in preparation
   ve v6 z 17. 10. 2025). Jedna se jmenuje „The Complexity of $q3^k+r$“, a svědci v (D) mají přesně tvar
   $3^kA+b$. Na arXivu jsem je do 26. 12. 2026 nenašel.
6. **Analogie existuje pro adiční řetězce.** P. Masierak (arXiv:2611.37265v1, 27. 11. 2026) dává efektivní
   horizont stabilizace $\ell(2^tn)-t$. Používá stejnou základní myšlenku: rozvinout optimální objekt do nejvýše
   $2^f$ listů a omezit přenosy. Jeho mez ale závisí na $\log_2 n$, kdežto (H) je stejnoměrná v $m$. Pro integer
   complexity to není prioritní konflikt, odborný článek by ho ale měl citovat.
7. **Citace v `UPPER.md` jsou správné.** Čísla vět, stránky i obsah sedí pro arXiv:1310.2894v2 a 1207.4841v1.
   Ověřené řádky `ORIGINALITY.md` z PR #33 jsou přesné.
8. **Formalizace.** Dřívější formalizace integer complexity v Leanu existují: základní definice, Selfridgeova mez,
   $\|3^n\|=3n$, definice defektu a stability. Formalizaci existence stabilizace, $K$, $C_*$, $\delta_{\rm st}$
   nebo jakékoli meze pro $K$ jsem nenašel. Pro Coq/Rocq ani Isabelle jsem nenašel nic.

## 1. Metoda a reprodukovatelnost

Všechny primární texty jsem stáhl do pracovního adresáře mimo repozitář a převedl `pdftotext -layout`
(poppler 24.02.0). Čísla stránek jsou **stránky PDF** podle oddělovačů stránek z `pdftotext`. U arXiv:1310.2894v2,
1207.4841v1 a 1606.03635v2 se shodují s tištěným číslováním v záhlaví. U disertace uvádím obojí. Hashe pěti hlavních
PDF, disertace a článku v Integers se **shodují** s hodnotami, které už jsou v `BIBLIOGRAPHY.md`. Jde tedy o tytéž
soubory jako při dřívějších kontrolách projektu.

| Soubor | Verze | SHA-256 |
|---|---|---|
| arXiv:1207.4841 | v1, 20. 7. 2012 (jediná verze) | `5ee225ff737b4f308c0502534074f45ddc6c1d324658494f65e413b8122d4137` |
| arXiv:1310.2894 | v2, 26. 8. 2015 | `fd855da50ccd001777e6e528b810ae6c76c2ebbe327c22a0c501193b763c1dfe` |
| arXiv:1603.06122 | v1, 19. 3. 2016 (jediná verze) | `70469ee62f2febd7b10eac0a59d097428d3065dc8345aac5fac3e3473f143fea` |
| arXiv:1606.03635 | v2, 21. 12. 2017 | `12736a9822b331c2b12ee2788a40ceae1888351eee0d7b936a34790ad455ceae` |
| Integers 18 (2018) A45, `math.colgate.edu/~integers/s45/s45.pdf` | časopisecká | `9d64650efa9b05bc2c82dd052055de21373ca45cba192153714661d652768507` |
| arXiv:2111.00671 | v6, 17. 10. 2025 | `93778bb4fb0f1f6a7341107a0890c08cc790700896bfc3e22e916d3ba43512dd` |
| Disertace, `hjaltman.github.io/thesis-FIXED.pdf` | autorská kopie | `76441b8abdf913fb2bda0e35e474447e01da4e511e5a99cdc368a11f80e1462b` |
| arXiv:2611.37265 (Masierak) | v1, 27. 11. 2026 | `6f0fef78f85be353b28b16470a6112f41f6e174f07a021983e229665ea38a641` |

Hlavní příkazy (síť přes proxy prostředí, každý běh trval sekundy):

```bash
for id in 1310.2894 1207.4841 1603.06122 1606.03635 2111.00671; do
  curl -sS -L -o "$id.pdf" "https://arxiv.org/pdf/$id"; done
curl -sS -L -o thesis.pdf https://hjaltman.github.io/thesis-FIXED.pdf
curl -sS -L -o s45.pdf https://math.colgate.edu/~integers/s45/s45.pdf
curl -sS -L -o 2611.37265.pdf https://arxiv.org/pdf/2611.37265v1
sha256sum *.pdf; for f in *.pdf; do pdftotext -layout "$f" "${f%.pdf}.txt"; done
# hledání na arXivu (API), seřazeno podle data:
#   ti:"integer complexity", abs:"integer complexity", all:"integer complexity",
#   all:"stabilization length", all:"stable defect", all:"low-defect", abs:"stable complexity",
#   all:"unstable numbers", au:"Harry Altman", au:Arias_de_Reyna_J, au:Zelinsky_J, all:"Mahler-Popken"
curl -sS "https://export.arxiv.org/api/query?search_query=<dotaz>&max_results=100&sortBy=submittedDate&sortOrder=descending"
# citace (OpenAlex), filter=cites:<W-id> pro 8 prací Altmana a spol. (ID v oddíle 6)
curl -sS "https://api.openalex.org/works?filter=cites:W2421666097&per-page=100&sort=publication_year:desc"
# GitHub: hledání repozitářů (bez přihlášení)
gh api -X GET search/repositories -f q='"integer complexity" lean'
```

Doplňkově jsem prohledal text těchto PDF na výrazy `stabil`, `stable` a `K(n)`: arXiv:2603.20876v2, 2211.02995v1,
2111.03345v1, 2211.04379v1, 2411.19364v1, 2403.20073v2, 2308.10301v2, 1804.07446v4, 1409.0446v1 a 2302.06224v1.
Jen 1804.07446v4 (§1.4, s. 6) a 2302.06224v1 se stabilitou zabývají. Ani jeden nedává mez pro $K$.

**Omezení hledání.** Semantic Scholar vrátil u čtyř z pěti dotazů na citace chybu 429. Fungoval jen dotaz na
2111.00671. Výsledky byly 2111.03345, „Arithmetical self-similar compact sets“ a Blanchi 2026, viz níže. zbMATH Open
API vrátilo 502. Vyhledávání v kódu na GitHubu bez přihlášení nefunguje, použil jsem jen hledání repozitářů. Google
Scholar, MathSciNet a nepublikované rukopisy jsem neprohledal. Práci K. Amana (ISAAC 2022, LIPIcs 248, 29:1–29:16),
kterou cituje 2111.00671v6, jsem nečetl. Negativní závěry („nenalezeno“) mají proto jen sílu
výsledku hledání.

## 2. Tabulka ověření

„Ano“ znamená, že jsem znění na uvedeném místě sám přečetl v uvedeném PDF. „Částečně“ znamená, že jsem ověřil jen
číslování nebo provedl fulltextové hledání bez úplného čtení.

| Tvrzení | Zdroj | Přesné místo | Co bylo ověřeno | Ověřeno |
|---|---|---|---|---|
| Pro každé $m$ existuje $K$ se stabilním $3^Km$. Důkaz žádnou mez nedává. | Altman, Zelinsky, arXiv:1207.4841v1 | Thm 2.5 a poznámka pod důkazem, s. 6 | Doslova: „it yields no upper bound on such a K. We will give a more constructive proof and show how to compute such a K in [3].“ | ano |
| $K(n)$ je vyčíslitelná funkce, stabilní čísla tvoří vyčíslitelnou množinu. | Altman, arXiv:1606.03635v2 | Thm 1.5, s. 3 | Znění všech tří bodů | ano |
| Explicitní horní mez pro $K$ není známa. Je otázkou, zda může být $K$ libovolně velké. | tamtéž | §2.4, s. 8, Question 2.5 | Doslova: „we have not provided any explicit upper bound on it“. Question 2.5: „What is an explicit upper bound on K(n) … Can K(n) and Δ(n) get arbitrarily large, or are they bounded?“ | ano |
| Totéž v časopisecké verzi. | Integers 18 (2018) A45 | §2.4, Question 2, s. 10 (s. 11: NP a mez na $K$) | Znění otázky a věty „not provided any explicit upper bound“ | ano |
| Totéž v disertaci. | Altman, disertace 2014 | Question 5.1.11, tištěná s. 121 (PDF 133). Question 6.5.1, tištěná s. 183 (PDF 195) | Znění obou otázek | ano |
| Lemma 6.1: $v_b(f(b^{k_1},\dots))\le\sum_{a>0}(\lfloor\log_b a\rfloor+1)-1$ pro $f$ s nezápornými koeficienty a **nenulovým konstantním členem**. | arXiv:1606.03635v2 | Lemma 6.1, s. 22, důkaz s. 22–23 | Znění i celý důkaz (přenosy při postupném přičítání) | ano |
| Pro $K(n)>0$ je $3^{K(n)}n$ vůdce a efektivně ho 3-reprezentuje nějaké $(f,C)\in S_i$. | tamtéž | Algoritmy 7 a 8 a důkaz jejich správnosti, s. 23–25 | Přečten důkaz správnosti obou algoritmů | ano |
| Konečná množina $S_r$ nízkodefektních dvojic stupně $\le\lfloor r\rfloor$ pokrývá $B_r$. Konstrukce je indukcí přes Thm 2.9. | Altman, arXiv:1310.2894v2 | Thm 4.10, s. 13, důkaz s. 13–14 | Znění a konstrukce pěti typů prvků. Explicitní meze velikosti koeficientů v textu nejsou. | ano |
| Nízkodefektní polynomy jsou multilineární, mají nezáporné celé koeficienty a nenulový konstantní i vedoucí koeficient. | tamtéž | Prop. 4.2, s. 10 | Znění a důkaz. Z multilinearity plyne nejvýše $2^{\deg}$ monomů (můj triviální závěr). | ano |
| Rozklad prvků $B_{(k+1)\alpha}$ do pěti tvarů | arXiv:1207.4841v1 | Thm 4.4, s. 11 | Znění | ano |
| Klasifikace čísel s $\delta<1$ | tamtéž | Thm 1.6, s. 3–4 | Znění | ano |
| Klasifikace pod $12\delta(2)$, všechna čísla $n>1$ v ní jsou stabilní | tamtéž | Thm 5.1, s. 14 | Znění včetně závěrečné věty o stabilitě | ano |
| Truncation a pokrytí. O $K$ ani o explicitních mezích nic. | Altman, arXiv:1603.06122v1 | celý text | Fulltextové hledání (`stabil`, `K(n)`, `explicit`, `effective`). Úvod a abstrakt přečteny. | částečně |
| Definice $K$, vyčíslitelnost, stabilita rodin $b(a3^k+1)$ pro velká $k$. Mez pro $K$ ani neomezenost nevyslovují. | Altman, Arias de Reyna, arXiv:2111.00671v6 | Def. 2.10 a Thm 2.11 s. 9, Thm 1.18 s. 6, Cor. 5.4 s. 32, Cor. 5.5 s. 36 | Znění vět. Hledání `arbitrarily`, `unbounded`, `explicit`, `bound on K`. | ano (věty), částečně (zbytek textu) |
| Ohlášené práce [8] „The Complexity of $q3^k+r$“ a [9] „Substantial Polynomials Are Usually Most-Efficient“ jsou in preparation. | tamtéž | References, s. 38 | Znění seznamu. Hledání na arXivu podle autorů (26. 12. 2026) je nenašlo. | ano |
| $\|107\|=16$, 321 je stabilní vůdce, proto $C_*(107)=15$ (k řádku PR #33) | arXiv:1606.03635v2 | s. 2 a Thm 8.2 s. 30–31 | Znění | ano |
| Efektivní horizont stabilizace pro adiční řetězce, závislý na $\lambda(n)=\lfloor\log_2n\rfloor$ | Masierak, arXiv:2611.37265v1 | Thm 3.1 a důkaz, s. 3–4 | Znění, rozvinutí do $\le2^f$ listů, mez přenosů $M-1$, gap lemma. $H(n,a)=(2F+1)(\lambda(n)+U)+U$, $F=4a$, $U=2^F-1$. | ano |
| Žádná práce z let 2022–2026 nedává explicitní mez $K$ ani neomezenost $K$. | arXiv API, OpenAlex (citace 8 prací), webové hledání | oddíl 1 | Seznamy prací a fulltextové hledání v 10 PDF | ano jako výsledek hledání |
| Lean: `complexity_three_pow` je v repozitáři stále `sorry`, ale je u něj odkaz na externí formální důkaz (Palomar, 18. 12. 2026). `complexity_two_pow` zůstává otevřené. | google-deepmind/formal-conjectures, `main` = `d3dbc6f0` | `FormalConjectures/Mathoverflow/75792.lean` (SHA-256 `a35dac75…`) | Zdrojový text souboru | ano |
| Lean: Selfridgeova mez, $\|3^k\|=3k$, `defect`, `IsStable`. Nic o $K$ ani o stabilizační větě. | BrettKnox/open-problems-lab, HEAD `cfce50d3` | `OpenProblemsLab/IntegerComplexity.lean` (SHA-256 `e3ef5b6f…`) | Seznam vět a definic | ano |
| Lean/Mathlib: důkaz $\|3^n\|=3n$ | alpalbayrak91-boop/mathoverflow75792-complexity-three-pow-palomar, HEAD `c3bdd737` | README (SHA-256 `9e2a4ba0…`) | README. Zdrojový kód jsem nesestavoval. | částečně |
| Lean: facebookresearch/atlas-lean, `IntegerComplexity*.lean` | jen podle `BIBLIOGRAPHY.md` (kontrola projektu z 25. 11. 2026) | — | Znovu neověřeno | ne |
| Coq/Rocq, Isabelle | hledání repozitářů na GitHubu, webové hledání | — | Nic nenalezeno | ano jako výsledek hledání |

## 3. Otázka 1: explicitní horní mez pro $K$ podle defektu

### 3.1 Co literatura výslovně říká

- Altman a Zelinsky 2012 dokazují existenci $K$ a výslovně dodávají, že důkaz žádnou mez nedává
  (arXiv:1207.4841v1, s. 6).
- Altman 2016/2018 dokazuje vyčíslitelnost $K$ (Thm 1.5). Pak píše: „we have not provided any explicit upper
  bound on it“ a klade Question 2.5. V časopisecké verzi jde o Question 2 na s. 10. Na s. 11 časopisecké verze
  dodává, že explicitní mez na $K$ by mohla umožnit zařadit otázku $\|n\|_{\rm st}\le k$ do NP.
- Disertace 2014 obsahuje tutéž otázku jako Question 5.1.11 a 6.5.1.
- Altman a Arias de Reyna (v6, 2025) mají u svých rodin jen tvrzení typu „it is possible to algorithmically compute
  how large K needs to be“. Jde o práh v parametru $k$ rodiny, ne o mez pro $K(n)$, a je vyčíslitelný, ne explicitní.
- Novější práce z let 2022–2026 (Zelinsky 2022, Kumar a spol. 2022, He 2023, Campbell 2024 a 2026, Zhang 2024,
  Arias de Reyna 2023, Konyagin a Oganesyan 2026, Correia 2026, Burciaga 2026, Blanchi 2026) mez pro $K$
  neobsahují. U některých jsem četl jen abstrakt nebo prohledal text, viz oddíl 1 a 6.

**Závěr:** explicitní funkci $\delta$ ani $\delta_{\rm st}$, která by shora omezovala $K$, jsem v literatuře nenašel.
Nenašel jsem ani tvar $2^{\delta+O(\log\delta)}$ či $\exp(O(\delta))$, ani explicitní mez v $n$. (`OBSERVATION`,
výsledek hledání.)

### 3.2 Co z literatury plyne bez explicitních konstant

Z přečtených míst arXiv:1606.03635v2 skládám toto krátké odvození:

1. Zvolme $\alpha\in(0,1)$ a $i$ s $\delta_{\rm st}(n)<i\alpha$. Algoritmus 6 vytvoří konečnou dobrou pokrývku
   $S_i$ množiny $B_{i\alpha}$.
2. Podle důkazu správnosti algoritmu 8 (s. 24–25) je pro $K(n)>0$ číslo $3^{K(n)}n$ vůdce s defektem
   $\delta_{\rm st}(n)<i\alpha$. Efektivně ho tedy 3-reprezentuje nějaké $(f,C)\in S_i$.
3. Polynom $f$ má nenulový konstantní člen (Prop. 4.2 v arXiv:1310.2894v2). Lemma 6.1 dává
   $K(n)\le v_3(3^{K(n)}n)\le V(f):=\sum_{a>0}(\lfloor\log_3a\rfloor+1)-1$.
4. Množina $S_i$ je konečná a vyčíslitelná, proto $K(n)\le G(\delta_{\rm st}(n))$ s vyčíslitelnou funkcí
   $G(D)=\max_{f\in S_{\lfloor D/\alpha\rfloor+1}}V(f)$.

Altman tento závěr nevyslovuje a sám ho popisuje jen jako nástroj algoritmu 7. **Status: `UNVERIFIED`.** Jde
o moje odvození, které nikdo nezávisle nekontroloval. Všechny tři vstupy jsem však v textu přečetl. PR #33 došel
v `ORIGINALITY.md` k obdobnému závěru: při známé mezi hmoty koeficientů je horní mez pro $K$ krátkým důsledkem
lemmatu 6.1.

Explicitní tvar vyžaduje omezit velikost koeficientů v $S_r$. Altman to v literatuře neudělal. Projekt to provedl
ve větě W (R-0356, T0031): nejvýše $2^{k-1}$ monomů a koeficienty $\le3^{c_\alpha k^2}$. Tím vznikla mez R-0358
$K\le2^{\delta_{\rm st}+O(\log(\delta_{\rm st}+2))}$. Je to vnitřní výsledek projektu se statusem `PROVEN`
vůči `LITERATURE`, nikoli publikovaná literatura.

### 3.3 Co je na (H) nové

- **Explicitní tvar s konstantou** $4096(D+2)^2\,2^D$, stejnoměrný v $m$. V publikované literatuře nenalezen.
- **Důkaz bez pokrývací věty a bez klasifikace.** Thm 4.10, Thm 4.4 ani Thm 1.6 nevstupují jako předpoklad.
  V `Packing.lean` to přímo uvádí komentář u `estimate`. Nezávislost v Leanu ověřují jiné části auditu.
- **Explicitní mez i v $n$.** Elementární důsledek, odvodil jsem ho sám, `UNVERIFIED`. Pro $n>1$ platí
  $\delta_{\rm st}(n)\le\delta(n)\le3\log_2n-3\log_3n=(3-3\log_32)\log_2n$, kde $3-3\log_32\approx1{,}10721$.
  Z (H) tak plyne $K(n)\le4096\,(1{,}1073\log_2n+2)^2\,n^{1{,}1073}$. Je to explicitní mez v $n$ a odpovídá na
  část „explicit upper bound on K(n)“ Altmanovy otázky. Projektová mez $n^{0{,}3503+o(1)}$ (R-0358, opřená
  o Konyagina a Oganesyanovou 2026) je silnější, ale není explicitní v konstantách.
- **Mez není optimální.** Mezi bázemi $3^{1/3}\approx1{,}442$ z (D) a $2$ z (H) zůstává mezera. To otevřeně
  uvádí i `REPORT.md`.

## 4. Otázka 2: exponenciální dolní mez a neomezenost $K$

- Altman (disertace 2014, arXiv 2016/2017, Integers 2018) se výslovně ptá, zda $K$ může být libovolně velké.
  Uvádí empirická data: největší dolní mez $K(n)\ge5$ pro 17 čísel, nejmenší z nich je 3643 (arXiv:1606.03635v2,
  s. 8, tabulka 1 na s. 9).
- Altman a Arias de Reyna (v6) dávají pro velká $k$ přesné složitosti rodin $b(a3^k+1)3^\ell$. Cor. 5.4(3)
  a 5.5(2) však platí pro $\ell\ge K(b)$. Podle mého čtení mají čísla rodiny $K\le K(b)$, takže velké $K$ nevzniká.
  Pro $a=1$, $b=107$ vzniká nekonečně mnoho nestabilních čísel, jak uvádí PR #33. Slovo „unbounded“ se v textu v6
  neobjevuje a „arbitrar…“ jen ve větě „an arbitrary combination of addition and multiplication“ v abstraktu.
- V pracích z let 2018–2026, které jsem našel, není důkaz neomezenosti $K$, natož mez $3^{D/3-O(1)}$.

**Závěr:** podle nalezené literatury odpovídá (D) kladně na Altmanovu otázku „Can K(n) get arbitrarily large?“
a navíc dává exponenciální růst v $\delta_{\rm st}$. Jeví se jako nový výsledek (`OBSERVATION` o stavu literatury).
Neomezenost jako taková patří podle PR #33 už do vnitřního projektu Atlas I, nikoli do literatury.

**Nerozhodnuté prioritní riziko.** Altman a Arias de Reyna ohlašují práci „The Complexity of $q3^k+r$“
(in preparation, v6, s. 38). Svědci v (D) mají tvar $N=3^kA+b$. Tato práce mi nebyla dostupná a na arXivu jsem
ji nenašel. PR #33 uvádí, že se ji nepodařilo získat ani jemu.

## 5. Otázka 3: technika `UPPER.md` ve srovnání s literaturou

| Prvek v `UPPER.md` a Leanu | Nejbližší místo v literatuře | Shoda a rozdíl |
|---|---|---|
| `Pack n j L`, strom součtů hloubky $\le j$ s listy $3^ka$, $a\le3^L$. `Pack.mul` je distributivita. | Nízkodefektní polynomy, operace $\otimes$ (1310.2894v2, §4, Prop. 4.2). Hodnota multilineárního polynomu v mocninách 3 je součet $\le2^{\deg}$ členů $a\cdot3^e$. | Strukturně stejná informace: počet členů a šířka koeficientů. Rozdíl: `Pack` se sestavuje pro každé číslo zvlášť z jeho optimálního výrazu, bez konečné pokrývky $S_r$. |
| Hloubka $j\le D+1$ ze `Score` ($\rho^{D+2}\ge3^{(D+1)j}$, `large_addition`) | Kroky $\alpha$ v 1207.4841v1 Thm 4.4 a 1310.2894v2 Thm 2.9/4.10 (stupeň $\le\lfloor r\rfloor$) | Stejná role, tedy omezení počtu „drahých“ sčítání. `UPPER.md` používá jediný multiplikativní rozpočet místo kroků $\alpha$. |
| Šířka $t\le12D$ ze `Score.size` ($(9/8)^6\ge2$), malé součty jako jeden list, `tight_sum_small` | Konstanty $b$ s $\|b\|<(k+1)\alpha+3\log_32$, konečnost $B_\alpha$ a $T_\alpha$, klasifikace Thm 1.6 | `UPPER.md` se bez klasifikace obejde. |
| Valuace: `sum_bridge` (výpůjčka, $2i\le s(y)+2\,\mathrm{len}_3(x)$) a `Pack.weight` ($s\le2^j\cdot2(L+1)$), dává $i\le2^j\cdot2L$ | Lemma 6.1 v 1606.03635v2 ($v_3\le\sum(\mathrm{len})-1$ přes přenosy) | Kvantitativně podobné, obojí je řádu počet členů krát délka koeficientu. Postup se liší: místo délek koeficientů ciferný součet a výpůjčky. Místo nenulového konstantního členu podmínka redukovanosti (`Reduced`), tedy vůdce. |
| Ciferný součet $s(n)\le\mathrm{envelope}(D)$ pro $\delta(n)\le D$ | V literatuře nenalezeno. Projekt R-0348 uvádí, že tvar „s vs. δ“ ve čtených zdrojích nenašel. R-0356 ho odvodil z pokrytí. | Vedlejší výsledek PR #34, už ne nový vůči projektu |
| Rozvinout optimální objekt do $\le2^f$ listů mocnin báze a omezit přenosy | Masierak, arXiv:2611.37265v1, Thm 3.1, adiční řetězce | Tatáž metaidea. Masierakova mez závisí na $\lambda(n)$, (H) je stejnoměrná v $m$. Jiná struktura (řetězce, ne výrazy s násobením). |

**Hodnocení techniky.** V této podobě jsem ji v literatuře nenašel. Jde o přímé, pro každé číslo zvlášť
provedené odvození kvantitativního obsahu Altmanovy konstrukce (Thm 4.10) a lemmatu 6.1. Účetnictví dvou cen
nahrazuje kroky $\alpha$ a klasifikaci. Jednotlivé ingredience jsou standardní nebo převzaté z dřívějších částí
projektu: multilinearita, přenosy a valuace, subaditivita ciferného součtu, `gains`, `sum_bridge`,
`tight_sum_small`. Originalita spočívá v novém a čistém uspořádání důkazu s explicitními konstantami a ve formalizaci.
Nejde o nový koncept. Míra původnosti je podle mého odhadu střední.

## 6. Otázka 4: kontrola citací

### 6.1 `UPPER.md` z PR #34

| Odkaz | Výsledek kontroly |
|---|---|
| `arxiv.org/pdf/1310.2894#page=13`, Thm 4.10 a její důkaz | Správně. Ve v2 je Thm 4.10 na s. 13, důkaz na s. 13–14. Popis (konečné pokrytí vůdců nízkodefektními dvojicemi s omezeným stupněm) odpovídá znění. Odkaz bez čísla verze vede na nejnovější verzi v2. Doporučuji ho připnout jako `1310.2894v2`, protože číslování stránek ve v1 jsem nekontroloval. |
| `arxiv.org/pdf/1207.4841#page=11`, Thm 4.4 | Správně (jediná verze v1, s. 11). Popis „rozklad vůdců používaný při induktivním pokrytí“ odpovídá znění. |
| `arxiv.org/pdf/1207.4841#page=3`, Thm 1.6 | Správně. Začíná na s. 3, pokračuje na s. 4. Popis „klasifikace čísel s defektem pod jedničkou“ odpovídá. |
| Chybějící citace | `UPPER.md` necituje Lemma 6.1 a algoritmus 8 z arXiv:1606.03635, tedy nejbližší publikovaný aparát pro valuaci. Necituje ani Altmanovu otázku (Q 2.5 / Q 2 / Q 5.1.11). Do článku obojí patří. |
| Časopisecké verze | Číslování v Michigan Math. J. 64 (2015) a Integers 12 (2012) jsem nekontroloval. |

### 6.2 Řádky `ORIGINALITY.md` z PR #33 (`63331d2`)

| Řádek | Výsledek |
|---|---|
| Disertace Q 5.1.11 a 6.5.1, Integers §2.4 Question 2 s. 10, předtisk Question 2.5 s. 8 | Správně (oddíl 2) |
| 1207.4841: Thm 1.6, 4.4, 5.1, §5 | Číslování správné (s. 3, 11, 14). Obsah tří vět odpovídá popisu. Thm 5.1 obsahuje závěr o stabilitě pro $n>1$. |
| 1310.2894: Prop. 2.6, Thm 2.7, 2.9, Def. 2.8, Prop. 4.2, 4.5, 4.9, Thm 4.10, s. 13–14 | Číslování správné (s. 6, 7, 7, 7, 10, 11, 12, 13). V textu stojí „Definitions 2.8“ v množném čísle, je to drobnost. |
| 1603.06122: Thm 1.3, 1.5, Prop. 2.13–14, 3.23, 4.1, Cor. 4.7, Thm 4.8 | Číslování správné (s. 2, 2, 9, 21, 23, 27, 27). Obsah jsem do hloubky neověřoval. |
| 1606.03635: §6 Lemma 6.1, alg. 7–8, 107 a 683 na s. 30–31 | Správně. Popis Lemma 6.1 (nenulové koeficienty, nenulový konstantní člen) je přesný. „V Integers věta 9“ jsem v časopisecké verzi neověřil (podle `BIBLIOGRAPHY.md` ji projekt ověřil 23. 12. 2026). |
| 2111.00671: Thm 1.18, Cor. 5.4 a 5.5, příklad $a=1$, $b=107$ | Číslování správné (s. 6, 32, 36). Přepočet: $\|1\|_{\rm st}=0$, $\|107\|=16$, $\|107\|_{\rm st}=15$, předpoklad 5.5(1) $0+16=15+1$ platí. 5.4(3) dává normalizovanou cenu $15+3k+1$ pro $\ell\ge K(107)$. Řádek je přesný. |
| Hodnocení „R-0398/0399 pravděpodobně nejzajímavější, předchozí konstrukci nenašel“ a „W … krátký důsledek lemmatu 6.1“ | Shoduje se s mým nezávislým hledáním (oddíly 3 a 4) |

Ostatní řádky `ORIGINALITY.md` (Konyagin a Oganesyanová, Stewart, Evertse, Schlickewei a Schmidt, Bugeaud
a Kaneko, Iraids, Integer Defect) se (D) ani (H) netýkají. Nekontroloval jsem je.

## 7. Otázka 5: předchozí formální ověření

- **Lean 4.** Formalizace integer complexity existují:
  - google-deepmind/formal-conjectures, `Mathoverflow/75792.lean`: definice, $\|1\|$, $\|2\|$, negace pro $5^n$.
    $\|3^n\|=3n$ je v repozitáři `sorry` s odkazem na externí důkaz.
  - BrettKnox/open-problems-lab: Selfridgeova mez, $\|3^k\|=3k$, $\|2^n\|=2n$ pro $n\le9$, `defect`, `IsStable`.
  - alpalbayrak91-boop/…-palomar: úplný důkaz $\|3^n\|=3n$ (prosinec 2026).
  - facebookresearch/atlas-lean: znám jen ze záznamu v `BIBLIOGRAPHY.md`, znovu neověřeno.

  **Formalizaci existence stabilizace, funkcí $K$, $C_*$, $\delta_{\rm st}$, nízkodefektních polynomů ani jakékoli
  meze pro $K$ jsem nenašel.**
- **Coq/Rocq, Isabelle (AFP):** nic nenalezeno (hledání repozitářů na GitHubu, webové hledání). Archive of Formal
  Proofs jsem neprocházel položku po položce.
- **Hodnocení:** formalizace obou vět PR #34 je podle všeho první formalizací výsledků o délce stabilizace. Sama
  o sobě ale nedokládá nový matematický obsah (pravidlo 3 CLAUDE.md, stejný postoj zaujímá PR #33).

## 8. Kalibrované hodnocení původnosti

| Kategorie | Obsah |
|---|---|
| **Již známé (literatura)** | Existence a vyčíslitelnost $K$. Nízkodefektní pokrytí a jeho multilineární struktura. Lemma 6.1 (valuace přes délky koeficientů). Otázka po explicitní mezi a neomezenosti $K$. Nekonečně mnoho nestabilních čísel z Cor. 5.4/5.5 (jak uvádí PR #33). |
| **Krátký důsledek známých výsledků** | Existence *nějaké* (vyčíslitelné, neexplicitní) meze $K(n)\le G(\delta_{\rm st}(n))$, viz oddíl 3.2, `UNVERIFIED`. Tvar $2^{\delta+O(\log\delta)}$ je očekávatelným výsledkem kvantifikace Altmanovy konstrukce. Projekt ho tak získal už dříve (R-0356/R-0358, vnitřní). |
| **Nové vůči nalezené literatuře** | (D): neomezenost $K$ s exponenciálním růstem $3^{\lfloor D/3\rfloor-1}$ v $\delta_{\rm st}$, včetně obecné rodiny s libovolným počtem semínek. (H): explicitní, v $m$ stejnoměrná mez $4096(D+2)^2\,2^D$ s důkazem bez pokrytí a klasifikace a explicitní důsledek v $n$. Formalizace obojího v Leanu. |
| **Nerozhodnuté** | Priorita vůči nepublikovaným pracím Altmana a Ariase de Reyny ([8] $q3^k+r$, [9]). Úplnost hledání (Semantic Scholar 429, zbMATH 502, bez přihlášeného vyhledávání v kódu na GitHubu, bez MathSciNet a Google Scholar). Číslování v časopiseckých verzích. Skutečná exponenciální báze $K_{\max}$. |

## 9. Doporučení pro odborný článek

1. Jako motivaci citovat Altmanovu otázku přesně: Integers 18 (2018) A45, Question 2, s. 10, a arXiv:1606.03635v2,
   Question 2.5. Případně i disertaci (Q 5.1.11). Výsledky formulovat jako odpověď na část „$K$“ této otázky,
   nikoli na otázku po $\Delta$ nebo hustotě.
2. U (H) poctivě uvést, že neexplicitní mez v $\delta_{\rm st}$ zřejmě plyne z Lemma 6.1, algoritmu 8 a konečnosti
   pokrytí (po ověření oddílu 3.2). Za přínos označit explicitní konstantu, stejnoměrnost, důkaz bez pokrytí
   a klasifikace a formalizaci. Citovat Lemma 6.1 jako nejbližší předchůdce valuačního kroku.
3. Citovat Masierak 2026 (arXiv:2611.37265) jako paralelní výsledek pro adiční řetězce a uvést rozdíl:
   stejnoměrnost v $m$ oproti závislosti na $\log_2 n$.
4. Formulace novosti psát ve tvaru „to our knowledge“. Zmínit ohlášenou práci o $q3^k+r$. Případný dotaz autorům
   může schválit jen vedoucí projektu (pravidlo 10). V rámci auditu nikdo kontaktován nebyl.
5. Citovat dřívější formalizace v Leanu (formal-conjectures, open-problems-lab, Palomar) a tvrdit nanejvýš
   „první formalizace výsledků o délce stabilizace, o které víme“.
6. Připnout verze arXivu (1310.2894v2, 1207.4841v1, 1606.03635v2, 2111.00671v6). Před odesláním ověřit číslování
   v časopiseckých verzích (Michigan Math. J. 64 (2015) 509–538, DOI 10.1307/mmj/1441116656; Integers 12 (2012)
   1093–1125, DOI 10.1515/integers-2012-0031; Integers 18 (2018) A45; Int. J. Number Theory 22 (2026) 1281–1326,
   DOI 10.1142/S1793042126500697). Metadata časopisů pocházejí z OpenAlex, texty jsem nečetl.

## 10. Návrh záznamů do bibliografie

Záznamy jsou v jazyce a formátu `BIBLIOGRAPHY.md` (angličtina), aby je bylo možné přímo převzít. `BIBLIOGRAPHY.md`
jsem neměnil.

| Key | Reference | Status | What we use / verified |
|-----|-----------|--------|------------------------|
| AltmanZelinsky2012 (update) | as in BIBLIOGRAPHY.md; arXiv:1207.4841v1, same SHA-256 `5ee225ff…4122d4137`; DOI 10.1515/integers-2012-0031 (OpenAlex metadata) | ✅ (2026-12-26, PR #34 audit: Thm 2.5 and the remark below its proof p. 6, Thm 1.6 pp. 3–4, Thm 4.4 p. 11, Thm 5.1 p. 14 re-read) | p. 6: "it yields no upper bound on such a K". Thm 1.6 and Thm 4.4 are cited correctly by PR #34 `UPPER.md` (#page=3, #page=11). |
| AltmanWO2015 (update) | as in BIBLIOGRAPHY.md; arXiv:1310.2894v2, same SHA-256 `fd855da5…3b763c1dfe`; DOI 10.1307/mmj/1441116656 | ✅ (2026-12-26: Prop. 4.2 p. 10, Thm 4.10 p. 13 with proof pp. 13–14) | Low-defect polynomials are multilinear with nonzero constant term (≤ 2^deg monomials); Thm 4.10 gives no explicit coefficient bounds. `UPPER.md` citation #page=13 correct (pin v2). |
| Altman2018 (update) | as in BIBLIOGRAPHY.md; arXiv:1606.03635v2 SHA-256 `12736a98…ad455ceae`; journal PDF SHA-256 `9d64650e…52768507` | ✅ (2026-12-26: Thm 1.5 p. 3; §2.4 p. 8 incl. "we have not provided any explicit upper bound on it" and Question 2.5; Lemma 6.1 with proof pp. 22–23; Algorithms 7–8 with correctness proofs pp. 23–25; Thm 8.2 pp. 30–31; journal Question 2 p. 10 and the NP remark p. 11) | Closest published machinery for an upper bound on K: if K(n) > 0, 3^K(n)·n is efficiently 3-represented by some f in a finite good covering, and Lemma 6.1 bounds v₃ by the lengths of the nonzero coefficients; this gives a computable (non-explicit) bound in δ_st (our derivation, `UNVERIFIED`). Explicit bound and unboundedness of K are posed as open. |
| Altman2014 (update) | as in BIBLIOGRAPHY.md, same SHA-256 `76441b8a…0e1462b` | ✅ (2026-12-26: Q 5.1.11 printed p. 121 = PDF p. 133, Q 6.5.1 printed p. 183 = PDF p. 195; Thm 4.3.3 remark printed p. 98 for addition chains) | Same questions as Altman2018; the addition-chain analogue (Q 6.5.2) is also open there. |
| AltmanAriasDeReyna2025 (update) | as in BIBLIOGRAPHY.md, v6 SHA-256 `93778bb4…43512dd`; journal Int. J. Number Theory 22(06) (2026) 1281–1326, DOI 10.1142/S1793042126500697 (OpenAlex metadata, not read) | ◐ (2026-12-26: Def. 2.10 and Thm 2.11 p. 9, Thm 1.18 p. 6, Cor. 5.4 p. 32, Cor. 5.5 p. 36, references p. 38 read; rest searched for "arbitrarily", "unbounded", "explicit", "bound on K") | No explicit bound on K(n) and no unboundedness statement; Cor. 5.4(3)/5.5(2) hold for ℓ ≥ K(b), so these families do not produce large K (our reading). Refs [8] "The Complexity of q3^k + r" and [9] are "in preparation" (not found on arXiv 2026-12-26): open priority risk for R-0399. |
| AltmanTCS2016 (update) | as in BIBLIOGRAPHY.md, same SHA-256 `70469ee6…3f143fea`; DOI 10.1016/j.tcs.2016.09.005 (OpenAlex metadata) | ◐ (2026-12-26: full-text search for stabil/K(n)/explicit/effective; theorem numbers cited by PR #33 located: Thm 1.3, 1.5 p. 2, Prop. 2.13–2.14 p. 9, Prop. 3.23 p. 21, Prop. 4.1 p. 23, Cor. 4.7 and Thm 4.8 p. 27) | Nothing on K. (Note: the table also has a duplicate ○ row `Altman2016TCS` for the same paper.) |
| Masierak2026 | P. Masierak, "Effective Stabilization of Shortest Addition Chains under Repeated Doubling", arXiv:2611.37265v1 [cs.DS] (27 Nov 2026); PDF SHA-256 `6f0fef78f85be353b28b16470a6112f41f6e174f07a021983e229665ea38a641`. | ◐ (2026-12-26, PR #34 audit: abstract, §1, §3 Thm 3.1 and its proof pp. 2–4, references read) | Explicit stabilization horizon for ℓ(2^t n) − t: K(n) ≤ H(n,a) = (2F+1)(λ(n)+U)+U, F = 4a, U = 2^F − 1 (sharpened to λ(n) + O_a(1)); proof unfolds an optimal chain into ≤ 2^f power-of-two leaves with ≤ M − 1 carries and a gap lemma. Parallel to PR #34's `Pack` method for integer complexity; the bound depends on log n, PR #34's does not. Cites Altman 2018 only for addition-chain context. |
| AriasDeReyna2023 | J. Arias de Reyna, "Complexity of natural numbers and arithmetic compact sets", arXiv:2302.06224v1 (13 Feb 2023). | ◐ (2026-12-26: abstract read, full-text search for stabil/K(n)/bound) | Stability gauge, compact sets; no bound on K. |
| Blanchi2026 | L. Blanchi, "Self-Similarity and Order Types of Addition Chain Defects", Hexagon hexagon:2612.03038v1 (16 Dec 2026), stated as primarily AI-generated, not human-reviewed. | ◐ (2026-12-26: landing page read via fetch) | Addition-chain defects; no bound on K; cites Masierak2026. |
| Correia2026 | T. Correia, "Integer complexity of 2^a 3^b through a = 52 (computer-verified)", Zenodo, DOI 10.5281/zenodo.24842951 (4 Dec 2026). | ◐ (2026-12-26: Zenodo metadata/description read) | Computational extension of Altman's a ≤ 48; "Not Lean-formalized"; nothing on K bounds. |
| DeepMind-FC-75792 (update) | as in BIBLIOGRAPHY.md; `main` = `d3dbc6f0` on 2026-12-26; file SHA-256 `a35dac75e4ee5f461c17f22c96cc14c34989a94f2794097348b8d82068f15109` | ✅ (2026-12-26: source read) | `complexity_three_pow` still `sorry` in the repo but tagged `formal_proof using lean4` with a link to a Palomar registry entry dated 2026-12-18; `complexity_two_pow` open. No stability/K. |
| Knox2026-OPL (update) | as in BIBLIOGRAPHY.md; HEAD `cfce50d3` on 2026-12-26; file SHA-256 `e3ef5b6f2b737d0e2e3953dafa6b1780852c3bf66df9532459b6a6b97e97a895` | ✅ (2026-12-26: declarations listed) | `defect`, `IsStable` and basic lemmas only; no stabilization theorem, no K, no bounds on K. |
| Palomar-3pow-Lean | GitHub `alpalbayrak91-boop/mathoverflow75792-complexity-three-pow-palomar`, HEAD `c3bdd737` (2026-12-26); README SHA-256 `9e2a4ba00fc88baed402503a5609a6210a35f17551ccc3f6e8ae2383870b56dd`. | ◐ (2026-12-26: README read via raw URL; source not built) | Lean 4/Mathlib proof of ‖3^n‖ = 3n for formal-conjectures' `complexity_three_pow`. Nothing on stability. |
