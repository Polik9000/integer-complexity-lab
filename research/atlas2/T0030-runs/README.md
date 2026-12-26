# T0030 · Libovolně dlouhé úseky nestabilních i stabilních čísel

Vlastní úkol `…/loop/tasks/T0030-self.md`. Značení jako v T0003: $U$ nestabilní čísla ($C_*(n)<C(n)$), $S=\mathbb N\setminus U$
stabilní, $F(a,b)$ rekurence (10) rukopisu (kalkul cest), $\gamma(a)$ rezerva rozkladu (rukopis za (13)), $M,V,\Phi$, $\kappa$,
$\kappa_B$ jako v T0003, $e=\delta(2)$.

## Výsledek

**Věta 1 (dlouhé úseky nestabilních čísel; `PROVEN` za stejných předpokladů jako R-0317).** Pro každé $L\ge1$ existuje
nekonečně mnoho $N$ takových, že $N,N+1,\dots,N+L-1\in U$. Nejmenší takové $N$ splňuje $\log_3N\le L^{6/e+o(1)}$
($6/e\approx55{,}96$).

**Věta 2 (dlouhé úseky stabilních čísel; `PROVEN`, tytéž předpoklady).** Pro každé $L\ge1$ a každé
$k\ge k_0(L):=\max_{1\le b\le L}\kappa_B(1,b)$ jsou čísla $3^k,3^k+1,\dots,3^k+L$ všechna stabilní. Přitom
$k_0(L)\le L^{2\log_32/e+o(1)}$ ($2\log_32/e\approx11{,}77$). Kvalitativně je Věta 2 bezprostřední důsledek Lemmatu 4.2
rukopisu (každé pevné $c\ge1$ dává pro velká $\ell$ stabilní $3^\ell+c$): stačí vzít maximum konečně mnoha prahů. Nové je
jen explicitní $k_0(L)$ (upozornil oponent O).

**Důsledek 3.** Horní Banachovy hustoty $U$ i $S$ jsou rovny 1 a dolní jsou rovny 0. Žádná z množin $U$, $S$ není syndetická:
mezery mezi po sobě jdoucími nestabilními čísly i mezi po sobě jdoucími stabilními čísly jsou neomezené. Pro nejdelší úsek
$\lambda_U(X)$ nestabilních, resp. $\lambda_S(X)$ stabilních čísel v $[1,X]$ platí
$\lambda_U(X)\ge(\log_3X)^{e/6-o(1)}$ a $\lambda_S(X)\ge(\log_3X)^{e/(2\log_32)-o(1)}$ ($e/6\approx0{,}0179$,
$e/(2\log_32)\approx0{,}0850$).

Pro srovnání: $U$ neobsahuje žádnou nekonečnou aritmetickou posloupnost (R-0323), obsahuje ale libovolně dlouhé úseky po
sobě jdoucích čísel. Přirozená hustota $U$ zůstává otevřená. Věty 1–2 říkají jen to, že ji nelze určit lokálně: v každé
délce se najdou okna celá z $U$ i okna celá z $S$. Tvrzení o dlouhých úsecích $U$ nebo $S$ jsme v přečtených zdrojích
(Altman A45, Altman–Arias de Reyna 2025, rukopis PR #30) nenašli.

## Lean (`FORMALLY VERIFIED`, kvalitativní tvar Vět 1–2)

`lean/IntegerComplexity/Atlas2/Runs.lean`:
```lean
def Stable (n : Nat) : Prop := 0 < n ∧ star n = C n
def UnstableRuns : Prop := ∀ L X₀ : Nat, ∃ N, X₀ ≤ N ∧ ∀ i, i < L → Unstable (N+i)
def StableRuns : Prop := ∀ L X₀ : Nat, ∃ N, X₀ ≤ N ∧ ∀ i, i < L → Stable (N+i)
theorem unstable_runs : UnstableRuns
theorem stable_runs : StableRuns
theorem Path.gap_lower (h : Path a y z) (ha : 0 < a) : Gap a H → y < a → star a + min (s y) (H+1) ≤ z
```
`Unstable n := 0 < n ∧ star n < C n` (Target.lean). `lake build` projde, bez `sorry` a `native_decide`. `#print axioms` dává
u všech tří propext, Classical.choice, Quot.sound.

Lean dokazuje věty z hotových vět knihovny: `affine_explicit` (Věta A s prahem $(3^{D+4})^{13}$), `trajectory_explicit`
(Důsledek B), `seed_explicit` (Lemma C(ii) s `Gap`), `F_one`. Kvantitativní odhady ani Důsledek 3 v Leanu nejsou. Konstrukce
v Leanu je jednodušší než v textu a hodnotu $C(3i+1)$ odhaduje hrubě, přes $C(n)\le n$:
- $b=3^{\ell-1}+3^E\,U_R$ s opakovanou jedničkou $U_R=(3^R-1)/2$, $E=L$ a $R=3L+4$;
- $a=3b-1=3^\ell+c$ s $c=3^{E+1}U_R-1$.

## Lemma 4 (obecný tvar Lemmatu 2 z T0028; `PROVEN`)

Nechť $a\ge2$ a $1\le x<a$ (předpoklad $3\nmid a$ není potřeba; Lean `Path.gap_lower` ho nemá). Pak $F(a,x)\ge C_*(a)+\min(s(x),\gamma(a))$. Navíc $F(a,x)\le C_*(a)+s(x)$.

*Důkaz.* Případy (i)–(iii) z důkazu Lemmatu 1 v T0007 (všechny dosažené offsety jsou $\le x<a$):
- (i) Cesta jen s mocninami 3 jako násobiteli stojí aspoň $C_*(a)+s(x)$ (Lemma 4.1 rukopisu).
- (ii) Cesta, jejíž první jiný násobitel je $3^vd$ s $d\mid a$, $1<d<a$, $3\nmid d$, stojí aspoň $C_*(d)+C_*(a/d)\ge C_*(a)+\gamma(a)$.
- (iii) Násobitel $3^va$ by vyžadoval offset dělitelný $a$, ale offsety jsou kladné a menší než $a$.

Horní mez: Hornerova cesta přes trojkové číslice $x$ stojí $C_*(a)+s(x)$ (jako v důkazu Důsledku B, T0003). Oponent N
v T0028 potvrdil, že předpoklady $b=(a+1)/3$ a $3\nmid b$ z T0028 nejsou potřeba. ∎

## Důkaz Věty 1

Rodina z T0007 a T0028: $r\ge1$, $3\le\ell_1<\dots<\ell_r$, $a=\sum_{j\le r}3^{\ell_j}+11$, $c_r=a-3^{\ell_r}$, $b=(a+1)/3
=\sum_j3^{\ell_j-1}+4$. Pro $0\le i<L$ položme $N_i=a3^k+b+i$ a
$$H_0:=2+\max_{0\le i<L}C(3i+1),\qquad r:=H_0-1,\qquad \ell_1\ge\log_3(L+4)+1 .$$
1. *Stabilita a rezerva $a$.* Lemma C(ii) z T0003 s $c=c_r$ ($3\nmid c_r$, $s(c_r)=r+2$):
   - pro $\ell_r\ge\kappa_B(1,c_r)$ je $a$ stabilní a $C(a)=3\ell_r+r+2$;
   - s $H=H_0-1$ je $\gamma(a)>H_0-1$, tedy $\gamma(a)\ge H_0$, pro $\ell_r>2(M(r+H_0+1)+\lfloor\log_3c_r\rfloor)+\log_3(1+c_r)$.

   Podmínka $\ell_r>L(c_r)$ je splněna, protože $\log_3(c_r+1)\le\ell_{r-1}+1$.
2. *Ciferné součty.* Protože $4+i\le L+3<3^{\ell_1-1}$, nevzniká přenos a $s(b+i)=r+s(4+i)\ge r+1=H_0$.
3. *Dolní mez pro $F$.* $b+i<a$, takže Lemma 4 dává $F(a,b+i)\ge C(a)+\min(s(b+i),\gamma(a))\ge C(a)+H_0\ge C(a)+2+C(3i+1)$.
4. *Levný trojnásobek.* $3N_i=a3^{k+1}+a+1+3i=a(3^{k+1}+1)+(3i+1)$, tedy
   $C(3N_i)\le C(a)+3k+4+C(3i+1)$, neboli $C(3N_i)-3\le U_i:=3k+C(a)+1+C(3i+1)$.
5. *Spor (jako Lemma 1 z T0028).* Předpokládejme $C(N_i)\le U_i$. Protože $N_i>a3^k$, je
   $\delta(N_i)<\delta(a)+1+C(3i+1)=:\Lambda_i$. Je-li $k\ge\kappa(\Lambda_i,a,b+i)$, dává Věta A (R-0308)
   $C(N_i)=3k+F(a,b+i)\ge U_i+1$, spor. Tedy $C(N_i)\ge U_i+1>C(3N_i)-3$ a $N_i\in U$.

Platí $\delta(a)<s(c_r)=r+2$, takže $\Lambda_i<r+2+1+(H_0-2)=2H_0$. Stačí tedy jediné $k\ge\kappa(2H_0,a,b+L)$, protože $\kappa$ je
neklesající v $\Lambda$ i v $b$. Pro každé takové $k$ je $N_0,\dots,N_{L-1}$ úsek $L$ po sobě jdoucích nestabilních čísel. Různá $k$
dávají různé úseky. ∎

*Odhad velikosti.*
- Binární metoda dává $C(n)\le3\lfloor\log_2n\rfloor+1$, tedy $H_0\le3\log_2(3L)+3$.
- Zvolme $\ell_j=\ell_1+j-1$ pro $j<r$, takže $\ell_{r-1}=O(\log L)$.
- Podle Lemmatu 0 z T0003 a odhadu z T0007/T0028 je $\kappa_B(1,c_r)\le7\Phi(r+3)+5\ell_{r-1}+9$.
- Podmínku pro $\gamma$ kryje $2\Phi(2H_0)+3\ell_{r-1}+5$. Stačí tedy $\ell_r\approx2\Phi(2H_0)+7\Phi(H_0+2)+O(\log L)$.
- Dále $\kappa(2H_0,a,b+L)\le3\Phi(2H_0+1)+4\ell_r+8$.

Proto $\log_3N\le k+\ell_r+1=O(\Phi(2H_0+1))$. Protože $2H_0+1\le6\log_2(3L)+7$, je $\Phi(2H_0+1)\le L^{6/e+o(1)}$.

## Důkaz Věty 2

$F(1,x)=s(x)$ pro všechna $x\ge1$: násobitelé cesty z $(1,x)$ jsou jen mocniny 3, takže dolní mez dává Lemma 4.1 rukopisu
s $C_*(1)=0$ a horní mez Hornerova cesta (tak se to užívá i v důkazu Lemmatu C(ii) v T0003). Pro $1\le b\le L$ a
$k\ge\kappa_B(1,b)$ dává Důsledek B (T0003) $L_j(3^k+b)-3k=F(1,3^jb)=s(3^jb)=s(b)$ pro všechna $j\ge0$. Posloupnost $L_j$ je
tedy konstantní, $C_*(3^k+b)=C(3^k+b)$ a $3^k+b\in S$. Číslo $3^k$ je stabilní ($C(3^{k+j})=3k+3j$). ∎

*Odhad.* $\Lambda_0=s(b)\le S:=2(\lfloor\log_3L\rfloor+1)$, tedy
$\kappa_B(1,b)\le2\Phi(S)+\Phi(S+1)+4\log_3(L+2)+3+4\Phi(S)+\log_3L+1\le7\Phi(S+1)+5\log_3(L+2)+4$. To je
$\le L^{2\log_32/e+o(1)}$.

## Důkaz Důsledku 3

Množina obsahující libovolně dlouhé úseky po sobě jdoucích čísel má horní Banachovu hustotu 1 a její doplněk má dolní
Banachovu hustotu 0 a není syndetický. Věta 1 to dává pro $U$, Věta 2 pro $S$. Kvantitativní tvar: úsek délky $L$ z Věty 1
leží pod $3^{L^{6/e+o(1)}}$, z Věty 2 pod $3^{k_0(L)+1}$. Inverzí dostaneme uvedené mocniny $\log_3X$. ∎

## Data (`COMPUTATIONALLY VERIFIED`, tabulka R-0303)

`runs.c` projde všechna $n\le4\cdot10^9/3$. Za *certifikovaně nestabilní* považuje $n$, u něhož tabulka ukazuje pokles
$C(3^jn)<C(n)+3j$ pro nějaké $j$ s $3^jn\le4\cdot10^9$; to je rigorózní důkaz $n\in U$. Výstup (`runs.txt`, 19 s):
- nejdelší úsek po sobě jdoucích certifikovaně nestabilních čísel má délku **22**: $169\,866\,667,\dots,169\,866\,688$;
- `check_run.py` (Python) nezávisle potvrdil, že všech 22 čísel je certifikovaně nestabilních a že oba sousedé pokles
  v tabulce nemají. Maximalitu nezávisle potvrdil oponent O vlastním skenem (`red-team/myruns.c`) nad vlastní tabulkou
  do $5{,}2\cdot10^8$, která se shoduje s prefixem tabulky R-0303;
- mechanismus Věty 1 vysvětluje 19 z 22 čísel: $3n=509\,600\,000+3i+1$ s levným $C(509\,600\,000)=59$. Pro $i=14,18,20$ je
  $C(3n)=C(n)+3$ a pokles je až v kroku 2: $C(9n)=64<C(n)+6$ (opraveno po oponentuře O, `check_run.py` to vypisuje).
  Oponent pro ně našel rozklady $9(s+14)=1+4\cdot382\,200\,032$, $9(s+18)=5\cdot305\,760\,033$, $9(s+20)=1+7\cdot218\,400\,026$;
- nejmenší začátek úseku délky aspoň $L$ je 1, 1366, 6297, 18891, 18891, 323632 ($L=6$–8), 1557334 ($L=9$–11),
  12395861, 49554774, 55814827 ($L=14$–15), 79653547 ($L=16$–17) a 169866667 ($L=18$–22). Seznam „první maximální úsek
  délky přesně $L$“ je v `runs.txt` (není monotónní). Opraveno po oponentuře O; `runs.c` teď započítá i úsek otevřený na
  konci rozsahu, výsledek se tím nezměnil.

Data dávají jen dolní meze délek úseků v $U$ (sousedé úseku nemusí být stabilní). Pro $S$ data nic nedokazují, protože
stabilitu z konečné tabulky certifikovat nelze.

## Oponentura O (independent-context AI check, same model)

`red-team/`: fáze 1 (rekonstrukce před čtením README), fáze 2, vlastní sken. Verdikt: Lemma 4, Věty 1–2 a Důsledek 3 jsou
správné, žádná matematická chyba. Opraveno: popis mechanismu u 3 z 22 čísel, seznam prvních úseků, otevřený úsek
v `runs.c`, citace u Věty 2, zaokrouhlení $6/e$. Lean soubory oponent O nečetl (předběžně je sestavil recenzent).

## Co to nedokazuje

Nic o přirozené ani logaritmické hustotě $U$. Exponenty $6/e$ a $2\log_32/e$ pocházejí z hrubých prahů Věty A a nejsou
ostré.

## Reprodukce

```bash
gcc -O2 -o runs research/atlas2/T0030-runs/runs.c
ICL_COST_BIN=<cesta k tabulce R-0303> ./runs > runs.txt
python3 research/atlas2/T0030-runs/check_run.py <cesta k tabulce>
```
