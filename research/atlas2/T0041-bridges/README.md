# T0041 — Dlouhé mosty (B): přesná překážka

Úkol `…/loop/tasks/T0041.md` (recenzent, priorita high). Navazuje na T0036 (alternativa (B)), T0037 (Lemma 3 a §4), T0039
(Věta 1 a Věta 5, `l1star_count_sub`) a T0040 (rodina $a_m$). Předregistrace testů: `PREREG.md` (T41 a T41b, obě zapsané
a commitnuté před spuštěním).

## Proč by úspěch byl kvalitativně nový

Číslo $N=a\cdot3^k+b$ má v trojkovém zápisu nahoře číslice $a$, dole číslice $b$ a mezi nimi dlouhý úsek nul. Nejlevnější
zápis takového čísla z jedniček se obvykle chová „poctivě“: postaví zvlášť $a$, vynásobí ho trojkami a přidá $b$. Kdyby se
dalo dokázat, že se to tak chová *vždy* už od délky nulového úseku lineární v $\ell$ ($\ell$ je délka $a$), plynulo by z dřívějších
úkolů, že nestabilních čísel do $X$ je aspoň $X^c$. To je mocninný počet; zatím umíme jen $\exp(c(\ln\ln X)^2)$.

Překážkou jsou „mosty“ (alternativa (B) z T0036): zápis, který nulový úsek nepostaví násobením trojkami, ale přes něj
„přemostí“ přenosy, například přes blok samých dvojek nebo přes součin, ve kterém žádný činitel nulový úsek nemá. Úkolem bylo
mosty vyloučit, nebo přesně říct, co k tomu chybí.

## Verdikt

**Outcome C: přesná překážka.** K ní tři dokázané kroky a podmíněná věta, která by dala $X^c$.

1. **Lemma 2 (krok 1, součiny; `PROVEN`, elementární):** v součinu $Z=u\cdot y$ ($3\nmid u$, $u\le3^W$) se nulový úsek délky
   $W$ buď celý zdědí do $y$ (právě když $u$ dělí hlavu), nebo $s(u)\,s(y)\ge2W-2\lceil\log_3u\rceil$. Případ součinů zůstal
   v T0037 otevřený.
2. **Věta 4 (cestová věta; `PROVEN`):** v optimálním výrazu pro $N$ vede od kořene cesta, po které se úsek dědí. Buď dojde
   až dolů, a pak $C(N)\ge3k+F(a,b)$ (důkaz přímo sestaví certifikát `Path` z Leanu), nebo skončí v jediném *konverzním uzlu*
   tvaru (S) „hlava $\cdot3^K-c$“ nebo (P) „součin, který nedědí“. Defekty bočních větví se na cestě sčítají.
3. **Důsledek 5 (`PROVEN` relativně k Větě W, R-0356):** z Věty 4 plyne exponenciální práh
   $k\ge3\ell+4+2^{\delta(N)+O(\log(\delta(N)+2))}$ pro dolní mez $C(N)\ge3k+F(a,b)$. Práh má stejný tvar jako R-0358, který dává
   i rovnost. Oproti R-0358 se liší jen důkaz (cesty ve výrazu místo pokrytí), ne práh.
4. **Věta 6 a Důsledek 7 (podmíněné; `PROVEN` za předpokladů):** platí-li v konverzním uzlu *relativní aditivita* (RA) a (RP)
   (defekt uzlu $\ge\delta_{st}(\text{hlava})+\log_2W-O(\log\log W)$), pak (L1\*) platí od *lineárního* prahu
   $k\ge5\ell+O(\delta(a))+2^{\Delta(a)+O(\log(\Delta(a)+2))}$. Pro prvočíselné $a$ stačí aditivita v jediné hlavě $H=a$. S omezenou nestabilitou
   na polynomiálním podílu blokové rodiny to přes `l1star_count_sub` (stupeň $d=1$) dává $\#U(X)\ge X^c$.
5. **Přesná překážka:** pro (L1\*) v jednotlivém bodě chybí jen (RA) a (RP). Pro $X^c$ je navíc potřeba polynomiální podíl
   členů rodiny s omezeným $\Delta(a)\le\mu(a)+\gamma(a)-2$; i to je otevřené.
   - Pro hlavy s omezeným $\delta_{st}$ (RA) plyne z Věty W.
   - Pro husté hlavy (RA) neplatí: rodina $a_m$ z T0040 ji vyvrací pro každé $\kappa$.
   - Otázka je tedy přesně tato: platí aditivita „defekt řídké hlavy + $\log_2$ délky bloku“ pro hlavy s velkým $\delta_{st}$?
6. **Data:**
   - Předregistrované testy aditivitu nepotvrdily. T41: (P1) platí, (P2) neplatí. T41b: (Q1) platí, (Q2), (Q2′) a (Q3)
     neplatí. Podle předregistrace jsou porušení (Q2)/(Q2′) známkou sdílení, tedy svědčí proti aditivitě.
   - Porušení mají malé $W\in\{1,2,3,4\}$ a dlouhé hlavy. Vysvětlení nadhodnoceným $\delta_{st}^{obs}$ kontrola oponenta
     nepodporuje (viz Oponentura).
   - Data sahají jen do $W\le20$, kdežto Věta 6 potřebuje $W\ge2^{21}$. V režimu s vedlejší podmínkou ($W\ge\mathrm{len}_3H+\alpha+2$)
     minima pro řídké hlavy s $\delta_{st}^{obs}$ neklesají ($-0{,}91$, $-0{,}70$), ale data končí u $\delta_{st}^{obs}<3$. Pro
     husté hlavy $H<3^7$ minima se $\delta_{st}^{obs}$ klesají, což je vzor sdílení (průzkum, nepředregistrováno, `OBSERVATION`).
   - Procházka optimálních výrazů (`paths.py`): u 1 974 z 2 094 čísel se úsek dědí až dolů. Všech 120 konverzí má hlavu $H=1$
     (rodina hlav s číslicemi 1 a mezerami $\ge2$; mimo ni se konverze s vícecifernou hlavou vyskytují).

Mosty jsme bezpodmínečně nevyloučili. Bod 3 úkolu proto zapisujeme jako podmíněnou větu.

## Značení

- $C(n)=\|n\|$; $\delta(n)=C(n)-3\log_3n\ge0$ (Selfridge, `FORMALLY VERIFIED`, R-0008).
- $L_j(n)=C(3^jn)-3j$; $C_*(n)=\min_jL_j(n)$ (Lean `star`); $\delta_{st}(n)=C_*(n)-3\log_3n$; $\Delta(n)=C(n)-C_*(n)$.
- $s(n)$ je ciferný součet a $\mathrm{len}_3(n)$ počet trojkových číslic ($n<3^{\mathrm{len}_3n}$, $\mathrm{len}_3 0=0$).
- $F(a,b)=\min\{z:\mathrm{Path}\,a\,b\,z\}$ (Lean `Atlas/Affine.lean`). Gramatika: `stop` $(a,0,C_*(a))$; `plus` z $(a,y,z)$
  na $(a,x+y,C(x)+z)$; `times` z $(c,y,z)$, $y>0$, na $(uc,3^ruy,L_r(u)+z)$ pro $3\nmid u$, $3^ru>1$.
- $\psi(D)=1+2\log_2(D+2)+\log_2(14{,}5+2{,}53\log_2(D+2))$. Věta W (R-0356): $\log_2s(n)\le\delta(n)+\psi(\delta(n))$.
  Protože $s(3^jn)=s(n)$, platí i $\log_2s(n)\le\delta_{st}(n)+\psi(\delta_{st}(n))$.
- **Číslo s nulovým úsekem:** $Z=H3^\beta+L$, kde $H\ge1$, $0\le L<3^\alpha$, $\alpha<\beta$, $W=\beta-\alpha$. Číslice $Z$
  na pozicích $[\alpha,\beta)$ jsou nulové. $H$ je *hlava*, $L$ *ocas*.
- Optimální výraz je strom z jedniček, $+$ a $\times$, v němž je každý podvýraz optimální. Každý vnitřní uzel je *těsný*:
  $C(Z)=C(x)+C(y)$.

## Lemma 1 (součty; `PROVEN`, elementární; zobecňuje Lemma 3 z T0037)

Nechť $Z=H3^\beta+L$ je číslo s nulovým úsekem a $Z=x+y$, $1\le x<3^\beta$.
- (a) Je-li $x\le L$, je $y=H3^\beta+(L-x)$: úsek $[\alpha,\beta)$ se zdědí.
- (b) Je-li $x>L$, položme $c=x-L$. Pak $y=(H-1)3^\beta+(3^\beta-c)$ a $y$ má číslici 2 na každé pozici z $[\mathrm{len}_3(c-1),\beta)$.
  Proto $s(y)\ge2(\beta-\mathrm{len}_3(x))$.

*Důkaz.* (a) je zřejmé. V (b) je $1\le c\le x<3^\beta$ a $3^\beta-c=(3^\beta-1)-(c-1)$. Číslice $3^\beta-1$ jsou samé dvojky, takže
odečtení $c-1$ proběhne bez výpůjček a nad $\mathrm{len}_3(c-1)$ zůstanou dvojky. Číslo $(H-1)3^\beta$ zasahuje jen pozice $\ge\beta$. ∎

Lemma 3 z T0037 je případ $x<3^\alpha$. Nové je, že (b) platí i pro $x$ přesahující do úseku: blok dvojek je pak jen o
$\mathrm{len}_3(x)-\alpha$ kratší.

## Lemma 2 (součiny; `PROVEN`, elementární)

Nechť $Z=H3^\beta+L$ je číslo s nulovým úsekem, $Z=u\cdot y$, $2\le u\le3^W$, $3\nmid u$, a $h_0=H\bmod u$.
- (a) Je-li $h_0=0$, pak $u\mid L$ a $y=(H/u)3^\beta+L/u$: úsek $[\alpha,\beta)$ se zdědí do $y$.
- (b) Je-li $h_0\ne0$, označme $Y=\lfloor(y\bmod3^\beta)/3^\alpha\rfloor$ (číslice $y$ na $[\alpha,\beta)$). Pak pro nějaké $1\le e\le u-1$ platí
  $$u\cdot Y=(h_0-1)\,3^W+(3^W-e),\qquad\text{a tedy}\qquad s(u)\,s(y)\ \ge\ s(u)\,s(Y)\ \ge\ 2W-2\lceil\log_3u\rceil .$$

*Důkaz.*
- Pišme $H=gu+h_0$. Pak $uy=gu3^\beta+h_03^\beta+L$, tedy $y=g3^\beta+y'$ s $y'=(h_03^\beta+L)/u\in\mathbb Z_{\ge0}$.
- (a) Pro $h_0=0$ je $y'=L/u$ celé a $y'<3^\alpha$.
- (b) Pro $h_0\ge1$ je $y'\le((u-1)3^\beta+3^\alpha-1)/u<3^\beta$, takže $y'=y\bmod3^\beta$.
- Pišme $y'=Y3^\alpha+y_0$, $y_0<3^\alpha$. Pak $uY3^\alpha=h_03^\beta+L-uy_0$, tedy $uY=h_03^W-e$ s $e=(uy_0-L)/3^\alpha\in\mathbb Z$.
- Z $0\le uy_0<u3^\alpha$ a $0\le L<3^\alpha$ plyne $-1<e<u$, tj. $0\le e\le u-1$.
- Kdyby $e=0$, bylo by $u\mid h_03^W$, tedy $u\mid h_0$, spor s $1\le h_0<u$.
- Protože $e<u\le3^W$, je $uY=(h_0-1)3^W+(3^W-e)$ a obě části se nepřekrývají. Číslice $3^W-e=(3^W-1)-(e-1)$ jsou
  $2-(\text{číslice }e-1)$, takže $s(uY)\ge2W-s(e-1)\ge2W-2\lceil\log_3u\rceil$.
- Nakonec $s(uY)\le s(u)s(Y)$, protože $s(m+n)\le s(m)+s(n)$ a $s(3m)=s(m)$. ∎

*Poznámka.* Číslice $Y$ jsou prvních $W$ číslic trojkového rozvoje zlomku $h_0/u$, ryze periodického s periodou $\mathrm{ord}_u3$.
Most přes součin je tedy vždy periodický. Příklad: $3^{3m}+1=(3^m+1)(3^{2m}-3^m+1)$ má $h_0=1$ a druhý činitel nese blok $m$
dvojek. Malý příklad $4\cdot7=28=1001_3$ z T0037 je případ (b) pro krátké $W$.

*Činitel 3.* Je-li $x=3^ru$ a $L>0$, pak $3^r\mid L$, tedy $3^r\le L<3^\alpha$ a $r<\alpha$. Lemma 2 se použije na
$Z/3^r=H3^{\beta-r}+L/3^r$ s úsekem $[\alpha-r,\beta-r)$ téže délky $W$.

`lem2check.py` → `lem2check.txt` (200 000 náhodných pokusů, seed 5, z toho 78 370 platných, 12 445 v případě (a)) nenašel žádné porušení (a) ani (b).

## Lemma 3 (defekty na těsném kroku; `PROVEN`)

- Těsný součet $Z=x+y$, $x\le y$: $\delta(Z)=\delta(x)+\delta(y)+3\log_3\frac{xy}{x+y}$. Odtud $x\le2\cdot3^{\delta(Z)/3}$ a
  $\delta(Z)-\delta(y)=C(x)-3\log_3(1+x/y)>0$, je-li $x<0{,}44\,y$.
- Těsný součin $Z=xy$: $\delta(Z)=\delta(x)+\delta(y)$.
- Pro $x=3^ru$ a $c\ge1$: $\delta_{st}(uc)\le\delta(x)+\delta_{st}(c)$. Důkaz: $C(3^{j+r}uc)\le C(3^ru)+C(3^jc)$, takže
  $L_{j+r}(uc)\le(C(3^ru)-3r)+L_j(c)$. Minimalizuje se přes $j$ a odečte $3\log_3(uc)$. ∎

## Věta 4 (cestová věta; `PROVEN`)

Nechť $N=H3^\beta+L$ je číslo s nulovým úsekem, $D=\delta(N)$, $\lambda=\mathrm{len}_3(H)$, a nechť $W\ge\alpha+\lambda$ a $W>D/3+2$.
Nechť $E$ je libovolný optimální výraz pro $N$. Pak v $E$ existuje cesta $N=Z_0,Z_1,\dots,Z_m$ (každý uzel je potomkem
předchozího), $Z_i=H_i3^{\beta_i}+L_i$, kde $L_i<3^{\alpha_i}$, $\beta_i-\alpha_i=W$ a $H_{i+1}\mid H_i$. Každý krok je jednoho
ze dvou typů:
- (+) $Z_i=x_i+Z_{i+1}$ s $x_i\le L_i$ a $(H,\beta,L)$ se mění na $(H_i,\beta_i,L_i-x_i)$;
- (×) $Z_i=x_i\cdot Z_{i+1}$ s $x_i=3^ru\ge2$, $u\mid H_i$, $x_i\mid L_i$, $L_i>0$ a $(H,\beta,L)$ se mění na
  $(H_i/u,\beta_i-r,L_i/x_i)$.

Poslední uzel $Z_m$ je jednoho ze tří typů:
- (dno) $L_m=0$;
- (S) $Z_m=x+y$ je těsný, $L_m<x\le2\cdot3^{D/3}$ a $y=H_m3^{\beta_m}-c$ s $c=x-L_m$. Délka bloku dvojek je
  $W_c:=\beta_m-\mathrm{len}_3(c)\ge W-D/3-2$;
- (P) $Z_m=x\cdot y$ je těsný, $2\le x\le y$, $x=3^ru$, $u\nmid H_m$, $u\le3^W$ a $s(u)s(y)\ge W-\alpha-\lambda-2$.

Navíc $\delta(N)\ge\delta(Z_m)+\sum_{(\times)}\delta(x_i)$ a $\delta_{st}(H)\le\delta_{st}(H_m)+\sum_{(\times)}\delta(x_i)$. **Končí-li cesta
dnem, je $C(N)\ge3\beta+F(H,L)$.**

*Důkaz.*
- *Výběr potomka.* Je-li $L_i=0$, cesta končí (dno). Jinak je $Z_i\ge3^{\beta_i}\ge3^W>1$, takže uzel má operaci.
- *Součet* $Z_i=x+y$, $x\le y$. Indukcí je $\delta(Z_i)\le D$ (viz níže), takže $x\le2\cdot3^{D/3}<3^{\beta_i}$, protože
  $\beta_i\ge W+\alpha_i>D/3+2$. Lemma 1 dává
  krok (+) pro $x\le L_i$ a jinak (S). Platí $\mathrm{len}_3(x)\le D/3+2$, takže $W_c\ge\beta_m-D/3-2\ge W-D/3-2$.
- *Součin* $Z_i=x\cdot y$, $x\le y$, $x=3^ru$. Faktor 1 v optimálním výrazu není, takže $x\ge2$.
  - Z $Z_i<3^{\lambda+\beta_i}$ a $\lambda\le\beta_i$ plyne $3^r\le\sqrt{Z_i}<3^{\beta_i}$. Proto $3^r\mid L_i$ a podle poznámky
    o činiteli 3 je $r<\alpha_i$.
  - Platí $u\le\sqrt N<3^{(W+\alpha+\lambda)/2}\le3^W$.
  - Pro $u=1$ nebo $u\mid H_i$ jde o krok (×): Lemma 2 (a) dává $u\mid L_i/3^r$, takže $x\mid L_i$.
  - Jinak (P): Lemma 2 (b) dává $s(u)s(y)\ge2W-2\lceil\log_3u\rceil\ge2W-(W+\alpha+\lambda)-2$.
- *Konečnost:* $Z_{i+1}<Z_i$.
- *Defekty:* podle Lemmatu 3 je krok (×) těsný součin, takže $\delta(Z_i)-\delta(Z_{i+1})=\delta(x_i)\ge0$.
  - Krok (+) má $x_i\le2\cdot3^{D/3}<0{,}44\,Z_{i+1}$, protože $Z_{i+1}\ge3^{\beta_{i+1}}\ge3^W>9\cdot3^{D/3}$; proto
    $\delta(Z_i)>\delta(Z_{i+1})$.
  - Sečtením přes cestu dostaneme obě nerovnosti; druhá plyne z $H_i=u_iH_{i+1}$ a Lemmatu 3.
- *Certifikát:* tvrdíme, že $C(Z_i)\ge3\beta_i+z_i$ pro nějaké $z_i$ s $\mathrm{Path}\,H_i\,L_i\,z_i$. Dokazuje se indukcí od dna.
  - Dno: $C(H_m3^{\beta_m})=3\beta_m+L_{\beta_m}(H_m)\ge3\beta_m+C_*(H_m)$ a `stop` dává $\mathrm{Path}\,H_m\,0\,C_*(H_m)$.
  - Krok (+): $C(Z_i)=C(x_i)+C(Z_{i+1})$, `plus`.
  - Krok (×): $C(Z_i)=C(3^ru)+C(Z_{i+1})\ge L_r(u)+3r+3\beta_{i+1}+z_{i+1}=3\beta_i+(L_r(u)+z_{i+1})$, `times` s
    $c=H_{i+1}$ a $y=L_{i+1}>0$ (protože $L_i=x_iL_{i+1}>0$).
  - Pro $i=0$ dostaneme $C(N)\ge3\beta+F(H,L)$. ∎

*Co to říká.* Kroky (+) a (×) jsou přesně kroky `plus` a `times` afinní rekurence. Optimální výraz, který úsek nepřemostí,
je tedy certifikát pro $F$. Most je *jediný* uzel (S) nebo (P) a všechno nad ním se na defektu jen sčítá.

## Důsledek 5 (exponenciální práh; `PROVEN` relativně k R-0356)

Jsou-li splněny předpoklady Věty 4 a navíc $W\ge\alpha+\lambda+3+2^{D+2\psi(D)}$, je $C(N)\ge3\beta+F(H,L)$. Speciálně pro
$N=a3^k+b$ s $3^\ell\le a<3^{\ell+1}$ a $b<3^\ell$:
$$k\ \ge\ 3\ell+4+2^{\delta(N)+2\psi(\delta(N))}\quad\Longrightarrow\quad C(N)\ge3k+F(a,b).$$

*Důkaz.* Stačí vyloučit (S) a (P).
- (S): $\delta(y)<D$ a $s(y)\ge2W_c\ge2(W-D/3-2)>2^{D+\psi(D)}$, spor s Větou W.
- (P): $\delta(x)+\delta(y)=\delta(Z_m)\le D$, $s(x)=s(u)$, a Věta W pro oba činitele dává
  $\log_2(s(u)s(y))\le D+2\psi(D)<\log_2(W-\alpha-\lambda-2)$, spor. ∎

$2^{2\psi(D)}=4(D+2)^4(14{,}5+2{,}53\log_2(D+2))^2$, takže práh je $3\ell+2^{\delta+O(\log(\delta+2))}$. To je tvar R-0358 (Věta A s prahem
$2^{\Lambda+O(\log\Lambda)}+O(\log(a+b))$). R-0358 ale dává rovnost $C(N)=3k+F(a,b)$, Důsledek 5 jen dolní mez.
**Práh se nezlepšuje.** Liší se odvození: elementární cesta ve výrazu a Věta W.
Žádné pokrytí ani reprezentace $f(3^{n_1},\dots)$ se nepoužívají, kromě pokrytí, na kterém stojí Věta W. Důkaz navíc
pokrývá součiny, které T0037 §4 nerozebral.

## Relativní aditivita: (RA) a (RP)

Nechť $\theta(W)=5\log_2(\log_2W+2)$ a $\kappa\ge0$. Pro hlavu $H\ge1$:
- **(RA$_\kappa$)(H):** pro všechna $K\ge1$ a $1\le c<3^K$ s $W_c:=K-\mathrm{len}_3(c)\ge\mathrm{len}_3(H)+\mathrm{len}_3(c)+2$ platí
  $$\delta(H3^K-c)\ \ge\ \delta_{st}(H)+\log_2W_c-\theta(W_c)-\kappa .$$
- **(RP$_\kappa$)(H):** pro všechna $\alpha\ge1$, $1\le L<3^\alpha$, $\beta$ s $W=\beta-\alpha\ge2(\alpha+\mathrm{len}_3(H)+2)$ a každý rozklad
  $H3^\beta+L=x\cdot y$, $2\le x\le y$, jehož trojkově volná část $u$ čísla $x$ nedělí $H$, platí
  $\delta(x)+\delta(y)\ge\delta_{st}(H)+\log_2W-\theta(W)-\kappa$.

Co o nich víme:
- **Omezené $\delta_{st}(H)\le c_1$:** (RA$_{c_1+4}$)(H) plyne z Věty W.
  - Je $s(H3^K-c)\ge2W_c$, takže při $\delta<\log_2W_c$ dostaneme $\delta\ge\log_2W_c-2t-\log_2(14{,}5+2{,}53\,t)$ s
    $t=\log_2(\log_2W_c+2)\ge1$. Navíc $\log_2(14{,}5+2{,}53t)\le t+3{,}1$.
  - Pro (RP) (definice žádá $W\ge2(\alpha+\mathrm{len}_3H+2)$) dává Lemma 2 $s(u)s(y)\ge W/2$ a Věta W pro oba činitele vede k (RP$_{c_1+11}$)(H)
    (užito $2\log_2(14{,}5+2{,}53t)\le t+7{,}2$).
  - Proto je člen $\theta$ v definici: bez něj by už $H=1$ znamenalo nové zostření Věty W. Obsah (RA)/(RP) je jen v hlavách
    s velkým $\delta_{st}$.
- **Husté hlavy: (RA) neplatí** (`PROVEN` z T0040). Pro $H=A_m=2\cdot3^m-4$, $K=3m-1$ a $c=1$ je $H3^K-1=a_m$ a
  $\delta(a_m)<3{,}142+E(m-1)$. Současně $\delta_{st}(A_m)\ge\log_2(2m)-\psi(\delta_{st}(A_m))$ (Věta W, $s(A_m)=2m$) a $W_c=3m-2$.
  Pro $m-1=2^t$ je $E(m-1)=t$: levá strana je $\le\log_2m+4$, pravá $\ge2\log_2m-O(\log\log m)-\kappa$. Pro velké $t$ tedy
  (RA$_\kappa$)$(A_m)$ selže pro každé $\kappa$. Jde o „sdílení“: blok dvojek v $a_m$ se platí tímtéž, co zdražuje hustou hlavu.
- (BA) z T0037 (vyvrácená na $R_m(3^K+1)$) je stejný jev u ocasu. Proto má (RA) smysl jen pro řídké hlavy bez periodické
  struktury.

## Věta 6 (podmíněná; `PROVEN` za předpokladů)

Nechť $N=a3^k+b$, $3^\ell\le a<3^{\ell+1}$, $1\le b<3^\ell$, a nechť:
- (i) (RA$_\kappa$)(H) a (RP$_\kappa$)(H) platí pro každý dělitel $H>1$ čísla $a$;
- (ii) $F(a,b)\ge C_*(a)+\Delta(a)+3$ (například podle Lemmatu 4 z T0030 nebo Věty 1 z T0039: $\Delta(a)+2<\min(s(b),\gamma(a))$, resp.
  $<\min(s(b),1+\mu(a)+\gamma(a))$);
- (iii) $k\ge5\ell+7+\lceil2(\delta(a)+2)/3\rceil+T$, kde $t_0=\Delta(a)+2$ a
  $T=\max\big(W^*(t_0+\kappa),\,2^{t_0+2\psi(t_0)+1}\big)$, $W^*(t)=\min\{W_0:\log_2W-\theta(W)>t\text{ pro všechna }W\ge W_0\}=2^{t+O(\log(t+2))}$.

Pak $C(N)\ge3k+C(a)+3$, tj. (L1\*) platí v bodě $k$.

*Důkaz.*
- Předpokládejme $C(N)\le3k+C(a)+2$. Protože $N>a3^k$, je $D:=\delta(N)\le\delta(a)+2$.
- Věta 4 s $H=a$, $\alpha=\ell$, $\beta=k$, $W=k-\ell\ge4\ell+7$, $\lambda=\ell+1$ (předpoklady platí podle (iii)).
- *Dno:* $C(N)\ge3k+F(a,b)\ge3k+C(a)+3$, spor.
- *Konverze s $H_m>1$:* $H_m\mid a$.
  - V (S) je $W_c\ge W-D/3-2\ge\lambda+\mathrm{len}_3(c)+2$ a $W_c\ge W^*(t_0+\kappa)$. Podle (RA) je
    $\delta(y)>\delta_{st}(H_m)+t_0$.
  - V (P) je $W\ge4\ell+7\ge2(\alpha_m+\mathrm{len}_3H_m+2)$ a podle (RP) $\delta(Z_m)>\delta_{st}(H_m)+t_0$.
  - V obou případech podle Věty 4 a Lemmatu 3
    $\delta(N)\ge\delta(Z_m)+\sum\delta(x_i)>\delta_{st}(H_m)+\sum\delta(x_i)+t_0\ge\delta_{st}(a)+\Delta(a)+2=\delta(a)+2$, spor.
- *Konverze s $H_m=1$:* bez hypotézy.
  - (S): $s(y)\ge2W_c$, a kdyby $\delta(y)\le t_0$, bylo by $W_c\le2^{t_0+\psi(t_0)}$, spor s (iii).
  - (P): $u\le\sqrt N$ dává $s(u)s(y)\ge W-2\ell-3\ge W/2$, a kdyby $\delta(Z_m)\le t_0$, bylo by $W/2\le2^{t_0+2\psi(t_0)}$, spor.
  - Tedy $\delta(Z_m)>t_0$ a dál stejně jako výše ($\delta_{st}(1)=0$). ∎

**Pro prvočíselné $a$ stačí (RA)(a) a (RP)(a), tedy aditivita v jediné hlavě.**

## Důsledek 7 (počet; podmíněný; `PROVEN` za předpokladů a relativně k Větě 1 z T0039 (kalkul cest rukopisu), Lean část `FORMALLY VERIFIED`)

Bloková rodina `l1star_count_sub` (T0025/T0032/T0039): $a$ = `fama es l` s $s(a)=r+3$ ($r$ = `famr es`), $b=(a+1)/3$,
$s(b)=r+2$ (`fam_info`). Hornerovo schéma s vedoucí číslicí 1 dává $C(a)\le3\ell+s(a)-1=3\ell+r+2$, tedy $\delta(a)\le r+2$.
- Nechť `good` vybírá členy s $l\ge4$ (podmínky `fam_info`, takže $\mathrm{len}_3a=l+1$) a
  $\Delta(a)\le\min(c_0,r-1,\mu(a)+\gamma(a)-2)$ (v celých číslech), pro něž platí (i).
- $T(c_0)$ je $T$ z Věty 6 s $t_0=c_0+2$; $T$ roste s $t_0$, takže $T(c_0)$ platí pro každé $\Delta(a)\le c_0$.
- Pak `L1StarOn G P good` platí s $P(\ell,r)=5\ell+7+\lceil2(r+4)/3\rceil+T(c_0)$ (Věta 6, (ii) z Věty 1 T0039).
- Platí $P+\ell+1\le A(\ell+r)$ s $A=14+T(c_0)$, tedy stupeň $d=1$.
- `l1star_count_sub` proto dává: obsahuje-li `good` aspoň $2^n/q(n)$ členů bloku ($q$ polynomiální), je $\#U(X)\ge X^{c}$ pro
  každé $c<\log_32/(A(5G+2))$ a velká $X$.
- Velikost: už $W^*(2)\approx2^{26}$, takže $A\ge7\cdot10^7$ a $c\lesssim10^{-9}$.
- Bez podmínky $l\ge4$ by `good` mohl obsahovat degenerovaný člen `es = []`, $l=0$: $a=12$, $b=4$ a
  $12\cdot3^P+4=4(3^{P+1}+1)$ stojí nejvýš $3P+8<3P+C(12)+3$, takže tam (L1\*) neplatí.

Oproti Větě 5 z T0039 (podmínka „bez (B)“ a závěr $\exp(c(\log X)^{1/3})$) je předpoklad (B) nahrazený přesně formulovanou
aditivitou v hlavách. Práh je lineární, takže závěr je mocninný. Neumíme dokázat ani (RA)/(RP) pro řídké hlavy, ani
polynomiální podíl `good`.

## Proč krok 1 dál nevede (rozbor)

Věta 4 lokalizuje most do jednoho uzlu a Lemma 1 a 2 dávají v něm jen *absolutní* cenu: Věta W převádí ciferný součet na
$\log_2$. Absolutní cena nestačí, protože defekt $N$ může být až $\delta(a)+2\approx r$, zatímco most stojí jen $\log_2W$. Aby most
nevyšel levně, musí uzel platit *navíc* k defektu hlavy, což je (RA)/(RP). Věta W dává dolní mez jen přes $s(n)$, a ten je
pro řídkou hlavu malý. Na relativní mez proto nedosáhne. Rodina $a_m$ ukazuje, že relativní mez bez řídkosti hlavy
neplatí. Potřebná je tedy nerovnost, která rozliší řídkou hlavu s velkým $\delta_{st}$ (cena za izolované číslice, tedy
sčítání) od bloku (cena za periodickou strukturu, tedy násobení). Žádná z metod, které jsme v projektu zkoušeli (Věta A,
váhy, pokrytí, posunový přenos, cesty), takové rozlišení nedává.

## Data a testy

**T41 (předregistrovaný; `t41.py` → `t41.txt`, 2 s):** hlavy $s(A)\le3$, 33 818 trojic.
- (P1) min $D=-1{,}70\ge-2{,}5$: **platí**.
- (P2) minima v pásmech $W\in\{1,2\},\{3,4\},\{5..8\},\{9..16\}$ jsou $-1{,}00,-1{,}58,-1{,}59,-1{,}70$: pokles 0,70 > 0,5, **neplatí**
  (mezi prvními dvěma pásmy pokles 0,58, dál 0,12).
- Kontrola husté hlavy (nepředregistrovaná): min $D=-3{,}58$.
- Slabina zjištěná až po spuštění: $s(A)\le3$ dává $\delta_{st}(A)\le2$, takže test měří hlavně konstantu Věty W pro bloky dvojek.

**T41b (předregistrovaný; `t41b.py` → `t41b.txt`, 2 s):** řídké hlavy (číslice 1, mezery $\ge2$), 4 181 hlav,
$\delta_{st}^{obs}$ až 6,99.
- (Q1) RA: 148 046 trojic, min $D=-2{,}00\ge-3$: **platí**.
- (Q2) minima po pásmech $\delta_{st}^{obs}$ jsou $-0{,}91,-1{,}00,-1{,}58,-1{,}58,-2{,}00$: poslední je pod $m_0-1=-1{,}91$, **neplatí**.
- (Q2′) totéž pro $3\le W\le8$: $-0{,}81,\dots,-2{,}00<-1{,}81$, **neplatí**.
- (Q3) RP: 20 000 vzorků, 44 247 nedědících rozkladů, min $E=-3{,}585<-3$, **neplatí** ($H=16122655$, $\beta=4$, $L=1$, $u=2$, $W=3$).
- Porušení: 12 trojic RA pod $m_0-1$ s $W\in\{1,2,4\}$ (dvě mají $W=1$) a 42 rozkladů RP s $E<-3$, všechny s $W=3$. Hlavy jsou
  dlouhé ($\mathrm{len}_3H\ge15$) a $\delta_{st}^{obs}$ u nich vychází z $j\le6$.
- Že by šlo o nadhodnocené $\delta_{st}^{obs}$, je **netestovaná hypotéza a kontrola oponenta ji nepodporuje**. U všech 610
  řídkých hlav s rozsahem $j\ge6$ je už minimum přes $j\le1$ rovno minimu přes celý rozsah. U porušujících hlav je $L_j$
  konstantní: 16122655 má 51 pro $j=0..5$, 4981996 má 47 sedmkrát.
- **Odchylka od předregistrovaného pravidla.** PREREG říká „porušení (P1)/(Q1)/(Q3) vyvrací“. To je logicky chybně: $\delta_{st}^{obs}$
  je horní odhad $\delta_{st}$, takže $D_{obs}\le D$. Projití testu je průkazné, porušení ne. Proto (Q3) zapisujeme jen jako
  „nepotvrzují“, ne jako vyvrácení.
- **Předregistrovaný význam (Q2)/(Q2′):** porušení je „známka sdílení, proti aditivitě“. Data tedy podle vlastní registrace
  svědčí proti aditivitě v tvaru, který jsme zapsali.
- Předregistrované předpovědi s $\kappa=3$ tedy data **nepotvrzují**.
- **Změny (RA)/(RP) po testech** (testy měřily tvar z PREREG):
  1. člen $\theta(W)$. Zavedli jsme ho, aby hypotéza pro $H=1$ nepřesahovala Větu W (viz oddíl (RA)/(RP)). Důkaz Věty 6 by
     bez něj byl snazší, takže pro Větu 6 nutný není;
  2. omezení režimu: $W_c\ge\mathrm{len}_3H+\mathrm{len}_3c+2$ v (RA) a $W\ge2(\alpha+\mathrm{len}_3H+2)$, $\alpha\ge1$ v (RP);
  3. třída rozkladů v (RP): $x=3^ru$ s $2\le x\le y$.

  Už samotné omezení režimu odstraní všechna registrovaná porušení (všechna mají $W\le4$ a $\mathrm{len}_3H\ge15$). O
  (RA)/(RP) v definitivním tvaru tedy testy nevypovídají.

**Průzkum (nepředregistrovaný):**
- `t41c.py` → `t41c.txt`: totéž jen s vedlejší podmínkou Věty 6 ($W\ge\mathrm{len}_3H+\alpha+2$), řídké hlavy. RA: min $D=-0{,}91$,
  RP: min $E=-0{,}70$, bez trendu (`OBSERVATION`). Data ale sahají jen do $\delta_{st}^{obs}<3$ (8 trojic RA a 69 rozkladů RP v
  pásmu $[2,3)$) a $W\le20$. Věta 6 potřebuje $W\ge T\ge2^{21}$ a pro složené $a$ i husté dělitele, takže tato data
  oblast Věty 6 nepokrývají.
- Oponent (`red-team/regime.py`, $\kappa=0$, bez $\theta$) ve stejném režimu pro všechny hlavy $H<3^7$: husté hlavy mají minima
  RA $-1{,}17,-1{,}70,-2{,}32,-2{,}70,-2{,}59$ a RP $-1{,}00,-1{,}32,-2{,}81,-2{,}70,-2{,}59$ po pásmech $\delta_{st}^{obs}$ $[0,1),\dots,[4,\infty)$.
  To je vzor sdílení (např. $59\cdot3^8+1=28\cdot13825$, $W=7$, $\delta_{st}^{obs}(59)$ z $j\le16$). Se zdvojenou podmínkou
  $W\ge2(\alpha+\mathrm{len}_3H+2)$ trend mizí, ale data končí u $\delta_{st}^{obs}<3$ (`OBSERVATION`).
- `paths.py` → `paths.txt`: pro 2 094 čísel $N=H3^\beta+L$ (hlavy jako v T41b s $\mathrm{len}_3H\le8$, $\alpha\le4$,
  $\beta\ge2\alpha+\mathrm{len}_3H+3$) prochází optimální výraz a dává přednost dědícím krokům.
  - 1 974 čísel dojde ke dnu, takže pro ně je $C(N)\ge3\beta+F(H,L)$ certifikováno (Věta 4).
  - 120 čísel narazí na nutnou konverzi a všechny mají $H=1$, tj. $N=3^\beta+L$. Konverze jsou jen součinové a nejmenší
    rezerva (RP) s $\kappa=0$ je $+0{,}09$.
  - U hlav s aspoň dvěma číslicemi z této rodiny (číslice 1, mezery $\ge2$) jsme v tomto rozsahu konverzi nenašli. Mimo ni se
    vyskytují, např. $11\cdot3^{12}+41$, $2\cdot3^7+11$, $59\cdot3^8+2$ (oponent).
- Výběr jedné cesty je hladový: jiná optimální cesta by mohla konvertovat dřív, na certifikát to nemá vliv.

Všechny výpočty: tabulka $C(n)$, $n\le4\cdot10^9$ (EXP-0011, SHA-256 v `…/exp0011/cost.sha256`), dohromady pod 1 CPU-min.
Štítky: konečné počty a minima výše jsou `COMPUTATIONALLY VERIFIED` (jedna implementace na tabulce EXP-0011; oponent je
reprodukoval přesně); trendy jsou `OBSERVATION`.

## Jak reprodukovat

Skripty a výstupy jsou v commitu 02b740a (větev `research/loop`); PREREG v 4652965 a 52ca29a. Stroj: 4 vlákna Intel Xeon
2,1 GHz, 15 GB RAM, Python 3.13, numpy. Z adresáře `research/atlas2/T0041-bridges/`, s cestou `<cost.bin>` k tabulce EXP-0011:
- `python3 t41.py <cost.bin>` (předregistrovaný T41),
- `python3 t41b.py <cost.bin>` (předregistrovaný T41b),
- `python3 t41c.py <cost.bin>` a `python3 paths.py <cost.bin>` (průzkum).

## Co ověřeno a co ne

- Lemma 1–3 a Věta 4 jsou elementární a jejich důkazy jsou celé zde. Lemma 2 jsme kontrolovali i náhodným testem.
- Důsledek 5 stojí navíc na Větě W (R-0356, `PROVEN` relativně k `LITERATURE`). Věta 6 stojí navíc na (ii) a Důsledek 7 na
  Větě 1 z T0039 (kalkul cest rukopisu) a na `l1star_count_sub` (`FORMALLY VERIFIED`).
- (RA)/(RP) pro řídké hlavy s velkým $\delta_{st}$ jsou otevřené. Předregistrované testy je nepotvrdily: porušení mají malé
  $W$ a kontrola oponenta nenašla známky nadhodnocení odhadu $\delta_{st}$. Oblast Věty 6 ($W\ge2^{21}$) data nepokrývají.
- Lean: Lemma 1 (b), Lemma 2 a Věta 4 ve strukturním tvaru jsou po oponentuře `FORMALLY VERIFIED` v T0043-self (R-0368,
  `lean/IntegerComplexity/Atlas2/Bridge.lean`), Důsledek 5 relativně k Větě W jako předpokladu.
- Oponentura: oddíl „Oponentura“ níže.

## Oponentura

Oponent V: kontrola nezávislým kontextem AI (týž model). Poznámky jsou ve složce `red-team/`: `phase1.md` byl napsán před
čtením této zprávy, `phase2.md` po něm. Skripty a výstupy jsou tamtéž, výpočet pod 2 CPU-min.

- **Matematika drží.** Lemma 1–3, Věta 4, Důsledek 5 a Věta 6 jsou správně. Oponent kroky odvodil znovu a ověřil výpočtem.
  - Lemma 1: vyčerpávající kontrola, 8 923 800 případů, 0 selhání.
  - Lemma 2: vlastní kód, 678 519 případů, 0 selhání. Platí i ostřejší $s(u)s(y)\ge s(Z)+2(W-\mathrm{len}_3u+2)$.
  - Věta 4: 4 000 náhodných $N$, všechny těsné rozklady, 17 269 uzlů, 0 selhání. Certifikát `Path` sedí s `Affine.lean`.
  - Reprodukce `t41`, `t41b`, `t41c` a `paths` dala přesně commitnuté výstupy. PREREG předchází výstupům a od té doby se nezměnil.
- **Výhrady** (střední 1–5, drobné 6–13):
  1. vysvětlení selhání „nadhodnoceným $\delta_{st}^{obs}$“ data nepodporují (`overest.py`);
  2. předregistrované rozhodovací pravidlo je logicky chybné a jeho neuplatnění nebylo řečeno;
  3. chyběl předregistrovaný význam porušení (Q2): sdílení;
  4. změny (RA)/(RP) po testech byly podané neúplně; důvod pro $\theta$ byl uveden špatně;
  5. „v oblasti Věty 6 porušení nejsou“ je zavádějící: data mají $W\le20$; husté hlavy vykazují sdílení (`regime.py`);
  6. (RP$_{c_1+11}$) z Věty W plyne jen pro $W\ge2(\alpha+\mathrm{len}_3H+2)$, definice měla slabší podmínku;
  7. Důsledek 7: degenerovaný člen `es = []`, $l=0$ ($a=12$) porušuje (L1\*), `good` ho vylučoval jen náhodou;
  8. počet číslic $a$ chybně, chybělo zdůvodnění $\delta(a)\le r+2$;
  9. $T(c_0)$ nedefinované, chyběla velikost konstant a štítek závislosti na T0039;
  10. „chybí jen (RA) a (RP)“ přehání (chybí i polynomiální podíl `good`);
  11. Důsledek 5 dává jen dolní mez, R-0358 rovnost; $O(\log\delta)\to O(\log(\delta+2))$;
  12. drobná čísla ($W\in\{1,2,4\}$, $j\le6$) a slovo „těsně“;
  13. formulace o novosti, chybějící štítky dat, commit a stroj v reprodukci, odkaz „viz níže“, „zhruba $2\ell$“, tvrzení o
      konverzích jen pro jednu rodinu hlav.

## Oprava po oponentuře

Všechny výhrady jsem zapracoval:
- 1: „nadhodnocené“ je teď jen netestovaná hypotéza a kontrola oponenta je uvedena (Data, Verdikt 6).
- 2, 3, 4: v Datech přibyly odstavce „Odchylka od předregistrovaného pravidla“, „Předregistrovaný význam (Q2)/(Q2′)“ a
  „Změny (RA)/(RP) po testech“ (tři změny, opravený důvod pro $\theta$).
- 5: tvrzení o oblasti Věty 6 je omezené na řídké hlavy, režim vedlejší podmínky a $W\le20$. Trend hustých hlav je uveden.
- 6: definice (RP) teď žádá $W\ge2(\alpha+\mathrm{len}_3H+2)$. Věta 6 to splňuje ($W\ge4\ell+7$); text důkazu je upravený.
- 7, 8, 9: Důsledek 7 má $l\ge4$ v `good`, $s(a)=r+3$, Hornerovo zdůvodnění, definici $T(c_0)$, velikost
  $A\ge7\cdot10^7$, $c\lesssim10^{-9}$ a v nadpisu závislost na T0039.
- 10, 11: Verdikt 3 a 5 a Důsledek 5 opravené.
- 12, 13: čísla, štítky dat, commit a stroj, formulace o novosti, „lineární v $\ell$“ a rozsah tvrzení o konverzích
  opravené. Nadpis „Proč by úspěch byl kvalitativně nový“ je povinný oddíl smyčky, takže zůstává.

Matematický obsah (Lemma 1–3, Věta 4, Důsledek 5, Věta 6) se nemění. Verdikt zůstává Outcome C.

## Návrh dalšího kroku

1. ~~**Lean: Lemma 2 a Věta 4**~~ hotovo v T0043-self (R-0368).
2. **(RA) pro prvočíselné řídké hlavy s velkým $\delta_{st}$:** hledat buď důkaz pro speciální rodiny (například superrostoucí
   mezery, kde je $\delta_{st}(a)$ známé z posunového přenosu), nebo protipříklad ve stylu T0040. Pozor na sdílení přes dělitele
   (hlavy $a/d$).
3. Větší data k (RA) v potřebné oblasti ($W\ge\mathrm{len}_3H+\alpha+2$, $\delta_{st}(H)\ge3$). Vyžaduje čísla nad $4\cdot10^9$,
   tedy cílené horní a dolní odhady, ne tabulku. Plán by šel do `experiments/`.
