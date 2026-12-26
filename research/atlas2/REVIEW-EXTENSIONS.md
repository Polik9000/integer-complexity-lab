# Atlas II · Samostatné návrhy z oponentury

**UNVERIFIED · dosud nezávisle neauditováno.** Zdrojem je [pravý sloupec posudku][report]
v [PR #33](https://github.com/Polik9000/integer-complexity-lab/pull/33) na revizi
`63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35`. Jde o příspěvky recenzenta nad rámec
`ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Žádné zesílení nepoužíváme jako premisu
[opraveného registru](../../RESULTS.md). Ani úspěšný výpočet nebo překlad kódu v PR #33
nenahrazuje nezávislou kontrolu těchto příspěvků.

## 1. Počty a první pokles

[Ruční argument][count] k náčrtu T0031 navrhuje pro každé $\varepsilon>0$ a všechna dost
velká $X$ mez $|U(X)|\ge\exp((1/\ln2-\varepsilon)(\ln\ln X)^2)$. Dichotomie může započítat
nestabilní hlavu bez informace o prvním kroku. Silnější varianta pro $C(3n)<C(n)+3$
proto zvlášť vybírá menší pozice do $\lfloor\ell/10\rfloor$ a dokazuje stabilitu hlav.
K revizi zůstávají zejména uniformita afinního prahu ve všech sloupcích a injektivita výběru.
R-0350 nadále uvádí $e/\ln2$ s $e=2-3\log_32$. R-0351 má vlastní slabší koeficient.

## 2. Faktor u W a délky stabilizace

V [parametrech pokrytí][pars] $\alpha=1-1/(D+2)$, $t=1+2{,}731/(1-\alpha)$,
$\beta=\max(512,t)$, $c=\log_3(\beta t)$ navrhuje [jiná indukce][weight]
$\log_3 f(\mathbf1)\le3c(k-1)$ na úrovni $k\ge2$. Položme

$$B_0(D)=2^{D+1}(1+3c(D+1))=O(2^D(D+2)\log(D+2)).$$

Návrh dává $s_3(n)\le2B_0(\delta(n))$ a $K(n)\le B_0(\delta_{st}(n))-1$.
Zkontrolovat je třeba úroveň 1, součiny v přechodu a odhad valuace při $K>0$
pro vůdce $3^{K(n)}n$ (Altman, lemma 6.1 nebo přímý argument). H-0010 zůstává otevřena.

## 3. Další rozsah H-0010

[Dodatečné pokrytí][extra] navrhuje přesné maximum $\log_2 s_3(n)-\delta(n)$ pro
$\delta(n)<4{,}75$, také pro $\delta(n)<43e$. Svědkem má být
$N_5=82024788684617382726280562119678361600$, $s_3(N_5)=128$, $C(N_5)=243$
a hodnota $c_5=7-243+3\log_3 N_5$. Hranice $4{,}95$ uvnitř výpočtu slouží
k vyřazování uzlů. Úplnost pokrytí by se musela zvlášť ověřit do $4{,}75$.
Rozsah přijatý v R-0404 končí před $3{,}96$. R-0406 používá ceny výrazů.

## 4. Další Lean tvrzení a alternativní kontroly

- [AllHeads.lean][heads] zobecňuje odhad nákladů cesty na $a=27t+11$, $t>0$.
  `Audit.residue` a `Audit.allHeads` dávají $F(a,(a+1)/3)\ge C_*(a)+3$ též pro
  všechny seznamy rodiny s $\ell\ge3$. Podle `Audit.dichotomy` je buď hlava nestabilní,
  nebo se $N=a3^k+(a+1)/3$ zlevní už při ztrojnásobení pro všechna dost velká $k$.
  Stabilita všech hlav a jednotný práh H-0015 by vyžadovaly další argument.
- [Audit.lean][lean] překládá počty, úseky v posloupnostech a poslední pokles do
  výroků přímo o $C$ (`count`, `progressions`, `stableAP`, `late`, `nine`, `cubic`).
  Tyto mosty nepočítáme do kontrolovaných 243 deklarací. Negativní kontrolu původní
  domény `Audit.impossible` přebíráme jako [regresi](../../lean/scripts/CheckAxioms.lean).
- [Rekonstrukce věty Z][align], [výpočty konců a valuací][tails] a [728 rozdělení][chains]
  slouží k porovnání důkazů a vyhledávání protipříkladů. Citace těchto testů nezvyšuje
  obecnost původních vět ani rozsah jejich formalizace.

[report]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/REPORT.md#L33-L45
[count]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L104-L113
[pars]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L70-L74
[weight]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L125-L137
[extra]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COMPUTATION.md#L27-L39
[heads]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/AllHeads.lean#L6-L63
[lean]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/Audit.lean#L27-L98
[align]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/PROOF-CHECK.md#L39-L60
[tails]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COMPUTATION.md#L41-L59
[chains]: https://github.com/Polik9000/integer-complexity-lab/blob/63331d2f24ba3cf1ea1ab878d28ee5cf726a2a35/research/atlas2-independent-audit/COMPUTATION.md#L80
