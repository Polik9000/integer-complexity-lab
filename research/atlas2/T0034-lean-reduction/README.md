# T0034 · Lean: podmíněné redukce k velkým počtům nestabilních čísel

Zadání `…/loop/tasks/T0034.md` (recenzent). Strojově ověřuje Větu 2 z T0025 („(L1\*) ⇒ $\#U(X)\ge X^c$“) a Větu 1 z T0032
(polynomiální práh ⇒ $\exp(c(\log X)^{1/d})$). Soubor `lean/IntegerComplexity/Atlas2/Reduction.lean`.

## Znění (`FORMALLY VERIFIED`)

```lean
def GapsGe (G : Nat) : List Nat → Prop
  | [] => True
  | [_] => True
  | x :: y :: t => x + G ≤ y ∧ GapsGe G (y :: t)

def L1StarAt (G : Nat) (P : Nat → Nat → Nat) : Prop :=
  ∀ (es : List Nat) (l : Nat), 3 ≤ l → Asc 3 es → (∀ e ∈ es, e < l) → GapsGe G (es ++ [l]) →
    3 * P l (famr es) + C (fama es l) + 3 ≤ C (famN es l (P l (famr es)))

theorem triple_cost (hes : Asc 3 es) (hM : 3 ≤ M) (hlt : ∀ e ∈ es, e < M) (hl : M < l) (k : Nat) :
    C (3 * famN es l k) ≤ 3*k + C (fama es l) + 5

theorem l1star_count (hG : 1 ≤ G) (hL : L1StarAt G P)
    (hP1 : ∀ l r, l + 1 ≤ P l r) (hP2 : ∀ l r, 1 ≤ r → P l r + l + 1 ≤ A * (l + r)^d) :
    ∀ X n, A * ((5*G+2)*(n+1))^d < len3 X →
      ∃ lst : List Nat, lst.Nodup ∧ lst.length = 2^n ∧ ∀ N ∈ lst, Unstable N ∧ N ≤ X

theorem l1star_power (hG : 1 ≤ G) (hc : 1 ≤ c₀) (hL : L1StarAt G (fun l r => c₁*(r+1) + c₀*(l+1))) :
    ∃ A B X₀ : Nat, 0 < A ∧ ∀ X, X₀ ≤ X →
      ∃ lst : List Nat, lst.Nodup ∧ X ≤ B * lst.length^A ∧ ∀ N ∈ lst, Unstable N ∧ N ≤ X
```

Význam pojmů:
- `Asc 3 es`: rostoucí exponenty $\ge3$.
- `famc es` $=\sum3^{e}+11$, `fama es l` $=3^\ell+$`famc es`, `famb` $=(a+1)/3$, `famN es l k` $=3^ka+b$.
- `famr es` $=$ počet exponentů $+1=r$ (počet mocnin 3 v $a$), `len3` je počet trojkových číslic.
- `Unstable n := 0 < n ∧ star n < C n` (Target.lean).
- `L1StarAt G P` je přesně (L1\*) z T0025 v jediném bodě $k=P(\ell,r)$ pro všechny členy, jejichž exponenty včetně horního $\ell$
  mají mezery $\ge G$ a $\ell\ge3$, i pro prázdný seznam dolních exponentů.

`lake build` projde, bez `sorry` a `native_decide`. `#print axioms` dává pro `triple_cost`, `l1star_count` a `l1star_power`
propext, Classical.choice, Quot.sound.

## Co to znamená

- `l1star_power`: platí-li (L1\*) v lineárním bodě $k=c_1(r+1)+c_0(\ell+1)$ s celými $c_0\ge1$, $c_1\ge0$, je
  $\#U(X)\ge(X/B)^{1/A}$, tedy $\#U(X)\ge X^c$ pro nějaké $c>0$. Pro reálné konstanty s horní celou částí (T0025) stačí `l1star_count`
  s $d=1$, protože `P` je libovolná funkce.
- `l1star_count`: platí-li (L1\*) v bodě $P(\ell,r)$ s $\ell+1\le P$ a $P+\ell+1\le A(\ell+r)^d$, je $\#U(X)\ge2^n$ pro každé $n$
  s $A((5G+2)(n+1))^d<\mathrm{len3}\,X$, tedy $\#U(X)\ge\exp(c(\log X)^{1/d})$.
- `triple_cost` je Lemma 1 z T0025 s explicitním výrazem $3N=a(3^{k+1}+1)+1$.

Konstrukce v důkazu je jednodušší než v T0025:
- v každém bloku se volí exponent $G(3+2i+t_i)$ s $t_i\in\{0,1\}$, horní exponent je $\ell=G(3+2n)+1$;
- všechny členy mají stejné $\ell$ a $r=n+1$, a tedy i stejné $k$;
- různost plyne z `famN_inj` a `blk_nodup`, velikost z `fam_info`.

Konstanty jsou horší, ale to zadání dovoluje.

## Co ověřeno a co ne

Oprava po PR #33. Stará premisa byla nesplnitelná pro každý práh (prázdný seznam, $\ell=0$, $a=12$, $b=4$,
viz `Audit.impossible` v `lean/scripts/CheckAxioms.lean`). Konstrukce používá $\ell=G(3+2n)+1\ge4$.
Lean ověřuje opravené implikace. Existence vhodného prahu je otevřená. Konkrétní H-0013 je vyvrácena (T0056, R-0397). Lean tím fixuje přesné znění
cíle: kdokoli dokáže `L1StarAt G P` pro lineární nebo polynomiální `P`, dostane strojově ověřený řádový skok.
