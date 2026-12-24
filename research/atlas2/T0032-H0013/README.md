# T0032 · H-0013 pro členy s mezerou: co je dosažitelné a kde přesně je překážka

Zadání `…/loop/tasks/T0032.md` (recenzent, původně T0030). Navazuje na T0025 (Věta 2, (L1\*), H-0013), T0028 (jednostranné
Lemma 1) a T0030. Značení jako tam: člen rodiny $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$, $b=(a+1)/3$, $N=a3^k+b$, mezery
$\ell_{i+1}-\ell_i\ge G$, $e=\delta(2)$.

## Verdikt

**Outcome B.** H-0013 ani (L1\*) s lineárním prahem jsme nedokázali. Výsledky:
1. **Věta 1:** k řádovému skoku stačí i *polynomiální* práh. Práh stupně $d$ dává $\#U(X)\ge\exp(c(\log X)^{1/d})$. Exponenciální
   práh (jediný, který umíme dokázat) dává jen $\exp(O((\ln\ln X)^2))$.
2. **Tvrzení 2:** žádný důkaz nestability přes *absolutní* dolní meze složitosti nedá $\exp((\log X)^c)$ nestabilních čísel bez
   explicitních čísel s dokázaným defektem $\ge c'(\log n)^{c/2}$. To je daleko za vším známým. Cesta přes (L1\*) je *relativní*
   (srovnává s neznámým $C(a)$) a tuto bariéru obchází. Důkaz H-0013 proto musí být „přenosový“.
3. **Tvrzení 3:** pro $r=1$ a pro každé pevné $r$ se širokou horní mezerou platí (L1\*) od $k\ge4\ell+C_r$ (z T0028). Konstanta
   $C_r$ je ale exponenciální v $r$, a proto to k Větě 1 nestačí.
4. **§4:** popis zbývající překážky (mostění nulového úseku číslic přenosovými řetězci) a proč ji současné nástroje nepřekonají.

## Věta 1 (polynomiální práh stačí; `PROVEN` za předpokladu)

Nechť $P(\ell,r)$ je neklesající v $\ell$, $P(\ell,r)>\ell$ a $P(\ell,r)\le A(\ell+r)^d$ ($A,d\ge1$). Předpokládejme
(L1\*)$_P$: pro každý člen s mezerami $\ge G$ a $k=P(\ell,r)$ platí $C(a3^k+b)\ge3k+C(a)+3$. Pak pro každé $0<\theta\le1/2$
$$\#U(X)\ \ge\ \exp\Bigl(\bigl(H(\theta)-o(1)\bigr)\Bigl(\frac{\log_3X}{A(G+\theta)^d}\Bigr)^{1/d}\Bigr).$$
Pro $d=1$ jde o $X^{c}$ (T0025 Věta 2), pro $d\ge2$ o $\exp(c(\log X)^{1/d})$. To je pro každé $d$ řádově víc než
$\exp(O((\ln\ln X)^2))$.

*Důkaz.* Doslova Věta 2 z T0025 s jinou volbou $k$:
- Zvolme $m$ a $r=\lfloor\theta m\rfloor$ různých $t_i\in[0,m)$, $\ell_i=3+Gt_i$ (největší je $\ell\le3+Gm$), a $k=P(\ell,r)\le A(Gm+\theta m+3)^d$.
- Podle (L1\*)$_P$ a Lemmatu 1 z T0025 je $N\in U$ a $N<3^{\ell+k+1}$. Volba $m=\lfloor(\log_3X/A)^{1/d}/(G+\theta)\rfloor-O(1)$ dává $N\le X$.
- *Různost:* $b<3^\ell<3^k$, tedy $\lfloor\log_3N\rfloor=\ell+k$. To je při pevném $r$ ostře rostoucí v $\ell$, takže $N$ určuje $\ell$,
  pak $k$ a $b=N\bmod3^k$. Jedničky $b$ určují $\{\ell_i\}$ (jako v T0025).
- *Počet:* $\binom{m}{r}\ge e^{mH(\theta)-O(\log m)}$. ∎

*Srovnání.*
- Věta A (R-0308), použitá jako v T0028, dává (L1\*) od $k\ge2M(\delta(a)+2)+O(\ell)$, tedy s prahem $2^{(r+4)/e}$,
  exponenciálním v $r$. Výpočet z T0028 (Věta 4) pak dává jen $\exp(0{,}155(\ln\ln X)^2)$.
- Pro exponenciální práh $2^{cr}\ell$ je optimum $r\approx\ln\ln X/(2c\ln2)$, tedy $\exp(\Theta((\ln\ln X)^2))$. Na tom nic nezmění
  ani báze 2 (viz T0031).
- Řád $\#U(X)$ tedy přesně odpovídá tomu, jak práh (L1\*) roste s $r$: polynomiálně, nebo exponenciálně.

## Tvrzení 2 (bariéra pro absolutní certifikáty; `PROVEN`)

Nechť $A$ je množina nestabilních čísel a ke každému $n\in A$ máme dokázanou dolní mez $C(n)\ge v_n$ s *explicitním* číslem
$v_n$ a výraz pro $3^{j_n}n$ o $u_n<v_n+3j_n$ jedničkách, tedy certifikát nestability. Pokud
$$\#(A\cap[1,X])\ >\ (V(s)+1)\Bigl(\frac se+1\Bigr)\bigl(8\cdot3^{s/3}\bigr)^{s/e}\bigl(V(s)+\log_3X+1\bigr)^{s/e+1},$$
existuje $n\in A$, $n\le X$, s $v_n-3\log_3n>s$, tedy s dokázaným defektem větším než $s$.

*Důkaz.* $v_n>u_n-3j_n\ge L_{j_n}(n)\ge C_*(n)$, tedy $v_n-3\log_3n>\delta_{st}(n)$. Pro $n\in A$ s $\delta_{st}(n)\le s$ je $m=3^{K(n)}n$ číslo
s $\delta(m)\le s$ a $K(n)\le V(s)$ (Lemma 2.2′ v T0003; $1\notin A$ lze předpokládat). Proto $m\le3^{V(s)}X$. Takových $m$ je nejvýš
$(s/e+1)(8\cdot3^{s/3})^{s/e}(V(s)+\log_3X+1)^{s/e+1}$ (R-0319). Každé $m$ má nejvýš $V(s)+1$ vzorů $n=m/3^{K}$. ∎

*Kvantitativně.* Logaritmus pravé strany je $\le(\ln2/e^2+\ln3/(3e)+o(1))s^2\approx63{,}7s^2$, pokud $V(s)\ge\log_3X$. Certifikovaná
množina velikosti $\exp((\ln X)^c)$ proto obsahuje $n\le X$ s dokázaným $\delta(n)\ge(0{,}125-o(1))(\ln X)^{c/2}$. Pro $X^c$ je to
$(0{,}125-o(1))\sqrt{c\ln X}$. Explicitní čísla s dokázaným defektem řádu $(\log n)^\varepsilon$ v přečtených zdrojích nenacházíme:
- separační a jednostranné certifikáty dosahují $e\log_2\log_3n$ (R-0315, T0028);
- pro $2^k$ dává efektivní růst jen $\log\log k$ (T0031).

*Co z toho plyne.* (L1\*) tvrdí $C(N)\ge3k+C(a)+3$ s *neznámým* $C(a)$, takže explicitní $v_N$ nedává. Tvrzení 2 ji tedy
nevylučuje. Ukazuje ale, že důkaz H-0013 musí být relativní: z levného výrazu pro $N$ musí vyrobit levný výraz pro $a$, ne
spočítat $C(N)$. Stejně relativní je Lemma 1 z T0028. Jeho strop (Tvrzení 6 v T0028) však pochází z exponenciálního prahu
Věty A, ne z této bariéry.

## Tvrzení 3 (pevné $r$; `PROVEN` za předpokladů R-0317)

Pro $r=1$ ($a=3^\ell+11$) a $\ell\ge\ell^*$ (absolutní konstanta z Lemmatu C(ii) T0003) platí (L1\*) pro každé
$k\ge\kappa(5,a,b)$, kde $\kappa(5,a,b)\le4\ell+2M(5)+V(6)+8$. Obecně pro pevné $r$ a $\ell\ge A_r+5\ell_{r-1}$ (T0028 Věta 3) platí (L1\*)
pro $k\ge3\Phi(r+5)+4\ell+7$.

*Důkaz.* Věta 3 z T0028 dává stabilní $a$ s $\gamma(a)\ge3$ a $s(b)=r+2\ge3$. Lemma 4 z T0030 dává
$F(a,b)\ge C(a)+3$ a Lemma 1 z T0028 (spor s Větou A pro $\Lambda=\delta(a)+2<r+4$) dává (L1\*). Pro $r=1$ je
$\Lambda<5$ a stabilita a rezerva $a=3^\ell+11$ potřebují jen $\ell\ge\kappa_B(1,11)$ a $\ell>2(M(5)+2)+\log_312$. ∎

Pro členy s *malou* mezerou ($\ell-\ell_{r-1}=G$) chybí i stabilita $a$: Lemma C(ii) potřebuje $\ell\gtrsim5\ell_{r-1}$. Pro $r=2$ by
ji šlo dokázat pokrytím $S_{43}$ ($\delta(a)\approx4<4{,}61$, jako v T0024). Pro $r\ge3$ je $\delta(a)>4{,}61$. To ale k Větě 1 nevede,
protože tam je potřeba stejnoměrnost v $r$.

## 4. Kde přesně je překážka

Nulový úsek. $N=a3^k+b$ má trojkové číslice jen v $[0,\ell)$ (číslo $b$) a v $[k,k+\ell]$ (číslo $a$). Úsek $(\ell,k)$ délky
$W=k-\ell$ je nulový. Levný výraz pro $N$ odpovídá nízkodefektnímu polynomu $f$ ($d\le\delta(N)$ proměnných, kladné koeficienty,
Altman TCS 2016 Thm 4.9) v bodě $3^{n_1},\dots,3^{n_d}$. Pro takový zápis jsou jen dvě možnosti:
- **(S) Oddělení:** monomy pod úsekem dají přesně $b$. Pak z výrazu plyne cesta v kalkulu $F(a,b)$ a cena je
  $\ge3k+F(a,b)\ge3k+C_*(a)+\min(s(b),\gamma(a))$. To je argument rukopisu (Prop. 3.2) a Věty A.
- **(M) Mostění:** nějaký monom leží uvnitř úseku. Protože $N$ má v úseku nuly, musí se monomy od něj nahoru řetězit s kroky
  nejvýš $\sigma'\approx\log_3(\text{hmota koeficientů})$, aby přenosy úsek vynulovaly (stejný argument jako u mezer v §3 T0024).
  Potřeba je aspoň $W/\sigma'$ monomů, tedy aspoň $\log_2(W/\sigma')$ proměnných.

Řetězce existují levně: $2\prod_{i<q}(3^{2^ix}+1)+1=3^{2^qx}$ přemostí šířku $2^qx$ za $q$ jednotek defektu navíc (R-0324,
R-0329). Rozpočet defektu pro $N$ je ale $\delta(a)+2\approx r+4$, takže mostění dovoluje šířku až $\sigma'2^{r+4}$. Odtud
exponenciální práh. Lineární práh (H-0013) by vyžadoval *relativní* účtování: proměnné, které „platí“ za číslice $a$, nesmějí
zároveň stavět řetězec, a řetězec stojí víc než marži 2. Data tomu odpovídají: všechna porušení (L1\*) (R-0347) jsou „křížící“
činitele $3^{\ell_i}+1$ s $k\approx\ell+\ell_i$. Krátký řetězec se tam sdílí s číslicemi $a$. Zkusili jsme sestrojit porušení
s $k\gg\ell+\ell_{r-1}$ přes rozklad $N-1=3\,W\,Q$ s cyklotomickými a zdvojovacími činiteli $W$. Ve všech případech buď
podíl $Q$ stojí aspoň délku řetězce, nebo musí $a-1$ dělit číslo velikosti $3^{k-x}$, což vynucuje $k\lesssim\ell+x$. Porušení
nad prahem H-0013 jsme tak nenašli. Jde o heuristiku, ne o důkaz.

**Co by stačilo (přesná formulace cíle).** Přenosové lemma: existují $c_0,c_1$ s touto vlastností. Je-li $k\ge c_0\ell+c_1r$ a výraz pro
$N$ má nejvýš $3k+C(a)+2$ jedniček, pak z něj lze sestavit výraz pro $a$ s méně než $C(a)$ jedničkami, nebo výraz pro $a3^k+b$
typu (S). Polynomiální varianta ($k\ge(\ell+r)^{c}$) by podle Věty 1 stačila na $\exp((\log X)^{1/c})$. Současné nástroje (Věta A,
váhy číslic, pokrytí do 4,61) dávají jen exponenciální práh, protože neumějí rozlišit, které proměnné patří $a$.

## Co ověřeno a co ne

Věta 1 a Tvrzení 2 jsou krátké důkazy z T0025, R-0319 a Lemmatu 2.2′. Tvrzení 3 je důsledek T0028 a T0030. §4 je rozbor,
jen lemma o řetězcích je dokázané (jde o standardní argument s mezerami). Odhad „rozpočet defektu ⇒ šířka $\sigma'2^{r+4}$“ je
náčrt (`CONJECTURE`-úroveň přesnosti), protože pro pokrývací polynomy chybí explicitní mez $\sigma'$ (konstanty v Altmanově
zkrácení nejsou explicitní).
