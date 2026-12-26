# T0035 · Příprava Věty W (T0031) na oponenturu: zdroje, sken, Lean

Zadání `…/loop/tasks/T0035.md` (recenzent). Mezitím už proběhla oponentura Q, protože limit subagentů se obnovil dřív, než
recenzent předpokládal; viz `../T0031-effective-defect/red-team/`. Tento úkol přidává doslovné zdroje, kontrolu nad celou tabulkou
a formalizaci kombinatorického kroku.

## 1. Lemma W1 krok za krokem, s doslovnými místy ze zdrojů

**Zdroj A:** Altman, *Integer complexity and well-ordering*, Michigan Math. J. 64 (2015); arXiv:1310.2894, PDF SHA-256
`fd855da5…` (BIBLIOGRAPHY), text přes `pdftotext -layout`.
- *Def. 2.3:* „A natural number n is called a leader if it is the smallest number with a given defect. … equivalent to saying
  that either 3 ∤ n, or, if 3 | n, then δ(n) < δ(n/3), i.e., ‖n‖ < 3 + ‖n/3‖.“
- *Def. 2.5:* „$A_r := \{n\in\mathbb N:\delta(n)<r\}$ … $B_r := \{n\in A_r : n$ is a leader$\}$.“
- *Def. 2.8 (konec):* „we define the set $T_\alpha$ to consist of 1 together with those m-irreducible numbers n which satisfy
  $\frac1{n-1}>3^{\frac{1-\alpha}3}-1$ and do not satisfy ‖n‖ = ‖n − b‖ + ‖b‖ for any solid numbers b with 1 < b ≤ n/2.“
- *Thm 4.10, důkaz:* „For any real α ∈ (0, 1) and any integer k ≥ 1, there exists a finite set $S_{k,\alpha}$ of low-defect pairs,
  each of degree at most k − 1, such that for every $N\in B_{k\alpha}$ there exists some (f, C) ∈ $S_{\alpha,r}$ [sic, myšleno
  $S_{k,\alpha}$] that efficiently 3-represents N.“ Konstrukce $S_{k+1,\alpha}$, body (1)–(5): součiny $f\otimes g$ z $S_{i,\alpha}$,
  $S_{j,\alpha}$ s $i+j=k+2$ (pro $k+1=2$ součiny dvou nebo tří prvků $S_{1,\alpha}$); „(f ⊗ x1 + b, C + ‖b‖)“ pro solidní $b$ s
  „‖b‖ < (k + 1)α + 3 log3 2“; „(v(f ⊗ x1 + b), C + ‖b‖ + ‖v‖)“ s $v\in B_\alpha$; „(n, ‖n‖)“ pro $n\in T_\alpha$;
  „(vn, ‖vn‖)“; a $S_{1,\alpha}=\{(N,\|N\|):N\in B_\alpha\}$.
- *Thm 2.9 = Altman–Zelinsky 2012, Thm 4.4:* indukční krok, předpoklad jen „$0<\alpha<1$ and $k\ge1$“.
- *Prop. 4.2:* nízkodefektní polynom je multilineární s nezápornými celými koeficienty.

**Zdroj B:** Altman–Zelinsky, *Integers* 12 (2012), arXiv:1207.4841, Thm 1.6 (doslova): čísla s $0\le\delta(n)<1$ jsou přesně
„(1) $3^k$ for k ≥ 1 (2) $2^a3^k$ for a ≤ 9 (3) $5\cdot2^a3^k$ for a ≤ 3 (4) $7\cdot2^a3^k$ for a ≤ 2 (5) $19\cdot3^k$
(6) $13\cdot3^k$ (7) $(3^n+1)3^k$ … (for n ≠ 0)“ a „n = 1 is the only number having defect exactly 1.“

**Kroky W1.**
1. $B_\alpha\subseteq\{n:\delta(n)<1\}$ pro $\alpha<1$, takže $n$ je v seznamu zdroje B.
2. Vůdce s $3\mid n$ musí mít $\delta(n)<\delta(n/3)$. V rodinách (1)–(7) je $\delta(m3^k)=\delta(m)$ pro $k\ge1$, kromě $3^1$, kde
   $\delta(3)=0<\delta(1)=1$. Vůdci jsou proto tvaru (1)–(7) s $k=0$, a navíc číslo 3.
3. Tito vůdci jsou $\le512$ (rodiny 2–6), nebo tvaru $3^n+1$ (rodina 7). Pro ten je
   $\delta(3^n+1)=1+3n-3\log_3(3^n+1)=1-3\log_3(1+3^{-n})$.
4. Z $3\log_3(1+x)\le3x/\ln3$ a $\delta<\alpha$ plyne $3^n<3/((1-\alpha)\ln3)<2{,}731/(1-\alpha)$.
5. $T_\alpha$: z definice $n-1<1/(3^{(1-\alpha)/3}-1)\le3/((1-\alpha)\ln3)$, protože $3^x-1\ge x\ln3$.

## 2. Kontrola nad celou tabulkou (`COMPUTATIONALLY VERIFIED`, tabulka R-0303)

`w1scan.c` projde všechna $2\le n\le4\cdot10^9$ a vypíše každého vůdce s $\delta<1$, který není v seznamu z kroku 2–3. Výsledek
(`w1scan.txt`, 17 s): **36 vůdců s $\delta<1$, žádný mimo seznam.** Oponent Q má do $10^9$ 34 (rozdíl jsou $3^{19}+1$ a $3^{20}+1$).

## 3. Stewartova věta

Původní text (J. reine angew. Math. 319, 1980) se přečíst nepodařilo: stránka GDZ je jen prohlížeč bez textu. Efektivní tvar, který
T0031 potřebuje, ale přímo dává Bugeaud–Kaneko, arXiv:1704.00432, **Cor. 1.5** (přečteno v HTML v1 zdroje):
- každá celá $S$-jednotka $n\ge n_0$ nedělitelná $b$ má víc než $(1-\varepsilon)\log\log n/\log\log\log n$ nenulových číslic v bázi $b$;
- $n_0$ je „effectively computable“.

Stewartův výsledek citujeme jen sekundárně (AZ2012, s. 5; Bugeaud–Kaneko, úvod) se štítkem `LITERATURE`.

## 4. Lean (kombinatorická část)

`lean/IntegerComplexity/Atlas2/Weight.lean`:
- `s_sum_terms`: $s(\sum c_i3^{e_i})\le\sum s(c_i)$;
- `s_terms_bound`: jsou-li všechna $c_i<3^B$, je $s\le(\#\text{členů})\cdot2B$.

Axiomy propext, Quot.sound. To je poslední krok důkazu Věty W. Vstupy (počet členů $\le2^{k-1}$ a $B\le c_\alpha k^2+1$) pocházejí
z Altmanova pokrytí a formalizované nejsou. W1 sama stojí na AZ2012 Thm 1.6, takže bez Altmana do Leanu nejde.

## 5. Co se mění v R-0348 a T0022

Změny jsou už zapsané. Oponentura Q proběhla dřív, než se počítalo, a RESULTS byly upraveny až po ní (commity `609a64c`,
`cde1454`):
- R-0348 (a) už není překážka kvalitativnímu tvrzení; otevřená je jen konstanta 3;
- R-0342 platí nepodmíněně až na polynomiální činitel (R-0358);
- T0022 §3 a T0026 dostaly poznámky „Doplnění/Oprava po T0031“;
- H-0010 má aktualizaci.
