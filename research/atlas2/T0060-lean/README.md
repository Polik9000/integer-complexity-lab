# T0060 · Lean: Hornerovy certifikáty z T0054

Úkol smyčky T0060. Formalizace Věty 2 a Tvrzení 3 z T0054 (`research/atlas2/T0054-Qlin/README.md`). Obě věty omezují počet
period Hornerova certifikátu porušení (Q⁻) resp. (Q⁺). Na tomto omezení stálo rozhodnutí pozastavit cestu přes (Q).

**Výsledek:** obě tvrzení i identity, na kterých stojí, jsou `FORMALLY VERIFIED`. Soubor je
`lean/IntegerComplexity/Atlas2/Horner.lean`. `lake build` projde (49 úloh), žádné `sorry`, žádné `native_decide`. Axiomy jsou
`[propext, Classical.choice, Quot.sound]`; u čistě aritmetických identit `horner_eq` a `alt_eq` jen `[propext, Quot.sound]`.
**Outcome A** (pro formalizaci).

## Co je formalizováno

Značení Leanu: `C` je složitost, `star` je $C_*$, `Delta a = C a - star a` je $\Delta(a)$. Mocniny stojí vlevo ($3^K\cdot a$).

**Minus-strana (Věta 2).** Předpoklady jsou $My_0+c=3^Ka$ a $Md=c(3^e-1)$.

| Lean | Znění |
|---|---|
| `hornerY`, `horner_eq` | $y_{t+1}=3^ey_t+d$ a $My_t+c=3^{K+te}a$ |
| `horner_bound` | $C(y_t)\le C(y_0)+t(3e+C(d))$ (pro $y_0,d>0$) |
| `horner_cert` | $C(3^{K+te}a)\le B_t+C(c)$, kde $B_t=C(M)+C(y_0)+t(3e+C(d))$ |
| `horner_minus` | z $B_t\le3(K+te)+C(a)+1$ plyne $t\,C(d)+C(3^Ka)\le C(a)+3K+C(c)+1$, tj. $t\,C(d)\le\Delta_K(a)+C(c)+1$ |
| `horner_minus_delta` | totéž s $\Delta(a)$: $t\,C(d)\le\Delta(a)+C(c)+1$ |

**Plus-strana, střídavá třída (Tvrzení 3).** Předpoklady jsou $q=3^p$ a $3^ja=k(q+1)+1$.

| Lean | Znění |
|---|---|
| `altG`, `alt_eq` | $G_0=k$, $G_{t+1}=q^2G_t+(q-1)$ a $3^{j+p+2pt}a+1=(q+1)(1+qG_t)$ |
| `altG_bound` | $C(G_t)\le C(k)+t(6p+C(q-1))$ (pro $k,p\ge1$) |
| `alt_cert` | $C(3^{j+p+2pt}a+1)\le B_t$, kde $B_t=C(q+1)+1+3p+C(k)+t(6p+C(q-1))$ |
| `alt_plus` | z $B_t\le3(j+p+2pt)+C(a)+2$ plyne $t\,C(3^p-1)+C(3^ja)\le C(a)+3j+2$, tj. $t\,C(3^p-1)\le\Delta_j(a)+2$ |
| `alt_plus_delta` | totéž s $\Delta(a)$: $t\,C(3^p-1)\le\Delta(a)+2$ |

Nerovnosti jsou zapsané bez odčítání. Formulace s $\Delta_K(a)=C(a)+3K-C(3^Ka)$ je jejich přepis.

**Rozdíly proti textu T0054.**
- Věta 2 předpokládá $M\ge2$. Lean potřebuje jen $M>0$. Dělitelnost se v Leanu zadává rovností $My_0+c=3^Ka$, ne přes dělení.
- Hypotéza $Md=c(3^e-1)$ je potřeba jen pro rekurenci a certifikát. Nerovnost samotná (`horner_minus`) stojí jen na rozkladu
  v bázi a na tvaru $B_t$, přesně jako v ručním důkazu.
- Tvrzení 3 v Leanu nepotřebuje $p\ge1$ (to je potřeba jen pro `altG_bound` a `alt_cert`).
- Na příkladu z T0054 jsou předpoklady splnitelné: hlava $10\,859$, $p=7$, $k=134$, $j=3$ dává $3^3\cdot10\,859=293\,193=134\cdot2188+1$.

## Jak reprodukovat

```
cd lean && lake build
lake env lean scripts/CheckAxioms.lean    # řádky pod „-- T0060“
```
Lean 4.35.0, jen jádro (bez Mathlibu). Celé sestavení trvá na tomto stroji pod minutu, `Horner.lean` sám asi 20 s.

## Co ověřeno a co ne

- Ověřeno jádrem Leanu: všech deset vět výše.
- Shodu znění s T0054 jsem kontroloval ručně, řádek po řádku (tabulka výše). Nezávislá oponentura Lean souboru neproběhla.
- Formalizace nic neříká o optimálních zápisech $y_t$. Týká se jen Hornerových certifikátů, stejně jako původní věty (oddíl
  „Co Věta 2 neříká“ v T0054).
