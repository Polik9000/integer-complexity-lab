# T0033 · Dlouhé úseky v $U$ a v $S$ uvnitř každé aritmetické posloupnosti

Vlastní úkol `…/loop/tasks/T0033-self.md`. Rozšiřuje T0030 (R-0352). Značení jako tam: $U$ nestabilní, $S$ stabilní čísla, Věta A
(R-0308), Důsledek B, Lemma C(ii) (T0003), Lemma 4 z T0030 ($F(a,x)\ge C_*(a)+\min(s(x),\gamma(a))$ pro $1\le x<a$).

## Výsledek

Nechť $q\ge1$, $0\le\rho<q$ a $L\ge1$.

**Věta 1 (`PROVEN` + `FORMALLY VERIFIED`).** Existuje nekonečně mnoho $N\equiv\rho\pmod q$ takových, že $N,N+q,\dots,N+(L-1)q\in U$.

**Věta 2 (`PROVEN` + `FORMALLY VERIFIED`).** Existuje nekonečně mnoho $N\equiv\rho\pmod q$ takových, že $N,N+q,\dots,N+(L-1)q\in S$.

**Důsledek 3.** V každé nekonečné aritmetické posloupnosti $P=\rho+q\mathbb N$ mají $U\cap P$ i $S\cap P$ relativní horní
Banachovu hustotu 1 a dolní 0 a žádná z nich není v $P$ syndetická. Srovnání: $U$ neobsahuje žádnou celou nekonečnou
posloupnost (R-0323), v každé ale obsahuje libovolně dlouhé úseky po sobě jdoucích členů. Totéž platí pro $S$, kde R-0323 dává
jen nekonečně mnoho stabilních členů.

## Důkaz (triviální důsledek T0030)

Úsek $qL$ po sobě jdoucích čísel $N,\dots,N+qL-1$ obsahuje pro každé $\rho$ přesně $L$ po sobě jdoucích členů posloupnosti
$\rho+q\mathbb N$. T0030 dává libovolně dlouhé úseky v $U$ (Věta 1) i v $S$ (Věta 2), a to nekonečně mnoho, takže Věty 1 a 2
plynou okamžitě. Důsledek 3 je jejich přeformulování. ∎

Původní koncept dokazoval Větu 1 přímou konstrukcí (posunutá konstanta rodiny, $t\in\{1,2\}$, Čínská věta o zbytcích). Ta je
zbytečná, a proto byla odstraněna (commit 7a2187e ji obsahuje). Na triviální redukci jsme přišli až dodatečně.

## Lean (`FORMALLY VERIFIED`)

`lean/IntegerComplexity/Atlas2/Runs.lean`:
```lean
theorem unstable_runs_progression (q ρ L X₀ : Nat) (hq : 0 < q) :
    ∃ M, X₀ ≤ M ∧ M % q = ρ % q ∧ ∀ i, i < L → Unstable (M + q*i)
theorem stable_runs_progression (q ρ L X₀ : Nat) (hq : 0 < q) :
    ∃ M, X₀ ≤ M ∧ M % q = ρ % q ∧ ∀ i, i < L → Stable (M + q*i)
```
Obě věty plynou z `unstable_runs`, `stable_runs` a pomocné věty `run_progression`. `lake build` projde a `#print axioms` dává
propext, Classical.choice, Quot.sound.

## Data (`COMPUTATIONALLY VERIFIED`, tabulka R-0303, `runsq.c`, 40 s)

Nejdelší úsek po sobě jdoucích certifikovaně nestabilních členů posloupnosti $\rho+q\mathbb N$ mezi $n\le4\cdot10^9/3$ (výstup
`runsq.txt`):

| $q$ | délky pro $\rho=0,1,\dots,q-1$ |
|---|---|
| 2 | 22, 16 |
| 3 | 9, 14, 16 |
| 4 | 17, 8, 11, 11 |
| 5 | 11, 8, 10, 8, 11 |

Úsek 22 pro sudá čísla začíná na 339 733 334, tedy na dvojnásobku začátku úseku 22 z T0030 (R-0353). Data dávají jen dolní meze.

## Co ověřeno a co ne

Důkaz je jednořádková redukce na T0030 (R-0352), strojově ověřená v Leanu. Samostatná oponentura není potřeba: jde o čistě
kombinatorický krok a Lean ho kontroluje celý. Data jsou ilustrace.
