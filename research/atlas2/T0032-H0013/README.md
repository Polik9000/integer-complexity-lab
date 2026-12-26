# T0032 · H-0013 pro členy s mezerou: co je dosažitelné a kde přesně je překážka

Zadání `…/loop/tasks/T0032.md` (recenzent, původně T0030). Navazuje na T0025 (Věta 2, (L1\*), H-0013), T0028 (jednostranné
Lemma 1) a T0030. Značení jako tam: člen rodiny $a=3^\ell+\sum_{i<r}3^{\ell_i}+11$, $b=(a+1)/3$, $N=a3^k+b$, mezery
$\ell_{i+1}-\ell_i\ge G$, $e=\delta(2)$.

## Verdikt

**Aktualizace po T0056 (R-0397).** H-0013 je `REFUTED`. Pro $a=38,k=5$ je $C(9247)=28<29$.
H-0015 omezená na $\ell\ge7$ i existence jiného vhodného prahu jsou otevřené. Následuje původní stav průzkumu.

**Outcome B.** H-0013 ani (L1\*) s lineárním prahem jsme nedokázali. Výsledky:
1. **Věta 1:** k řádovému skoku stačí i *polynomiální* práh. Práh stupně $d$ dává $\#U(X)\ge\exp(c(\log X)^{1/d})$. Exponenciální
   práh (jediný, který umíme dokázat) dává jen $\exp(O((\ln\ln X)^2))$.
2. **Tvrzení 2:** žádný důkaz nestability přes *absolutní* (explicitní) dolní meze složitosti nedá $\exp((\log X)^c)$
   nestabilních čísel bez explicitních čísel s dokázaným defektem $\ge c'(\log n)^{c/2}$. To je daleko za vším známým. (L1\*)
   srovnává s neznámým $C(a)$ a Tvrzení 2 ji nijak neomezuje.
3. **Tvrzení 3:** pro $r=1$ a pro každé pevné $r$ se širokou horní mezerou platí (L1\*) od $k\ge4\ell+C_r$ (z T0028). Konstanta
   $C_r$ je ale exponenciální v $r$, a proto to k Větě 1 nestačí.
4. **§4:** popis zbývající překážky (mostění nulového úseku číslic přenosovými řetězci) a proč ji současné nástroje nepřekonají.

## Věta 1 (polynomiální práh stačí; `PROVEN` za předpokladu)

Nechť $P(\ell,r)\ge1$ je celočíselné (jinak bereme $\lceil P\rceil$), neklesající v $\ell$, a $\ell+P(\ell,r)\le A(\ell+r)^d$ ($A,d\ge1$).
Předpokládejme (L1\*)$_P$: pro každý člen s mezerami $\ge G$ a $k=P(\ell,r)$ platí $C(a3^k+b)\ge3k+C(a)+3$. Pak pro každé
$0<\theta\le1/2$
$$\#U(X)\ \ge\ \exp\Bigl(\bigl(H(\theta)-o(1)\bigr)\Bigl(\frac{\log_3X}{A(G+\theta)^d}\Bigr)^{1/d}\Bigr).$$
Pro $d=1$ jde o $X^{c}$ (T0025 Věta 2 má pro lineární $P$ přesnější jmenovatel $(1+c_0)G+c_1\theta$), pro $d\ge2$ o
$\exp(c(\log X)^{1/d})$. To je pro každé $d$ řádově víc než
$\exp(O((\ln\ln X)^2))$.

*Důkaz.* Doslova Věta 2 z T0025 s jinou volbou $k$:
- Zvolme $m$ a $r=\lfloor\theta m\rfloor$ různých $t_i\in[0,m)$, $\ell_i=3+Gt_i$ (největší je $\ell\le3+Gm$), a $k=P(\ell,r)$. Pak
  $\ell+k\le A(Gm+\theta m+3)^d$.
- Podle (L1\*)$_P$ a Lemmatu 1 z T0025 je $N\in U$ a $N<3^{\ell+k+1}$. Volba $m=(1-o(1))(\log_3X/A)^{1/d}/(G+\theta)$ dává $N\le X$.
- *Různost:* $3^\ell\le a<2\cdot3^\ell$ a $b<3^\ell$, tedy $3^{\ell+k}\le N<3^{\ell+k+1}$ a $\lfloor\log_3N\rfloor=\ell+k$. To je při pevném $r$
  ostře rostoucí v $\ell$, takže $N$ určuje $\ell$ a $k$. Pak $b=(N+3^k)/(3^{k+1}+1)$ a jedničky $b$ určují $\{\ell_i\}$ (jako v T0025).
  (Opraveno po oponentuře P: dřívější verze vynechala $\ell$ v odhadu velikosti, což pro $d=1$ nebylo správně, a zdůvodnění
  $\lfloor\log_3N\rfloor$ bylo nepřesné.)
- *Počet:* $\binom{m}{r}\ge e^{mH(\theta)-O(\log m)}$. ∎

*Srovnání.*
- Věta A (R-0308), použitá jako v T0028, dává (L1\*) od $k\ge\kappa(\delta(a)+2,a,b)=O(\Phi(r+5))+O(\ell)$; převažuje člen
  $V(\Lambda+1)$. Práh je tedy exponenciální v $r$. Navíc potřebuje $F(a,b)\ge C(a)+3$, což pro malou horní mezeru nevíme.
  Výpočet z T0028 (Věta 4) pak dává jen $\exp((0{,}1546-\varepsilon)(\ln\ln X)^2)$.
- Pro exponenciální práh $2^{cr}\ell$ je optimum $r\approx\ln\ln X/(2c\ln2)$, tedy $\exp(\Theta((\ln\ln X)^2))$. Na tom nic nezmění
  ani báze 2 (viz T0031).
- Řád $\#U(X)$ tedy přesně odpovídá tomu, jak práh (L1\*) roste s $r$: polynomiálně, nebo exponenciálně.

## Tvrzení 2 (bariéra pro absolutní certifikáty; `PROVEN`)

Nechť $A$ je množina nestabilních čísel a ke každému $n\in A$ máme dokázanou dolní mez $C(n)\ge v_n$ s *explicitním* číslem
$v_n$ a výraz pro $3^{j_n}n$ o $u_n<v_n+3j_n$ jedničkách, tedy certifikát nestability. Pokud
$$\#(A\cap[1,X])\ >\ (V(s)+1)\Bigl(\frac se+1\Bigr)\bigl(8\cdot3^{s/3}\bigr)^{s/e}\bigl(V(s)+\log_3X+1\bigr)^{s/e+1},$$
existuje $n\in A$, $n\le X$, s $v_n-3\log_3n>s$, tedy s dokázaným defektem větším než $s$.

*Důkaz.* $v_n>u_n-3j_n\ge L_{j_n}(n)\ge C_*(n)$, tedy $v_n-3\log_3n>\delta_{st}(n)$. Pro $n\in A$ s $\delta_{st}(n)\le s$ je $m=3^{K(n)}n$ číslo
s $\delta(m)\le s$ a $1\le K(n)\le V(s)$ (Lemma 2.2′ v T0003 pro $n\ne1$; pro $n=1$ je $K=1$). Proto $m\le3^{V(s)}X$
(je-li $V(s)=0$, je $A\cap[1,X]\subseteq\{1\}$ a tvrzení je triviální). Takových $m$ je nejvýš
$(s/e+1)(8\cdot3^{s/3})^{s/e}(V(s)+\log_3X+1)^{s/e+1}$ (R-0319). Každé $m$ má nejvýš $V(s)+1$ vzorů $n=m/3^{K}$ s $K\ge1$, včetně
případného $n=1$. ∎ (Případ $n=1$ doplněn po oponentuře P.)

*Kvantitativně.* Logaritmus pravé strany je $\le(\ln2/e^2+\ln3/(3e)+o(1))s^2\approx63{,}7s^2$, pokud $V(s)\ge\log_3X$. Certifikovaná
množina velikosti $\exp((\ln X)^c)$ proto obsahuje $n\le X$ s dokázaným $\delta(n)\ge(0{,}125-o(1))(\ln X)^{c/2}$. Pro $X^c$ je to
$(0{,}125-o(1))\sqrt{c\ln X}$. Explicitní čísla s dokázaným defektem řádu $(\log n)^\varepsilon$ v přečtených zdrojích nenacházíme:
- separační a jednostranné certifikáty dosahují $e\log_2\log_3n$ (R-0315, T0028);
- pro $2^k$ dává efektivní růst jen $\log\log k$ (T0031).

*Co z toho plyne (opraveno po oponentuře P).* Důkaz explicitnost $v_n$ nepoužívá, platí tedy i pro $v_N=3k+C(a)+3$. Pro rodinu
z (L1\*) ale vynutí jen to, že některé členy mají $\delta(a)\gtrsim0{,}125\sqrt{\ln\#\text{rodiny}}$, a to platí automaticky (T0008
Věta 1). Tvrzení 2 tedy (L1\*) nijak neomezuje. Omezuje jen důkazy, které dolní mez $v_n$ znají explicitně: ty by musely
explicitně dokázat defekt řádu $(\ln X)^{c/2}$. Cesta přes (L1\*) se vyhýbá tomu, aby $C(a)$ musela znát. Strop jednostranné
metody (Tvrzení 6 v T0028) pochází z exponenciálního prahu Věty A, ne z této bariéry.

## Tvrzení 3 (pevné $r$; `PROVEN` za předpokladů R-0317)

Pro $r=1$ ($a=3^\ell+11$) a $\ell\ge\ell^*$ (absolutní konstanta z Lemmatu C(ii) T0003) platí (L1\*) pro každé
$k\ge\kappa(5,a,b)$, kde $\kappa(5,a,b)\le4\ell+2M(5)+V(6)+8$. Obecně pro pevné $r$ a $\ell\ge A_r+5\ell_{r-1}$ (T0028 Věta 3) platí (L1\*)
pro $k\ge3\Phi(r+5)+4\ell+7$.

Jde o případ $r=1$ Věty 3 z T0028, nic nového; uvádíme ho kvůli zadání. *Důkaz.* Věta 3 z T0028 dává stabilní $a$ s $\gamma(a)\ge3$ a $s(b)=r+2\ge3$. Lemma 4 z T0030 dává
$F(a,b)\ge C(a)+3$ a Lemma 1 z T0028 (spor s Větou A pro $\Lambda=\delta(a)+2<r+4$) dává (L1\*). Pro $r=1$ je
$\Lambda<5$ a stabilita a rezerva $a=3^\ell+11$ potřebují jen $\ell\ge\kappa_B(1,11)$ a $\ell>2(M(5)+2)+\log_312$. ∎

Pro členy s *malou* mezerou ($\ell-\ell_{r-1}=G$) chybí i stabilita $a$: Lemma C(ii) potřebuje $\ell\gtrsim5\ell_{r-1}$. Pro $r=2$ by
ji snad šlo dokázat pokrytím $S_{43}$ ($\delta(a)\approx4<4{,}61$, jako v T0024; náčrt, nezkoušeno). Pro $r\ge3$ je $\delta(a)>4{,}61$. To ale k Větě 1 nevede,
protože tam je potřeba stejnoměrnost v $r$.

## 4. Kde přesně je překážka (rozbor, náčrt; nic z tohoto oddílu není dokázané tvrzení)

Nulový úsek. $N=a3^k+b$ má trojkové číslice jen v $[0,\ell)$ (číslo $b$) a v $[k,k+\ell]$ (číslo $a$). Úsek $(\ell,k)$ délky
$W=k-\ell$ je nulový. Levný výraz pro $N$ odpovídá nízkodefektnímu polynomu $f$ s nejvýš $\lfloor\delta(N)\rfloor+1$ proměnnými
a kladnými koeficienty (Altman TCS 2016 Thm 4.9; Altman 2015 Thm 4.10), vyčíslenému v bodě $3^{n_1},\dots,3^{n_d}$. Heuristicky
jsou dvě možnosti:
- **(S) Oddělení:** monomy pod úsekem dají přesně $b$. Pak by z výrazu měla plynout cesta v kalkulu $F(a,b)$ a cena
  $\ge3k+F(a,b)$, jako v Prop. 3.2 rukopisu a ve Větě A. Pro polynomiální zápis jsme to nedokazovali.
- **(M) Mostění:** nějaký monom leží uvnitř úseku. Protože $N$ má v úseku nuly, musí se monomy od něj nahoru řetězit s kroky
  omezenými logaritmem hmoty koeficientů, aby přenosy úsek vynulovaly (podobně jako argument s mezerami v T0024). Potřeba je
  řádově $W/\sigma'$ monomů, tedy řádově $\log_2(W/\sigma')$ proměnných. Pro pokrývací polynomy chybí explicitní $\sigma'$.

Řetězce existují levně: $(3^x-1)\prod_{i<q}(3^{2^ix}+1)+1=3^{2^qx}$ přemostí šířku $2^qx$ za zhruba $q+\log_2x$ jednotek defektu navíc
(pro $x=1$ je to tvar z R-0324 a R-0329). (Opraveno po oponentuře P: dřívější vzorec $2\prod(\dots)+1$ platí jen pro $x=1$.)
Rozpočet defektu pro $N$ je $\delta(a)+2\approx r+4$, takže mostění by dovolilo šířku exponenciální v $r$. Odtud exponenciální práh.
Lineární práh (H-0013) by vyžadoval *relativní* účtování: proměnné, které „platí“ za číslice $a$, nesmějí zároveň stavět
řetězec, a řetězec stojí víc než marži 2.

Data (`OBSERVATION`, T0025): známá porušení (L1\*) mají $k\le\ell+\ell_{r-1}-1$ a malou horní mezeru. Mechanismus „křížícího“
činitele $3^{\ell_1}+1$ je ověřený jen pro $r=2$, $\ell=\ell_1+2$, $k=2\ell_1-1$ (T0025). Porušení nad prahem H-0013 jsme
nenašli. Rozbor konkrétních pokusů o ně ale nemáme zaznamenaný, proto z něj nic nevyvozujeme. (Dřívější věta „zkusili jsme… ve
všech případech“ odstraněna po oponentuře P.)

**Co by stačilo (přesná formulace cíle).** Přenosové lemma: existují $c_0,c_1$ s touto vlastností. Je-li $k\ge c_0\ell+c_1r$ a výraz pro
$N$ má nejvýš $3k+C(a)+2$ jedniček, pak z něj lze sestavit výraz pro $a$ s méně než $C(a)$ jedničkami, nebo výraz pro $a3^k+b$
typu (S). Polynomiální varianta ($k\ge(\ell+r)^{c}$) by podle Věty 1 stačila na $\exp((\log X)^{1/c})$. Současné nástroje dávají
jen exponenciální práh (Věta A; s váhovou mezí z T0031 s bází 2), protože neumějí rozlišit, které proměnné patří $a$.

## Oponentura P (independent-context AI check, same model)

`red-team/`: Věta 1 správná pro $d>1$, pro $d=1$ bylo potřeba opravit předpoklad (opraveno). Tvrzení 2 správné (doplněn případ
$n=1$, opraveno zdůvodnění, proč neomezuje (L1\*)). Tvrzení 3 správné (je to případ Věty 3 z T0028). V §4 opraven vzorec pro
řetězec a odstraněna nepodložená tvrzení; oddíl je teď označen jako rozbor.

## Co ověřeno a co ne

Věta 1 a Tvrzení 2 jsou krátké důkazy z T0025, R-0319 a Lemmatu 2.2′, prověřené oponenturou P. Tvrzení 3 je důsledek T0028
a T0030. §4 je rozbor bez dokázaných tvrzení.
