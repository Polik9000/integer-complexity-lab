# T0044 · K vs δ_st bez prvočísel: nepodmíněná kvadratická rodina

Zadání `…/loop/tasks/T0044.md` (recenzent): najít nekonečnou rodinu $a\equiv-1\pmod{3^h}$ s $h\to\infty$, malým $\delta(a)$
a dokazatelně velkým okrajem $\gamma(a)$ (nebo μ-variantou). Výsledkem má být nepodmíněně $K\ge f(\delta_{st})$
se superpolynomiálním $f$, nebo aspoň $K/\delta_{st}\to\infty$. Případně sevřít horní mez $K\le g(\delta_{st})$.

Značení jako v T0040: $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min_jL_j(n)$, $\delta_{st}(n)=C_*(n)-3\log_3n$, $K(n)$ je první
index minima, $s$ je trojkový ciferný součet a $F(a,b)$ je rekurence cest (Lean `F`, `Path`). Okraj: `Gap a H` znamená, že každý
netriviální rozklad $a=df$ má $C_*(d)+C_*(f)>C_*(a)+H$.

## Verdikt

**Outcome A pro minimální cíl zadání ($K/\delta_{st}\to\infty$ nepodmíněně). Superpolynomiální cíl splněn není.**
1. **Věta 1 (`FORMALLY VERIFIED`, Lean `quad_family`).** Pro všechna $n,q\ge1$ existují libovolně velká $N$ s $K(N)\ge qn$
   a $\delta_{st}(N)\le2q+n+2$. Pro $n=2q$ to dává $K(N)\ge2q^2$ a $\delta_{st}(N)\le4q+2$, tedy
   $$K(N)\ \ge\ \tfrac18\bigl(\delta_{st}(N)-2\bigr)^2$$
   na nekonečné posloupnosti s $\delta_{st}\to\infty$. Nepotřebujeme žádné prvočíslo ani numerický certifikát.
2. **Důsledek 2 (`FORMALLY VERIFIED`, `not_linear`, `not_H0008`).** Žádná mez $K\le c\cdot\delta_{st}$ neplatí. H-0008 (a) je
   vyvrácena formálně, bez prvočíselného certifikátu a bez Věty A z R-0308. Stačí kvalitativní afinní rekurence, kterou Lean má.
3. **Tvrzení 3 (`PROVEN`, elementární).** Cenu obalu omezuje přenášení: $s(T)+s(a')\,s(y)\ge2h+1$. Proto schéma Věty 1
   (hlava s okrajem ze `seed`, jeden obal) nedá víc než $K\approx\delta_{st}^2/8$. Kvadratický exponent je pro toto schéma
   optimální až na posun $\delta_{st}$ o konstantu (rozbor níže).
4. **Bariéry (rozbor, ne tvrzení).** Prvočíselná cesta (T0040) potřebuje nekonečně mnoho prvočísel ve velmi řídké množině.
   μ-cesta (T0039/T0042) i cesta přes ciferné součty (Věta W) potřebují aritmetiku všech dělitelů složeného $a$, kterou neumíme
   zaručit. Cesta přes separaci (`seed`/`transfer`) okraj dá, ale ciferný součet se pak propisuje do defektu. Superpolynomiální mez
   by potřebovala hlavy s levnými rozklady pod kontrolou (návrh níže).
5. **Horní mez.** Bod 2 zadání už splňuje R-0358: $K\le2^{\delta_{st}+O(\log(\delta_{st}+2))}$. Nově tedy víme
   $\delta_{st}^2/8\lesssim K_{\max}(\delta_{st})\le2^{\delta_{st}+O(\log\delta_{st})}$. Dolní mez je nepodmíněná, exponenciální
   dolní mez zůstává podmíněná (H-0014).

## Proč by úspěch byl kvalitativně nový (stručně)

$K(n)$ říká, kolikrát je potřeba číslo $n$ vynásobit trojkou, než se jeho cena ustálí, a $\delta_{st}(n)$ měří, jak je $n$ drahé.
T0040 ukázal jednotlivá čísla, kde je $K$ mnohem větší než $\delta_{st}$. Všechna ale stála na konkrétních dokázaných prvočíslech,
takže šlo jen o konečně mnoho příkladů. Nekonečný růst $K/\delta_{st}$ závisel na hypotéze H-0014. Věta 1 dává nekonečnou rodinu
bez prvočísel, s $K$ rostoucím kvadraticky v $\delta_{st}$, a celý důkaz kontroluje Lean. V přečtených zdrojích jsme nepodmíněnou
superlineární dolní mez pro $K$ vůči $\delta_{st}$ nenašli. Dosud nejlepší nepodmíněná byla lineární (T0003, Věta D: $K\approx\delta_{st}/2$).

## Věta 1 (kvadratická rodina; `FORMALLY VERIFIED`)

**Konstrukce.** Pro $n,q\ge1$ a $h:=qn$ položme
- $U:=\frac{3^n-1}2=11\ldots1_3$ (n jedniček; Lean `qOnes n`), tedy $s(U)=n$ a $s(U+1)=n+1$;
- $c_0:=2(1+3^n+3^{2n}+\dots+3^{(q-1)n})$ (Lean `qTail n q`), tedy $s(c_0)=2q$, $c_0<3^h$ a klíčově $U\,c_0+1=3^h$;
- $c:=3^h+c_0$, tedy $s(c)=2q+1$ a $c\equiv2\pmod3$;
- $a:=3^\ell+c$ s $\ell$ tak velkým, aby `seed_explicit` dal `Gap a (n+1)` a $L_j(a)=3\ell+s(c)$ pro všechna $j$
  (stačí $\ell\ge2\cdot(3^{2q+n+6})^{13}+2\,\mathrm{len}_3c+1$ a $\ell\ge h+n+1$). Pak $a$ je stabilní a $C_*(a)=C(a)=3\ell+2q+1$;
- $b:=3^{\ell-h}U+U+1$, tedy $s(b)=2n+1$ a **obal** $3^hb=U\,a+1$ (Lean `wrap_id`);
- $N:=3^ka+b$ pro dost velké $k$ (Lean `trajectory`: pro všechna $j$ zároveň $L_j(N)=3k+F(a,3^jb)$).

**Tvrzení.** $K(N)\ge h=qn$ a $3^{C_*(N)}\le3^{2q+n+2}N^3$, tj. $\delta_{st}(N)\le2q+n+2$.

*Důkaz.* Tři kroky.

**(A) Obecná dolní mez (Lean `F_gen_lower`).** Nechť `Gap a H` a $G\le s(x)$. Dále nechť pro každý zápis $x=T+3^v a y$
s $y\ge1$ („odloupnutí celého násobku $a$“) platí $G\le s(T)+s(y)$. Pak $F(a,x)\ge C_*(a)+\min(G,H+1)$. Na rozdíl od T0030
Lemmatu 4 (`Path.gap_lower`) zde offset smí být větší než $a$. Indukce po cestě: plus-kroky sčítají prefix $T$ (cena
$\ge s(T)$), násobení trojkou ho posouvá, první netriviální násobitel $u\mid a$ je
- buď vlastní dělitel ($1<u$, $c'=a/u>1$): cena $\ge C_*(u)+C_*(c')>C_*(a)+H$;
- nebo $u=a$: hlava se stane 1, zbytek cesty stojí $\ge s(y)$ (`Path.unit`) a $L(a,r)\ge C_*(a)$, celkem $\ge C_*(a)+s(T)+s(y)$;
- a cesta bez násobitele stojí $C_*(a)+s(x)$ nebo víc.

**(B) Aritmetika obalu (Lean `wrap_cond`, `no_pow`).** Nechť $0\le j<h$, $i:=h-j\ge1$, $x=3^jb$, tedy $3^ix=Ua+1$. Nechť
$x=T+3^vay$ s $y\ge1$. Pak $3^iT=a\,m+1$ s $m:=U-3^{i+v}y$, $1\le m<U$ (pro $m=0$ by $3\mid1$). Protože $3^i\mid cm+1$, je
$T=3^{\ell-i}m+W$ s $W=(cm+1)/3^i$, a díky $\ell\ge h+n+1$ je $W<3^{\ell-i}$. Číslice se tedy nepřekrývají a
$s(T)=s(m)+s(W)$. Dále $s(m)+s(y)\ge s(m+3^{i+v}y)=s(U)=n$. Konečně $s(W)\ge2$. $W\ge1$ a $s(W)=1$ by znamenalo
$cm+1=3^f$, to ale nejde: pro $f<h$ je $cm+1>3^h$, pro $f\ge h$ plyne z $3^h\mid c_0m+1$ a $Uc_0=3^h-1$, že
$3^h\mid U-m$, a přitom $0<U-m<3^h$. Celkem $s(T)+s(y)\ge n+2$ a $s(x)=s(b)=2n+1\ge n+2$. Podle (A) s $G=n+2$, $H=n+1$:
$$F(a,3^jb)\ \ge\ C_*(a)+n+2\qquad(0\le j<h).$$
Bez číslice $3^h$ v $c$ (tj. pro $c=c_0$) by bylo $s(b)=n+1$ a mez by klesla na $n+1$, tedy na remízu (`check_wrap.py`, kontrola).

**(C) Obal je levný (Lean `wrap_upper`).** Cesta „plus 1, pak násobitel $a$ na offset $aU$, pak hlava 1 s offsetem $U$“ dává
$F(a,Ua+1)\le C(a)+s(U)+1=C_*(a)+n+1$.

**Závěr (Lean `K_of_columns`).** $L_j(N)\ge3k+C_*(a)+n+2>3k+C_*(a)+n+1\ge L_h(N)$ pro $j<h$, takže minimum není v žádném $j<h$ a
$K(N)\ge h$. Dále $C_*(N)\le L_h(N)\le3k+3\ell+2q+n+2$ a $N\ge3^{k+\ell}$, odtud $3^{C_*(N)}\le3^{2q+n+2}N^3$. ∎

**Velikost.** $\log_3N\ge\ell\approx2\cdot3^{13(2q+n+6)}$, čísla jsou tedy dvojitě exponenciální v $\delta_{st}$. Práh pro $k$ dává
kvalitativní `trajectory`. Explicitní verze (`trajectory_explicit` z Onset.lean) by šla dosadit, ale pro závěr ji nepotřebujeme.

**Volba parametrů.** Při rozpočtu $D=2q+n+2$ je $qn$ největší pro $n\approx2q$: $K\ge2q^2$ při $D=4q+2$. Obecně
$K\ge\max\{qn:2q+n+2\le D\}=\lfloor(D-2)^2/8\rfloor$ až na zaokrouhlení.

## Důsledek 2 (`FORMALLY VERIFIED`)

- `not_linear`: pro každé $c$ a $X$ existují $N\ge X$ a $D$ s $3^{C_*(N)}\le3^DN^3$ a $cD<K(N)$. Tedy $K\le c\,\delta_{st}$
  neplatí pro žádné $c$ (s $q=3c+3$, $n=2q$).
- `not_H0008`: celočíselný tvar H-0008 (a), `H0008 := ∀ n ≠ 1, Unstable n → 3^(K n+2) n^6 ≤ 3^(2 C_*(n))`, je nepravdivý
  ($q=n=7$: $K\ge49$, $\delta_{st}\le23$, H-0008 by dala $K\le44$). Tvar je ekvivalentní s $K\le2\delta_{st}-2$, protože
  $3^x$ je rostoucí. `Unstable` je definice z `Target.lean` ($0<n$, $C_*(n)<C(n)$). H-0008 tím padá podruhé, tentokrát formálně
  a nepodmíněně: T0040 potřeboval R-0308 a prvočíslo, tady stačí Lean `seed` a `trajectory`.

## Tvrzení 3: optimalita obalového schématu (`PROVEN` pro nerovnost; dosah je rozbor)

**Lemma (přenosy).** Nechť $3\nmid T$, $T,y\ge1$, $3\nmid a'$ a $3^h\mid T+a'y$. Pak $s(T)+s(a')s(y)\ge2h+1$.

*Důkaz.* Při sčítání $X=a'y$ a $T$ vznikne přenos v každém z řádů $0,\dots,h-1$. V řádu 0 je $T_0\ne0$ a $X_0+T_0\equiv0$, tedy
$X_0+T_0=3$. Ve vyšších řádech je $X_i+T_i+1\equiv0$, tedy $=3$. Každý přenos sníží ciferný součet o 2, takže
$s(X)+s(T)=s(X+T)+2\cdot\#\text{přenosů}\ge1+2h$, a $s(X)\le s(a')s(y)$ (Lean `sm`). ∎

**Rozbor (co to říká o schématu).** Ve Větě 1 je obal $3^hb=T+ay$ s $T=1$, $y=U$ a hlava $a=3^\ell+c$ má
$\delta_{st}(a)=s(c)-o(1)\ge s(a')-o(1)$, kde $a'=a\bmod3^h$. Předpokládejme, že minimum sloupců se nabývá takovým obalem
v kroku $h$ se $3\nmid T$. To je přirozené: kdyby $3\mid T$, šel by obal posunout o krok dřív. Pak
$\delta_{st}(N)\ge s(a')+s(T)+s(y)-o(1)$ a podle lemmatu je to $\ge2\sqrt{2h}+1-o(1)$ (AM-GM, minimum při $s(T)=1$), tedy
$K\lesssim(\delta_{st}-1)^2/8$. Věta 1 tuto hranici splňuje s rovností v lemmatu: $s(T)+s(c_0)s(U)=1+2qn=2h+1$.
Obecné tvrzení „každé $N=3^ka+b$ se stabilní hlavou s okrajem $\ge s(b)$ má $K(N)<(\delta_{st}(N)+s(a)-\delta_{st}(a))^2/8$“
považujeme za pravděpodobné. Krok „posun o řád dřív nezvýší cenu“ jsme ale pro obecné cesty nedotáhli (plus-kusy nad úrovní
násobitele se nedají rozložit na číslice zadarmo), takže to je jen `CONJECTURE`-úroveň rozboru, ne tvrzení.

Hlavy získané ze `seed`/`transfer` mají $s(a)-\delta_{st}(a)$ omezené. Každá vrstva přidává jen svůj ciferný součet a ten se celý
platí v defektu, protože $F(a_0,b_0)=C_*(a_0)+s(b_0)$ při okraji $>s(b_0)$. Proto přes ně kvadratickou hranici nepřekonáme.
Potřebovali bychom hlavy s $\delta_{st}(a)\ll s(a\bmod3^h)$, tj. s multiplikativními úsporami, a ty přirozeně přinášejí levné rozklady.

## Proč ne superpolynomiálně: bariéry (rozbor)

- **Prvočíselná cesta (T0040).** Rodina $a\equiv-1\pmod{3^h}$ s $\delta(a)=O(\log h)$ je extrémně řídká. Čísel s defektem
  $\le D$ do $X$ je velmi málo vůči $X$. V přečtených zdrojích jsme nenašli nástroj, který by v tak řídké množině zaručil
  nekonečně mnoho prvočísel.
- **μ-cesta (T0039, T0042).** Zobecnění na offsety $3^jA$ jde přímo: (A) výše s $x=3^jA$. Podmínka pak zní
  $\gcd(m-1,a)=1$ pro všechna $m\equiv0\pmod3$, $m\le a$, $s(m)<D$, kde $D\ge\Delta(a)+2$. Podle Věty W je ale $\delta(a)\ge\log_2(2h)-O(\log\log h)$,
  takže $D\to\infty$. Pro složené $a$ je to výrok o všech prvočinitelích vůči $\sim(\log a)^D/D!$ řídkým číslům. Pro nekonečnou
  rodinu ho neumíme dokázat a pro konkrétní velká $a$ ani spočítat.
- **Cesta přes ciferné součty (Věta W).** Podmínka ($*$) z T0040 je ekvivalentní s $C_*(d)+C_*(f)\ge C(a)+3$ pro všechny rozklady
  ($\Delta$ se zkrátí). Dolní mez $\delta_{st}\ge\omega(s)$ z Věty W ($\omega$ inverze k $D+\psi(D)$) je superaditivní:
  $\omega(x)+\omega(y)\le\omega(xy)$. Přitom $s(d)s(f)\ge s(a)$ je jediná obecná informace a $\delta(a)\ge\omega(s(a))$. Z ciferných
  součtů dělitelů se tedy ($*$) certifikovat nedá.
- **Separace (`seed`/`transfer`, T0003 Lemma C).** Dá okraj zdarma, ale za cenu ciferného součtu v defektu. Kam až to vede, ukazuje
  Věta 1 s Tvrzením 3: kvadraticky.

## Data a kontroly

`check_wrap.py` → `check_wrap.txt`. Krok (B) jsme hrubou silou ověřili pro $n\le5$, $q\le4$ a tři hodnoty $\ell$ ($\ell$ zde
nesplňuje práh `seed`, kontrolujeme jen aritmetiku): 1356 rozkladů $x=T+3^vay$, žádná výjimka. Kontrola bez číslice $3^h$
ve všech 12 sadách dává minimum $\le n+1$, takže tato číslice je nutná. Běh trvá pod 0,1 s. Hodnoty jsou
`COMPUTATIONALLY VERIFIED` (jedna implementace). Skutečným důkazem je Lean.

## Lean

Soubor `lean/IntegerComplexity/Atlas2/Quadratic.lean`, bez `sorry`, bez `native_decide`, bez nových axiomů. `lake build` (40 jobů)
prošel. `lake env lean scripts/CheckAxioms.lean`: všechny nové věty (`F_gen_lower`, `qTail_spec`, `no_pow`, `wrap_cond`,
`quad_lower`, `wrap_upper`, `K_of_columns`, `quad_family`, `not_linear`, `not_H0008`) závisí jen na
`[propext, Classical.choice, Quot.sound]` (`qTail_spec` jen na `[propext, Quot.sound]`). Opírá se o dřívější formální moduly:
`Factors.seed`/`Family.seed_explicit` (okraj ze separace), `Affine.trajectory` (kvalitativní afinní rekurence), `Path`,
`Stable.attains`/`first`, `Digits.blocks`/`sa`/`sp`, `MuBound.s_eq_one`.

## Jak reprodukovat

```
cd lean && lake build && lake env lean scripts/CheckAxioms.lean | grep -E "quad_family|not_linear|not_H0008"
python3 research/atlas2/T0044-quadratic-K/check_wrap.py
```
Kód: větev `research/loop`, commit s tímto README. Prostředí: 4vláknový Xeon 2,1 GHz, 15 GB RAM, Python 3.13, Lean 4.35.0.

## Co ověřeno a co ne

- Ověřeno: Věta 1 a Důsledek 2 strojově (Lean), lemma Tvrzení 3 ručně (elementární), krok (B) i hrubou silou na malých
  parametrech.
- Neověřeno: obecná verze hranice schématu (rozbor, `CONJECTURE`-úroveň). Superpolynomiální dolní mez zůstává otevřená
  (podmíněně H-0014). Explicitní práh pro $k$ jsme nevypisovali.

## Návrh dalšího kroku

**Hlavy jako součiny seedů (heuristika, ne tvrzení).** Ocas $c_0=2R(q_1q_2;n)$, kde $R(m;L)=\sum_{i<m}3^{iL}$, se dá rozložit jako
$c_0=2R(q_1;n)\cdot R(q_2;q_1n)$. Ciferné součty činitelů jsou $2q_1$ a $q_2$, kdežto $s(c_0)=2q_1q_2$. S hlavou
$a=(3^{\ell_1}+c_1)(3^{\ell_2}+c_2)$, $\ell_2\gg\ell_1\gg$ vše ostatní, by obal stál stejně, ale defekt hlavy by byl jen
$\approx2q_1+q_2$. Pro $2q_1=q_2=n=t$ to dává $K\approx t^3/2$ při $\delta_{st}\approx3t$, tedy kubicky. S $r$ činiteli
$K\approx(\delta_{st}/(r+1))^{r+1}/2$, a pro $t\approx e$ až $K\approx e^{\delta_{st}/e}\approx2^{0{,}53\delta_{st}}$. To by byla
nepodmíněná exponenciální dolní mez, srovnatelná s podmíněnou H-0014. Chybí dvě věci:
(i) víceúrovňová separace: jediné levné rozklady $a$ jsou součiny podmnožin činitelů, krok přes `sep_mul` na úrovni $\ell_r$
s hlavou $a_{r-1}$ a offsetem $c_ra_{r-1}$;
(ii) dolní mez pro víceúrovňová odloupnutí $x=T_0+3^{v_1}d(T_1+3^{v_2}f\,y)$, analog kroku (B).
Navrhuji to jako samostatný úkol, nejdřív případ $r=2$ v Leanu.
