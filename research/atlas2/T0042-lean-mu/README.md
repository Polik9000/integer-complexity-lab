# T0042 — Lean: Věta 1 z T0039 (μ-zobecnění Lemmatu 4)

Úkol `…/loop/tasks/T0042.md` (recenzent, priorita normal). Soubor `lean/IntegerComplexity/Atlas2/MuBound.lean`.

## Proč by úspěch byl kvalitativně nový

Věta 1 z T0039 je dolní mez pro „cenu cesty“ $F(a,b)$, tedy pro to, kolik jedniček stojí zapsat $a\cdot3^k+b$ při velkém $k$.
Je klíčová pro vyloučení alternativy (A) a vstupuje do podmíněných vět T0039 a T0041. Dosud byla dokázaná jen na papíře.
Teď ji ověřil počítač (Lean 4, bez `sorry`) a její znění je tím zafixované.

## Verdikt

**Outcome A: krok 1 i 2 hotové, `FORMALLY VERIFIED`.**

## Tvrzení se štítky (všechna `FORMALLY VERIFIED`; axiomy propext, Classical.choice, Quot.sound, příp. jen propext a Quot.sound)

- `Path.one_lower` (T0039, Lemma 1a): každý certifikát `Path e x z` s $e\ge2$ a $1\le x<e$ má $z\ge C_*(e)+1$.
- `MuGe a b M`: každé $1\le t<b$ s $\gcd(3t-1,a)>1$ má $s(t)\ge M$. Jde o tvar „$M\le\mu(a)$“, takže není potřeba minimum přes
  množinu.
- `Path.mu_lower`, `F_mu_lower` (T0039, Věta 1): pro $a\ge2$, $3b=a+1$, `Gap a H` a `MuGe a b M` platí
  $$F(a,b)\ \ge\ C_*(a)+\min\bigl(s(b),\ M+H+2\bigr).$$
  S $\gamma(a)=H+1$ a $M=\mu(a)$ je to přesně $C_*(a)+\min(s(b),1+\mu(a)+\gamma(a))$. (`Gap a H` z `Atlas/Factors.lean` říká
  $C_*(d)+C_*(f)>C_*(a)+H$ pro každý netriviální rozklad $a=df$.)
- `muGe_two` (T0039, Lemma 2b, směr, který se používá): je-li $3^{j+1}-1$ nesoudělné s $a$ pro každé $j$ s $3^j<b$, pak
  `MuGe a b 2`. Pomocné věty `s_eq_zero` ($s(n)=0\Rightarrow n=0$) a `s_eq_one` ($s(n)=1\Rightarrow n=3^j$).
- `muGe_prime`, `gap_prime`: pro prvočíselné $a$ (`IsPrime` z `Atlas/Primes.lean`) s $3b=a+1$ platí `MuGe a b M` i `Gap a H`
  pro každé $M$, $H$. Věta 1 pak dává $F(a,b)\ge C_*(a)+s(b)$, což už obsahuje `F_prime` z `DipsPrime.lean` (T0021).

## Jak se důkaz liší od papírového

Papírový důkaz rozkládá cestu na předponu přičítání, posuny a první netriviální násobitel. Lean pracuje s induktivní gramatikou
`Path`, kde jdou kroky v libovolném pořadí. Proto se dokazuje silnější pomocné tvrzení `mu_aux` s nahromaděnou předponou:
pro každý certifikát `Path a y z` a každé $T,w$ s $b=T+3^wy$ platí $C_*(a)+\min(s(b),M+H+2)\le s(T)+z$.
- `plus`: $T$ se zvětší o $3^wx$ (užito $s\le C$ a subaditivita $s$).
- `times` s $u=1$: $w$ se zvětší o $r$.
- `times` s $u>1$: zbytek odhadne Lemma 1a a `Gap`. Předpona $T$ splňuje $u\mid3T-1$ (z $3b=a+1$ a $u\mid a$), $T\ge1$
  (z nesoudělnosti $a$ a $b$) a $T<b$, takže $s(T)\ge M$.

## Jak reprodukovat

```bash
cd lean && lake build && lake env lean scripts/CheckAxioms.lean
```

Výsledek: `Build completed successfully (38 jobs)`. Ve výstupu `CheckAxioms` není `sorryAx`. Nové věty závisí jen na
propext, Classical.choice a Quot.sound (`muGe_two` a `muGe_prime` jen na propext a Quot.sound). Toolchain Lean 4.35.0
(`lean-toolchain`), bez Mathlibu, bez `native_decide`.

## Co ověřeno a co ne

- Ověřil kernel Leanu. Znění jsem porovnal s T0039 Větou 1, Lemmatem 1a a Lemmatem 2b.
- Formalizován je jen směr Lemmatu 2b, který se používá (nesoudělnost ⇒ $\mu\ge2$). Opačný směr ne.
- `Path` je gramatika z `Atlas/Affine.lean`. Vztah $F(a,b)$ k $C(a3^k+b)$ pro velká $k$ je věta `affine`, už dříve
  `FORMALLY VERIFIED`.

## Návrh dalšího kroku

Formalizovat Lemma 2 a cestovou větu (Věta 4) z T0041: obě jsou elementární a dávají přímo certifikát `Path`.
