# Ověření posudku `posudky/puvodnost.md` (původnost a literatura)

Ověřovatel: agent `puvodnost`, 27. 12. 2026 (UTC). Posudek jsem bral jako nedůvěryhodný. Nikoho jsem nekontaktoval,
nic jsem neodesílal, soubory PR #34 ani posudek jsem neměnil. Posudek nemá číslované nálezy. Používám proto toto
označení: **O-1 až O-8** jsou body 1–8 jeho „Shrnutí“, **O-9** je odrážka „Explicitní mez i v $n$“ v oddíle 3.3
a **C-1 až C-3** jsou tabulky citací v oddílech 2 a 6.

## Reprodukce

Pracovní adresář byl dočasný. Skripty `o9.py` a `U.lean` jsou zkopírovány do [`skripty/puvodnost/`](skripty/puvodnost/).
Stažená PDF a jejich textové výpisy se do repozitáře nedávají (autorská práva). Jejich SHA-256 jsou v `../puvodnost.md`, oddíl 1. Ověřená shoda je níže.

```bash
cd pdf; for id in 1606.03635v2 1310.2894v2 1207.4841v1 2111.00671v6 2611.37265v1 2603.20876v2; do
  curl -sS -L -o $id.pdf https://arxiv.org/pdf/$id; done
cd ../pdf2; curl -sS -L -o s45.pdf https://math.colgate.edu/~integers/s45/s45.pdf
curl -sS -L -o thesis.pdf https://hjaltman.github.io/thesis-FIXED.pdf
sha256sum *.pdf; pdftotext -layout X.pdf X.txt   # stránky = oddělovače \f (stránky PDF)
curl -sS "https://export.arxiv.org/api/query?id_list=2611.37265,1606.03635,1310.2894,1603.06122,2211.02995"
curl -sS "https://export.arxiv.org/api/query?search_query=au:Altman_Harry&sortBy=submittedDate&sortOrder=descending"
python3 py/o9.py      # ||n|| <= 3 log2 n pro 2<=n<=1e5, konstanta 3-3log_3 2, monotonie g(D)
cd clean-pr34/lean && lake env lean .../lean/U.lean   # #check/#print axioms uniform, uniform_star
```

SHA-256 všech sedmi PDF (1606v2, 1310v2, 1207v1, 2111v6, 2611.37265v1, s45, disertace) se **shodují** s tabulkou
v oddíle 1 posudku. Weby nic neodmítly.

## Nálezy posudku

**O-2 (klíčový): neexplicitní mez $K(n)\le G(\delta_{\rm st}(n))$ plyne z Altmana 2018.** Verdikt: **potvrzeno**
(info), s upřesněním. Co jsem udělal: přečetl jsem v 1606.03635v2 definice 3.12, 3.18–3.22, Thm 3.23 (s. 14–16),
Lemma 6.1 s celým důkazem (s. 22–23), algoritmy 6–8 s důkazy správnosti (s. 21–26) a Prop. 4.2 a Thm 4.10
v 1310.2894v2 (s. 10, 13). Argument jsem prošel sám:
- Pro $K(n)>0$ je $3^{K(n)}n$ vůdce. Altman na s. 24 píše „3^{K(n)}n must be a leader if K(n) > 0, as otherwise
  3^{K(n)−1}n would also be stable“. Zároveň platí $\delta(3^{K(n)}n)=\delta_{\rm st}(n)$.
- Je-li $r>\delta_{\rm st}(n)$, leží $3^{K(n)}n$ v $B_r$. Každé konečné pokrytí $S_r$ (Thm 4.10 v 1310v2, s. 13,
  nebo Thm 3.23 v 1606v2, s. 16, pro každé reálné $r$) obsahuje pár $(f,C)$ s $f(3^{k_1},\dots)=3^{K(n)}n$
  (Def. 3.21/3.22: číslo z $B_r$ reprezentuje přímo $f$, ne $\hat f$).
- Lemma 6.1 („In particular, this applies when f is a low-defect polynomial and b = 3“) dává
  $K(n)\le v_3(3^{K(n)}n)\le V(f)$.
- Proto $K(n)\le\max_{(f,C)\in S_r}V(f)$. Pravá strana závisí jen na $r$, mez je tedy stejnoměrná v $n$.

Upřesnění: pro samotnou existenci $G$ stačí věta o pokrytí, pozorování o vůdci a Lemma 6.1, algoritmus 8 není
potřeba. Algoritmus 6 (pro $r$ z množiny $\mathcal R$, např. racionální $r$) je potřeba jen pro vyčíslitelnost
$G$. Altman stejnou úvahu („if n is unstable, then 3^{K(n)}n is a leader divisible by 3“) sám používá v důkazu
Thm 8.2 (s. 31), ale jen pro malé $\delta$.

Mez **není explicitní**: Altman velikost koeficientů v $S_r$ nijak neomezuje. V 1310v2 na s. 5 jen píše „The proof
of Theorem 4.10 does give a construction of one such set S_s“ a ptá se na její minimální mohutnost. Status
`UNVERIFIED` je opatrný. Druhou nezávislou kontrolu teď argument má, takže ho lze vést jako `PROVEN` relativně
ke vstupům se statusem `LITERATURE` (Thm 4.10, Lemma 6.1), pokud to vedoucí přijme.

**Explicitní mez podle Altmana neznámá?** Ano, doslova 1606v2, s. 8: „Although we have now given a means to
compute K(n), we have not provided any explicit upper bound on it.“ Question 2.5 (s. 8): „What is an explicit upper
bound on K(n), or on ∆(n)? Can K(n) and ∆(n) get arbitrarily large, or are they bounded?“ Na s. 9 dodává
„… if an explicit upper bound could be obtained on K(n)“ (k otázce NP). Formálně jde o „neposkytli jsme“ a o otázku,
nikoli o tvrzení, že mez neexistuje.

**O-1 (explicitní mez v literatuře chybí, Altman se ptá opakovaně).** Verdikt: **potvrzeno** (info). Viz citace
výše. Dále Integers 18 A45: §2.4 a Question 2 na s. 10, poznámka o NP na s. 11 (PDF s. 10–11). Disertace:
Question 5.1.11 na PDF s. 133 = tištěná s. 121, Question 6.5.1 na PDF s. 195 = tištěná s. 183. Ověřeno přes
`grep` a přečtení. Moje hledání na arXivu (`all:"integer complexity"` podle data, `au:Altman_Harry`,
`"stabilization length"`, `"addition chain" AND stabilization`) nenašlo žádnou novější mez pro $K$. Konyagin
a Oganesyanová (2603.20876v2) slovo „stab“ v textu nemají. Negativní závěr je jen výsledek hledání.

**O-3 (tvar $2^{\delta+O(\log\delta)}$ se dal čekat).** Verdikt: **potvrzeno**, pouze literární část.
Prop. 4.2 (1310v2, s. 10) říká, že polynomy jsou multilineární a mají nenulový konstantní i vedoucí koeficient.
Podle Thm 4.10(1) mají stupeň nejvýše $\lfloor r\rfloor$. Z toho triviálně plyne nejvýše $2^{\lfloor r\rfloor}$
monomů. Tvrzení o R-0356/R-0358 jsem nekontroloval.

**O-4 ((D) se jeví jako nové, rodiny z 2111.00671 nedávají velké $K$).** Verdikt: **potvrzeno** (jako výsledek
hledání). V 2111.00671v6 je Cor. 5.4 na s. 32 a Cor. 5.5 na s. 36. Body 5.4(3) a 5.5(2) platí pro
$\ell\ge K(b)$. Výraz $\|N3^\ell\|-3\ell$ je pak konstantní, takže $K(N)\le K(b)$. Čtu to stejně jako posudek.
`grep` na „unbounded“ v textu nic nenašel. Thm 1.18 je na s. 6, Def. 2.10 a Thm 2.11 na s. 9.

**O-5 (nerozhodnuté prioritní riziko).** Verdikt: **potvrzeno**. V 2111.00671v6 na s. 38 jsou [8] „The Complexity
of q3^k + r“ a [9] „Substantial Polynomials Are Usually Most-Efficient“ s poznámkou „in preparation“. Dotaz na
arXiv API `au:Altman_Harry` (27. 12. 2026) vrací jako poslední práci „A Ring structure on the Class of
Combinatorial Games“ (30. 4. 2026). Žádná práce o $q3^k+r$ tam není.

**O-6 (Masierak 2611.37265).** Verdikt: **potvrzeno**. Práce existuje: P. Masierak, „Effective Stabilization
of Shortest Addition Chains under Repeated Doubling“, arXiv:2611.37265v1 [cs.DS], 27. 11. 2026. Ověřil jsem
metadata API a s. 1 PDF. Thm 3.1 (s. 3): $F=4a$, $U=2^F-1$, $H(n,a)=(2F+1)(\lambda(n)+U)+U$, odtud
$K(n)\le H(n,a_0)$. Důkaz (s. 3–4) rozvine řetězec do stromu s nejvýše $M=2^f$ listy a provede nejvýše $M-1$
sloučení. Následuje gap lemma. Mez závisí na $\lambda(n)=\lfloor\log_2 n\rfloor$ a exponenciálně na $a$. Popis
v posudku sedí. Práce dokazuje jen výsledky pro adiční řetězce, nikoli pro integer complexity. Odpovídá na analog
Altmanovy otázky pro řetězce (disertace, Q 6.5.2, PDF s. 195).

**O-7 / C-1 až C-3 (citace).** Verdikt: **potvrzeno** (info). Vlastní kontrolu provedlo 18 míst, všechna sedí:
- 1207.4841v1: Thm 2.5 a poznámka „it yields no upper bound on such a K“ (s. 6), Thm 1.6 (s. 3–4), Thm 4.4
  (s. 11), Thm 5.1 (s. 14) se závěrečnou větou „all numbers n > 1 with δ(n) < 12δ(2) are stable“.
- 1310.2894v2: Prop. 2.6 (s. 6), Thm 2.7, „Definitions 2.8“ a Thm 2.9 (s. 7), Prop. 4.2 (s. 10), Prop. 4.5
  (s. 11), Prop. 4.9 (s. 12), Thm 4.10 (s. 13).
- 1606.03635v2: Thm 1.5 (s. 3), 107 na s. 2, Thm 8.2 (s. 30–31), tabulka 1 (s. 9), „17 numbers … 3643“ (s. 8).
- `UPPER.md` (PR #34, ř. 25–27) cituje jen 1310 Thm 4.10, 1207 Thm 4.4 a Thm 1.6. Lemma 6.1 ani Q 2.5 necituje
  ani `UPPER.md`, ani `REPORT.md` (`grep`). Výtka „chybějící citace“ tedy platí.

Drobnosti. V tabulce v oddíle 2 se uvádí „Algoritmy 7 a 8 … s. 23–25“. Důkaz správnosti algoritmu 8 ale
pokračuje až na s. 26. Altman v 1606v2 cituje pokrývací větu jako „Theorem 4.9 from [3]“, přitom [3] je TCS 652
(2016), tedy arXiv:1603.06122, ne 1310.2894. Thm 4.10 z 1310v2 je obsahově stejná věta, odkaz posudku je tedy
přípustný.

**O-8 (předchozí formalizace).** Verdikt: **potvrzeno se změnou závažnosti** (minor). Externí repozitáře
(formal-conjectures, open-problems-lab, Palomar, atlas-lean) jsem nekontroloval. Formulace „formalizace obou vět
PR #34 je podle všeho první formalizací výsledků o délce stabilizace“ (oddíl 7) je ale nepřesná. Projekt už před
PR #34 formalizoval explicitní stejnoměrnou mez pro $K$, viz „Přehlédnuté body“, bod 1.

**O-9 (explicitní mez v $n$).** Verdikt: **potvrzeno** (info). Postup:
- $C_*(n)=\min_jL_j(n)\le L_0(n)=C(n)$, tedy $\delta_{\rm st}(n)\le\delta(n)$.
- Použitá mez je $C(n)\le3\log_2n$ pro $n>1$ (binární Hornerovo schéma). Je dokázaná a klasická: Altman 1606v2,
  s. 1 a 8 („δ(n) ≤ 3 log2 n − 3 log3 n“), Guy podle abstraktu Zelinsky 2211.02995. Indukci jsem si zopakoval:
  $\|2m\|\le\|m\|+2$, $\|2m+1\|\le\|m\|+3$. Numericky (`o9.py`, tabulka `algorithms.exact_table` do $10^5$):
  0 porušení, maximum $\delta(n)/\log_2n$ je $\approx0{,}586$ (pro $n=1439$).
- Tedy $\delta_{\rm st}(n)\le(3-3\log_32)\log_2n$, kde $3-3\log_32=1{,}1072107\ldots<1{,}1073$.
- Bodová verze (H) je v Leanu jako `upper_pointwise` (`lean-real/AtlasReal.lean`, ř. 61):
  $K\le2^{\delta+2\log_2(\delta+2)+12}=4096(\delta+2)^22^\delta$. Platí $\delta_{\rm st}\ge0$ (`stableDefect_nonneg`)
  a $g(D)=4096(D+2)^22^D$ je rostoucí. Dostáváme $K(n)\le4096(1{,}1073\log_2n+2)^2n^{1{,}1073}$ pro $n>1$.
  Pro $n=1$ mez platí také, protože $K(1)=1$.

Důsledek není formalizovaný v Leanu. Má krátký úplný důkaz, a status `UNVERIFIED` je proto zbytečně slabý.
Navrhuji `PROVEN` s tímto odvozením. Poznámka (info): s mezí Zelinského 2022 ($\|n\|\le\frac{41}{\ln55296}\ln n$
pro $n>1$; čten jen abstrakt, `LITERATURE`) by exponent klesl na $\approx0{,}7096$.

## Přehlédnuté body

1. **Explicitní stejnoměrná mez pro $K$ už byla formalizovaná v projektu před PR #34 (minor).** Jde o
   `IntegerComplexity.Atlas.uniform` (`lean/IntegerComplexity/Atlas/Defect.lean:241`, už v bázi `ec0eee3`,
   přidáno v `ca3e592` 23. 12. 2026): `3^k ≤ n → C n ≤ 3*k+D → K n ≤ (3^D)^13`. Varianta `uniform_star`
   (`Atlas2/Onset.lean:61`) má předpoklad na $C_*$. `#print axioms` v čisté kopii vrací jen `propext`,
   `Classical.choice` a `Quot.sound`. PR #34 tuto mez sám používá v `indices_bounded` (`lean-real/AtlasReal/Lower.lean:70`,
   zmíněno v `REPORT.md`, ř. 51). Posudek ji nezmiňuje (`grep` na „uniform“ i „^13“ bez výsledku). Vůči projektu
   tedy u (H) není nová explicitnost meze. Nová je báze 2 místo $3^{13}$ s polynomiálním faktorem a důkaz bez
   pokrytí. Prvenství formalizace meze pro $K$ patří dřívějšímu Leanu projektu (PR #29/#32), ne PR #34. Vůči
   publikované literatuře závěry posudku platí dál.
2. **Zjednodušení O-2 (info).** Pro existenci neexplicitní meze stačí věta o pokrytí, pozorování o vůdci
   a Lemma 6.1, algoritmy nejsou potřeba (viz O-2). Z toho se dá říct ještě silněji, že jde o „krátký důsledek“.

## Co jsem nekontroloval

- GitHub a Lean repozitáře třetích stran (formal-conjectures, open-problems-lab, Palomar, atlas-lean), Coq/Isabelle.
- arXiv:1603.06122 (čísla vět z PR #33), Hexagon (Blanchi), Zenodo (Correia), OpenAlex, Semantic Scholar, zbMATH,
  časopisecká čísla stránek (Michigan, Integers 12, IJNT), práci K. Amana, celé texty prací z let 2022–2024
  kromě 2603.20876v2 (jen `grep`) a abstraktu 2211.02995.
- Projektové výsledky R-0356, R-0358, větu W a mez $n^{0{,}3503+o(1)}$.
- Správnost důkazů PR #34 (to dělají jiné části auditu). Zvláštní build jsem nespouštěl, jen `lake env lean` na
  jeden skript v čisté kopii.
