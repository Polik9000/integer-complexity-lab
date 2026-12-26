# T0057 · Lean: δ_st → ∞ v kvadratické a kubické rodině

Úkol `…/loop/tasks/T0057.md` (stopa F). Výsledek je soubor `lean/IntegerComplexity/Atlas2/StableLower.lean`, bez `sorry`
a bez `native_decide`. `lake build` prošel (47 úloh). `#print axioms` vypisuje u všech vět `[propext, Classical.choice, Quot.sound]`,
u `cube_two` jen `[propext, Quot.sound]` (`lean/scripts/CheckAxioms.lean`).

## Verdikt

**Outcome A pro zadání formalizace.** Obě rodiny mají v Leanu dolní i horní mez pro $\delta_{st}(N)$:
- kvadratická (T0044): $\delta_{st}(N)\in[2q+1-\log_32,\ 2q+n+2]$;
- kubická (T0046): $\delta_{st}(N)\in[2q_1+q_2-\log_32,\ 2q_1+q_2+n+1]$.

Zadání žádalo $2q_1+q_2-o(1)$ nebo slabší, ale rostoucí mez. Formální mez má místo $o(1)$ konstantu $\log_32\approx0{,}63$
a je explicitní. Matematicky nové nic není: zostřená dolní mez pro hlavu je argument oponentury T0046 a autor ho tehdy
přepočítal (R-0376, `PROVEN`). Teď je strojově ověřený.

## Pro středoškoláka

Dřív jsme v Leanu dokázali, že číslo $N$ potřebuje hodně násobení trojkou, než se jeho cena ustálí. Zároveň jsme dokázali,
že jeho ustálená nadváha $\delta_{st}(N)$ je *nejvýš* určitá hodnota. Chyběla druhá strana, že nadváha je také *aspoň*
podobně velká. Bez ní by šlo namítnout, že jde o čísla s malou nadváhou, u kterých velké $K$ nic neznamená. Teď počítač
ověřil obě strany. Rodiny proto opravdu ukazují, že $K$ roste jako druhá, resp. třetí mocnina skutečné nadváhy.

## Co je v Leanu

1. **`star_lower_of_F`.** Platí-li $w\le F(a,3^jb)$ pro všechny sloupce $j$, je $3k+w\le C_*(3^ka+b)$ pro všechna velká $k$.
   Důkaz: afinní rekurence (`trajectory`) dává $C_*(3^ka+b)=3k+F(a,3^{K}b)$. Zobecňuje dolní polovinu `stable_bound`
   (tam $w=C_*(a)$).
2. **`K_of_columns_two`.** `K_of_columns` s dolní mezí. Když navíc $w\le F(a,3^jb)$ pro všechna $j$ a
   $3^D(a+1)^3\le m\cdot3^w$, mají svědci i $3^DN^3\le m\cdot3^{C_*(N)}$. Svědek je $N=3^ka+b$ s $3^k\ge b$, takže
   $N\le3^k(a+1)$.
3. **`cube_two`.** Z $81A\le101\cdot3^L$ plyne $3^DA^3\le2\cdot3^{3L+D}$, protože $101^3\le2\cdot81^3$.
4. **`quad_family_two`, `quad_q_two`** (T0044):
   - Pro $n,q\ge1$ jsou libovolně velká $N$ s $K(N)\ge qn$, $3^{C_*(N)}\le3^{2q+n+2}N^3$ a $3^{2q+1}N^3\le2\cdot3^{C_*(N)}$.
   - Dolní mez dává $w=C_*(a)=3\ell+2q+1$ (hlava je stabilní semínko) a velikost $9\cdot3^{qn}\le3^\ell$.
   - Pro $n=2q$: $K\ge2q^2$ a $\delta_{st}\in[2q+1-\log_32,\ 4q+2]$.
5. **`cubic_head_lower`** (hlava T0046). Pro velké $\ell_2$ je $C_*\bigl((3^{\ell_1}+c_1)(3^{\ell_2}+c_2)\bigr)\ge C_*(a_1)+q_2+3\ell_2$, tedy
   $C_*(a)\ge C_*(a_1)+C_*(a_2)$.
   - Zostřuje `prod_head` (i) o $q_2$.
   - Důkaz podle oponentury T0046: $s(c_2a_1)=q_2+2q_1q_2$, protože $c_2a_1=3^{\ell_1}c_2+c_0$ a bloky se nepřekrývají.
   - Pro každé odloupnutí $3^jc_2a_1=T+3^va_1y$ platí $s(T)+s(y)\ge q_2$. Je totiž $s(T)+(1+2q_1)s(y)\ge q_2+2q_1q_2$; pro
     $s(y)\le q_2$ odtud mez plyne a pro $s(y)>q_2$ je triviální.
   - `F_gen_lower` s $G=q_2$ a okrajem $n+2+q_2$ dává $F(a_1,\cdot)\ge C_*(a_1)+q_2$. Nakonec se použije `star_lower_of_F`.
6. **`cubic_family_two`, `cubic_t2_two`** (T0046):
   - Pro $n,q_1\ge1$, $2q_1+1\le q_2$ a $q_2+1\le2q_1n$ jsou libovolně velká $N$ s $K(N)\ge q_1q_2n$,
     $3^{C_*(N)}\le3^{2q_1+q_2+n+1}N^3$ a $3^{2q_1+q_2}N^3\le2\cdot3^{C_*(N)}$.
   - Pro $q_1=t$, $q_2=2t+1$, $n=2t$: $K\ge4t^3+2t^2$ a $\delta_{st}\in[4t+1-\log_32,\ 6t+2]$.
   - Rodina je tedy kubická ve skutečném $\delta_{st}$, které roste nade všechny meze.

Původní věty (`quad_family`, `cubic_family`, …) zůstaly beze změny. Nové věty jejich důkazy opakují s rozšířeným závěrem.

## Co ověřeno a co ne

- `FORMALLY VERIFIED`: všech osm vět výše.
- Neformalizováno: nic z rozsahu úkolu. Konstantu $\tfrac1{54}$ v $K\ge(\delta_{st}-2)^3/54$ Lean nezapisuje (jako dřív). Těsnost
  $K(N)=h$ se netvrdí.
- Výsledky nejsou numerické. Žádná čísla z rodiny se nepočítají, protože prahy semínek jsou astronomické.

## Jak reprodukovat

```
cd lean && lake build                       # 47 úloh, Lean 4.35.0
lake env lean scripts/CheckAxioms.lean      # posledních osm řádků
```
