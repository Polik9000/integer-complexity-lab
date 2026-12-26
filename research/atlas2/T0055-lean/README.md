# T0055 · Lean: Tvrzení 1 z T0052 a dichotomie z T0053

Úkol `…/loop/tasks/T0055.md` (stopa F). Výsledek: soubor `lean/IntegerComplexity/Atlas2/Barrier.lean`, bez `sorry` a bez
`native_decide`. `lake build` prošel (46 úloh). `#print axioms` u všech pěti vět vypisuje `[propext, Classical.choice, Quot.sound]`
(`lean/scripts/CheckAxioms.lean`).

## Verdikt

**Outcome A pro zadání formalizace** (obě části hotové). Matematicky nové nic není; jde o zafixování znění.
- Část 1 (T0052 Tvrzení 1, první nerovnost) je formalizovaná celá.
- Část 2 (T0053 Věta 1) je formalizovaná v počítací podobě. Krok „(Q) ⇒ (L1*)“ je předpoklad, protože T0047 Věta 6′ v Leanu
  není.

## Pro středoškoláka

Počítač zkontroloval dva důkazy, které jsme dřív napsali jen na papír:
1. Prvočíslo, které končí v trojkové soustavě dlouhým blokem dvojek, dává nekonečně mnoho čísel, která se „ustalují“ dlouho.
2. Počítání nestabilních čísel přes dichotomii: každá hlava je buď sama nestabilní, nebo z ní vyrobíme jiné nestabilní číslo.
   Vyrobená čísla jsou navzájem různá, takže dostaneme aspoň polovinu tolika nestabilních čísel, kolik je hlav.

## Co je v Leanu

1. **`barrier_family`** (T0052 Tvrzení 1, první nerovnost, celočíselný tvar).
   - Předpoklady: `IsPrime a`, `1 ≤ h`, `3^h * A = a + 1` a `3^(C a + 2) < 3^(s A) * a^3`.
   - Poslední předpoklad říká $\delta(a)+2<s(A)$. Protože $s(A)$ je celé, je to totéž co $s(A)\ge\lfloor\delta(a)\rfloor+3$.
   - Závěr: pro každé $X$ existuje $N\ge X$ s $K(N)\ge h$ a $3^{C_*(N)}a^3<3^{C(a)+2}N^3$, tj. $\delta_{st}(N)<\delta(a)+2$.
     Odtud $h\le K_{>1}^{st}(\delta(a)+2)$.
   - Důkaz: `shift_family` (T0040 Věta 1) s $\gamma(a)=\infty$ pro prvočísla (`gap_prime`) a s $\Delta(a)\le\delta(a)$. To poslední
     plyne z $a^3\le3^{C_*(a)}$ (nové pomocné lemma `cube_star`).
2. **`unstable_of_margin`** (T0053 Lemma E = R-0350): pro $a\ge2$, $a\equiv2\pmod3$ a $C(a3^k+b)\ge3k+C(a)+3$, kde $b=(a+1)/3$,
   je $a3^k+b$ nestabilní. Zobecňuje `l1star_unstable` z blokové rodiny na libovolné $a$.
3. **`nval_inj`**: čísla $N_a=a3^{k_a}+(a+1)/3$ jsou navzájem různá, je-li $3\nmid a$ a $a<3^{k_a}$.
   - Pro $k<k'$ dává porovnání velikostí $a'<3^k$. Zbytky modulo $3^k$ pak dávají $b=b'$ a $a=a'3^{k'-k}$, spor s $3\nmid a$.
   - Pro $k=k'$ je $|b-b'|<3^k$, takže $a=a'$.
   - Ve Větě 1 z T0053 je $k_a\ge5\ell_a+7+\dots$, takže $a<3^{\ell_a+1}\le3^{k_a}$ platí.
4. **`dichotomy_count`** (T0053 Věta 1, počítací podoba). Seznam hlav bez opakování splňuje:
   - každá hlava má $a\ge2$ a $a\equiv2\pmod3$;
   - každá stabilní hlava má $a<3^{k_a}$;
   - každá hlava je nestabilní, nebo splňuje (L1*) v bodě $k_a$.

   Pak existuje seznam bez opakování, jehož prvky jsou nestabilní a každý je hlava nebo nějaké $N_a$. Je aspoň poloviční
   délky než seznam hlav.
5. **`dichotomy_count_Q`**: totéž s abstraktním předpokladem `Q a (k a)` („(Q)$(a;2,T_a)$ a ostatní podmínky Věty 1“).
   Implikace `Q ⇒ (L1*)` pro stabilní hlavy je předpoklad `hV6`; je to T0047 Věta 6′, která formalizovaná není.

## Co ověřeno a co ne

- `FORMALLY VERIFIED`: všech pět vět výše a pomocné `cube_star`.
- Neformalizované:
  - T0047 Věta 6′ ((Q) ⇒ (L1*));
  - druhá nerovnost T0052 Tvrzení 1 ($K_{>1}^{st}\le F$, T0048 Důsledek 3 (b′), stojí na `LITERATURE`);
  - T0053 Důsledek 2 (počty prvočísel z BMOR2018).

## Jak reprodukovat

```
cd lean && lake build                                  # 46 úloh
lake env lean scripts/CheckAxioms.lean                 # poslední řádky: pět vět T0055
```
Lean 4.35.0 (toolchain podle `lean/lean-toolchain`).
