# T0047 · Relativní aditivita pro řídké hlavy: všechny mosty jsou součinové

> **Stav po PR #33.** H-0013 byla vyvrácena (R-0397). Pozdější H-0015 vyžaduje $\ell\ge7$. Níže zachováváme postup a závěry k datu úkolu.

Zadání: `…/loop/tasks/T0047.md` (priorita vysoká). Cíl: dokázat (RA)/(RP) z T0041 aspoň pro hlavy z blokové rodiny
(`fama es l` $=3^l+11+\sum_{e\in es}3^e$), nebo pro omezené $r$, nebo přesně popsat, proč to nejde. Před dokazováním
předregistrovat test na nových datech.

Značení jako v T0041:
- $\delta(n)=C(n)-3\log_3n\ge0$, $\delta_{st}(n)=C_*(n)-3\log_3n$, $\Delta(a)=C(a)-C_*(a)$, tedy $\delta(a)=\delta_{st}(a)+\Delta(a)$;
- $s$ je trojkový ciferný součet, $\mathrm{len}_3$ počet trojkových číslic;
- $\psi(D)=1+2\log_2(D+2)+\log_2(14{,}5+2{,}53\log_2(D+2))$; Věta W (R-0356): $\log_2s(n)\le\delta(n)+\psi(\delta(n))$;
- $\theta(W)=5\log_2(\log_2W+2)$.

**Číslo s blokem dvojek** je $Y=H3^K-c$ s $H\ge1$, $1\le c<3^K$, $W_c:=K-\mathrm{len}_3(c)\ge1$. Protože
$Y=(H-1)3^K+(3^K-1)-(c-1)$, má $Y$ na pozicích $[\mathrm{len}_3c,K)$ samé dvojky. Číslo s nulovým blokem je $H3^\beta+L$
(T0041). Optimální výraz je strom, každý jeho uzel je těsný: $C(Z)=C(x)+C(y)$.

## Verdikt

**Outcome C pro hlavní cíl.** (RA)/(RP) pro řídké hlavy jsme nedokázali ani nevyvrátili. Na tutéž překážku narážíme
potřetí: v T0037 §4, v T0041 a teď. Doporučujeme cestu k mocninnému počtu (H-0013) přes relativní aditivitu opustit (oddíl
„Překážka“). Kladné výsledky:

1. **Věta 1 (cestová věta pro blok dvojek; `PROVEN`, kroky `FORMALLY VERIFIED`).** Je-li blok dlouhý vůči defektu
   ($W_c\ge2D+6$), součet ho v optimálním výrazu nikdy neztratí. Cesta od kořene buď vydělí celou hlavu ($H_m=1$), nebo skončí *součinovým* mostem (P⁻). Dno ani součtový most
   neexistují. Lean ověřuje jen algebraické kroky cesty; cesta sama a odhady (a)–(e) jsou papírový důkaz.
2. **Lemma 2⁻ (`FORMALLY VERIFIED`, `Atlas2/TwoBlock.lean`).** Součinový most nad blokem dvojek je periodický, stejně jako nad
   blokem nul: $uY=(h_0-1)3^W+(3^W-e)$, a proto $s(u)s(y)\ge2W-2\lceil\log_3u\rceil$.
3. **Důsledek 2 a Věta 6′ (`PROVEN`, podmíněné).** (RA$_{\max(\kappa+1,5)}$)(H) plyne z (RP⁻$_\kappa$) pro všechny
   dělitele hlavy, a to v užším režimu $W_c\ge5(\mathrm{len}_3H+\mathrm{len}_3c)+2\log_2W_c+10$. Ve Větě 6 z T0041 proto
   stačí předpoklad jen o součinových mostech.
4. **Tvrzení 3 (nejslabší tvar; `PROVEN` jako implikace).** Věta 6 potřebuje jen (Q)$(a;t_0,T)$: každý součinový most s hlavou
   $H\mid a$, $H>1$, na úseku délky $\ge T$ stojí víc než $\delta_{st}(H)+t_0$, kde $t_0=\Delta(a)+2$. Rezerva je konstantní,
   růst $\log_2W$ ani člen $\theta$ se nepotřebují. Pro prvočíselné $a$ to v režimu (Q) (délka bloku $\ge T\ge2^{21}$ a
   vedlejší podmínky z definice (Q)) znamená:
   - žádný rozklad $a3^\beta+L=xy$, $x\le y$, kde trojkově volná část $x$ není $1$ ani $a$, nestojí méně než $3\beta+C(a)+3$;
   - žádný rozklad $a3^K-c=xy$, kde to platí pro oba činitele, nestojí méně než $3K+C(a)+2$.
5. **Předregistrovaný test T47 na nových hlavách z rodiny** (`PREREG.md`, commit 0375fc8 před skriptem). Na datech platí
   jen F1 a F2′, F2 a F3 neplatí:
   - F1 a F3 leží obě přesně na hranici: celá část minima je $-3$, F1 projde o $7\cdot10^{-10}$, F3 selže o $5\cdot10^{-9}$.
     O výsledku rozhoduje jen znaménko logaritmického členu;
   - F2 neplatí: minima klesají s $\delta_{st}$, tedy při malém $W$ dochází ke sdílení. Dodatečná kontrola dělá artefakt
     odhadu $\delta_{st}$ nepravděpodobným, nevylučuje ho;
   - F2′ platí, ale jen ve dvou obsazených pásmech; pásmo $[3,4)$ by selhalo, je ale vyřazené předregistrovaným pravidlem
     „aspoň 50 trojic“.

   Oblast Věty 6 ($W\ge2^{21}$) data nepokrývají.
6. **Omezené $r$ (rozbor, bez zisku).** Cesta přes Větu W dává lineární práh jen s aditivní konstantou $2^{r+O(\log r)}$
   (Důsledek 5 z T0041). Při počítání to vede ke stejnému tvaru $\exp(c(\log\log X)^2)$ jako R-0351. Nic nového.

## Proč by úspěch byl kvalitativně nový

Pro středoškoláka: číslo $N=a\cdot3^k+b$ vypadá v trojkové soustavě jako „hlava“ $a$, dlouhý úsek nul a „ocas“ $b$. Chceme
ukázat, že nejlevnější zápis $N$ pomocí jedniček, $+$ a $\times$ nemůže úsek nul „přeskočit“ levněji, než stojí hlava a ocas
zvlášť. Pokud by to platilo už od délky úseku úměrné délce hlavy (lineární práh), dostali bychom mocninně mnoho (asi $X^c$)
„nestabilních“ čísel do $X$. Dnes umíme jen $\exp(c(\log\log X)^2)$, tedy nepatrně víc než mocniny logaritmu. T0041 ukázal, že
stačí jediná vlastnost, „relativní aditivita“: most přes úsek musí stát aspoň tolik, kolik stojí hlava. Tady dokazujeme, že
mostů je jen jeden druh, a to součiny. Přesně říkáme, co o nich zbývá dokázat. Samotnou vlastnost ale dokázat neumíme.

## Věta 1 (cestová věta pro blok dvojek; `PROVEN`)

Nechť $Y=H3^K-c$ je číslo s blokem dvojek, $D=\delta(Y)$ a $W_c\ge2D+6$. Nechť $E$ je libovolný optimální výraz pro $Y$. Pak
v $E$ existuje cesta $Y=Z_0,Z_1,\dots,Z_m$ (každý uzel je potomkem předchozího), $Z_i=H_i3^{K_i}-c_i$, kde $c_i\ge1$ a
$H_{i+1}\mid H_i$. Každý krok je jednoho ze dvou typů:
- (+) $Z_i=x_i+Z_{i+1}$ s $x_i\le2\cdot3^{D/3}$ a $(H,K,c)\mapsto(H_i,K_i,c_i+x_i)$;
- (×) $Z_i=x_i\cdot Z_{i+1}$ s $x_i=3^ru\ge2$, $u\mid H_i$, $x_i\mid c_i$ a $(H,K,c)\mapsto(H_i/u,K_i-r,c_i/x_i)$
  (velikost $x_i$ vůči $Z_{i+1}$ libovolná).

Poslední uzel je jednoho ze dvou typů:
- (F) $H_m=1$, tedy $Z_m=3^{K_m}-c_m$;
- (P⁻) $Z_m=x\cdot y$ je těsný, $2\le x\le y$, a trojkově volná část *ani jednoho* z činitelů nedělí $H_m$.

Navíc pro všechna $i$:
- (a) $W_i:=K_i-\mathrm{len}_3(c_i)\ge W_c-0{,}72D-1$, tedy blok přežije a zkrátí se nejvýš o $0{,}72D+1$;
- (b) $\mathrm{len}_3(c_i)\le\mathrm{len}_3(c)+0{,}72D+1$;
- (c) $\delta(Y)\ge\delta(Z_m)+\sum_{(\times)}\delta(x_i)+0{,}93\,n_+$, kde $n_+$ je počet kroků (+);
- (d) $\delta_{st}(H)\le\delta_{st}(H_m)+\sum_{(\times)}\delta(x_i)$;
- (e) v (P⁻) platí $s(u)s(y)\ge W_m-\mathrm{len}_3(H_m)-\mathrm{len}_3(c_m)-2$, kde $u$ je trojkově volná část $x$ (Lemma 2⁻).

*Důkaz.* Indukcí ukážeme, že dokud cesta trvá, je $\delta(Z_j)\le D$ a $W_j\ge D/3+5$.
- *Velikost uzlu.* Z $W_i\ge1$ plyne $c_i<3^{\mathrm{len}_3c_i}=3^{K_i-W_i}\le3^{K_i}/3$, takže
  $Z_i\ge\tfrac23\cdot3^{K_i}\ge\tfrac23\cdot3^{W_i}>2$ (z indukce je $W_i\ge5$). Uzel tedy není list a má operaci.
- *Součet* $Z_i=x+y$, $x\le y$. Podle Lemmatu 3 z T0041 je $x\le2\cdot3^{\delta(Z_i)/3}\le2\cdot3^{D/3}$. Dál $y\ge Z_i/2\ge3^{W_i-1}$,
  tedy $x/y\le6\cdot3^{D/3-W_i}\le6/243$. Proto $3\log_3(1+x/y)<0{,}067$ a podle Lemmatu 3 z T0041
  $\delta(Z_i)-\delta(y)=C(x)-3\log_3(1+x/y)>C(x)-0{,}067\ge0{,}93\,C(x)$. Přitom $y=H_i3^{K_i}-(c_i+x)$ (`sum_neg`).
- *Součin* $Z_i=xy$ (faktor 1 v optimálním výrazu není). Dělí-li trojkově volná část $u$ jednoho z činitelů (označme ho $x=3^ru$)
  hlavu $H_i$, jde o krok (×):
  - `pow_inherit_neg` dává $r<K_i$, $3^r\mid c_i$ a $uy+c_i/3^r=H_i3^{K_i-r}$;
  - `prod_inherit_neg` dává $u\mid c_i/3^r$ a $y+c_i/x=(H_i/u)3^{K_i-r}$;
  - $\delta(Z_i)=\delta(x)+\delta(y)\ge\delta(y)$.

  Jinak jde o (P⁻).
- *Konec.* Je-li $H_i=1$, cesta končí v (F). Jinak součet vždy dává krok (+) a součin dává krok (×) nebo (P⁻). Protože
  $Z_{i+1}<Z_i$, cesta je konečná.
- *Délka bloku.* Položme $\rho_i=3^{K_i}/c_i$. Pak $\log_3\rho_i-1\le W_i<\log_3\rho_i$.
  - V kroku (×) je $\rho_{i+1}=u\rho_i\ge\rho_i$.
  - V kroku (+) je $\rho_{i+1}=3^{K_i}/(c_i+x_i)\ge\rho_i/(1+x_i)$, protože $c_i\ge1$.
  - Platí $1+x\le3^{2C(x)/3}$: pro $x=1$ je to $2\le3^{2/3}$, pro $C(x)\ge2$ to plyne z $x\le3^{C(x)/3}$ a
    $1+v\le v^2$ pro $v\ge3^{2/3}$.
  - Sečtením defektů po cestě: $0{,}93\sum_{(+)}C(x_j)\le\delta(Y)-\delta(Z_{i+1})\le D$.
  - Odtud $\sum_{(+)}\log_3(1+x_j)\le\tfrac23\cdot D/0{,}93<0{,}717D$, a tedy $W_{i+1}>\log_3\rho_0-0{,}717D-1\ge W_c-0{,}72D-1$.
  - To je $\ge1{,}28D+5\ge D/3+5$, takže indukce pokračuje. To dokazuje (a).
- (b): $c_i\le c\prod_{(+)}(1+x_j)$, protože v krocích (×) se $c$ zmenšuje.
- (c) a (d): sečtení přes cestu. Pro (d) použijeme Lemma 3 z T0041: $\delta_{st}(uc)\le\delta(3^ru)+\delta_{st}(c)$ a
  $H_i=u_iH_{i+1}$.
- (e): Lemma 2⁻ pro $u$ a $3^ry$ s $\alpha=\mathrm{len}_3c_m$, $W=W_m$. Dále $u\le\sqrt{Z_m}<3^{(\mathrm{len}_3H_m+K_m)/2}$ a
  $K_m=W_m+\mathrm{len}_3c_m$. ∎

*Co to říká.* Pro blok nul (T0041, Věta 4) má cesta tři možné konce: dno, součtový most (S) a součinový most (P). Součtový
most převede blok nul na blok dvojek, tedy na číslo $H_m3^{\beta}-c$. Věta 1 ukazuje, že blok dvojek je vůči součtům
„pohlcující“. Součet s malým sčítancem blok jen posune: $c\mapsto c+x$, délka klesne nejvýš o $\mathrm{len}_3x+1$. Zpět
k bloku nul ani ke dnu se cesta nedostane. **Jediné skutečné mosty jsou tedy součinové:** (P) nad blokem nul a (P⁻) nad
blokem dvojek. Plné vydělení hlavy (F) stojí podle Věty W aspoň $\log_2W-O(\log\log W)$ navíc a žádný předpoklad
nepotřebuje.

## Lemma 2⁻ (součiny nad blokem dvojek; `PROVEN`, `FORMALLY VERIFIED`)

Nechť $Z+c=H3^{\alpha+W}$ s $1\le c\le3^\alpha$, $Z=u\cdot y$, $3\nmid u$ a $h_0=H\bmod u$.
- (a) Je-li $h_0=0$, pak $u\mid c$ a $y=(H/u)3^{\alpha+W}-c/u$ (`prod_inherit_neg`).
- (b) Je-li $h_0\ne0$ a $Y=\lfloor(y\bmod3^{\alpha+W})/3^\alpha\rfloor$, pak pro nějaké $1\le e\le u-1$ platí
  $e+uY=3^Wh_0$ (`prod_block_neg`). Pro $u\le3^k$ je tedy $s(u)s(y)\ge s(u)s(Y)\ge2W-2k$ (`prod_bridge_neg`, `s_block_le`).

*Důkaz (b).*
- Pišme $H=gu+h_0$. Z $uy+c=gu3^{\alpha+W}+h_03^{\alpha+W}$ a $c\le3^\alpha\le h_03^{\alpha+W}$ plyne $y\ge g3^{\alpha+W}$.
- Pro $r=y-g3^{\alpha+W}$ je $ur+c=h_03^{\alpha+W}<u3^{\alpha+W}$, tedy $r=y\bmod3^{\alpha+W}$.
- Pišme $r=3^\alpha Y+y_0$, $y_0<3^\alpha$. Pak $3^\alpha(uY)+uy_0+c=3^\alpha\cdot3^Wh_0$.
- Pro $e=3^Wh_0-uY$ je $3^\alpha e=uy_0+c\in(0,(u+1)3^\alpha)$, tedy $1\le e\le u$.
- Rovnost $e=u$ by dala $u\mid3^Wh_0$, tedy $u\mid h_0$, spor.
- Digitová forma plyne z `borrow` stejně jako `prod_bridge` v T0043. ∎

Identita je *tatáž* jako v Lemmatu 2 (b) z T0041 pro blok nul. Číslice bloku $Y$ jsou prvních $W$ číslic rozvoje
$h_0/u$. Ten je ryze periodický s periodou $\mathrm{ord}_u3$.

## Důsledek 2: (RA) plyne z (RP⁻) (`PROVEN`)

Definice (obdoba (RP) z T0041 pro blok dvojek):
- **(RP⁻$_\kappa$)(H):** pro všechna $K$, $c\ge1$ s $W_c\ge\mathrm{len}_3H+\mathrm{len}_3c+2$ a každý rozklad $H3^K-c=xy$,
  $2\le x\le y$, v němž trojkově volná část ani jednoho činitele nedělí $H$, platí
  $\delta(x)+\delta(y)\ge\delta_{st}(H)+\log_2W_c-\theta(W_c)-\kappa$.

**Důsledek 2.** Platí-li (RP⁻$_\kappa$)$(H')$ pro všechny dělitele $H'>1$ čísla $H$, pak v režimu
$W_c\ge5(\mathrm{len}_3H+\mathrm{len}_3c)+2\log_2W_c+10$ platí
$$\delta(H3^K-c)\ \ge\ \delta_{st}(H)+\log_2W_c-\theta(W_c)-\max(\kappa+1,\,5).$$

*Důkaz.*
- Nechť $D=\delta(Y)<\delta_{st}(H)+\log_2W_c$ (jinak není co dokazovat). Protože $\delta_{st}(H)\le\delta(H)\le s(H)\le2\,\mathrm{len}_3H$
  (Hornerovo schéma dává $C(n)\le3(\mathrm{len}_3n-1)+s(n)$), je $W_c\ge2D+6$ a platí Věta 1.
- Z $D<(W_c-6)/2$ plyne $W_m\ge W_c-0{,}72D-1\ge0{,}64W_c$, tedy $\log_2W_m\ge\log_2W_c-0{,}65$. Pro $f(W)=\log_2W-\theta(W)$ odtud plyne $f(W_m)\ge f(W_c)-0{,}65$:
  - je-li $W_m\le W_c$, stačí monotonie $\theta$;
  - je-li $W_m>W_c$ (součinové kroky $W$ zvětšují), použijeme, že $f$ je rostoucí pro $W\ge37{,}1$, režim dává $W_c\ge30$ a
    pokles $f$ na $[30;37{,}1]$ je nejvýš 0,007.

  (Opraveno po oponentuře: původní text tvrdil $\theta(W_m)\le\theta(W_c)$ bez zdůvodnění.)
- *(P⁻):* $H_m>1$ dělí $H$. Režim (RP⁻) v uzlu platí:
  - podle (a), (b) stačí $W_c\ge\mathrm{len}_3H+\mathrm{len}_3c+1{,}44D+4$;
  - to plyne z $D<2\,\mathrm{len}_3H+\log_2W_c$ a z předpokladu.

  Z Věty 1 (c), (d): $\delta(Y)\ge\delta(Z_m)+\sum\delta(x_i)\ge\delta_{st}(H_m)+f(W_m)-\kappa+\sum\delta(x_i)
  \ge\delta_{st}(H)+\log_2W_c-\theta(W_c)-\kappa-0{,}65$.
- *(F):* $s(Z_m)\ge2W_m$. Výpočet z T0041 („omezené $\delta_{st}$“, s $c_1=\delta_{st}(1)=0$) dává
  $\delta(Z_m)\ge\log_2W_m-\theta(W_m)-4$. Protože $\delta_{st}(1)=0$, plyne z (d) $\delta(Y)\ge\delta_{st}(H)+\log_2W_c-\theta(W_c)-4{,}65$. ∎

(RA) jako samostatný předpoklad tedy není potřeba. Režim je o konstantní násobek silnější než v definici (RA) z T0041
($W_c\ge\mathrm{len}_3H+\mathrm{len}_3c+2$). Pro Větu 6 to nevadí, viz níže.

## Věta 6′ a nejslabší tvar (Tvrzení 3; `PROVEN` za předpokladů)

**Definice (Q)$(a;t,T)$.** Pro každý dělitel $H>1$ čísla $a$:
- (Q⁺) pro všechna $\alpha\ge1$, $1\le L<3^\alpha$, $\beta$ s $W=\beta-\alpha\ge\max(T,\,2(\alpha+\mathrm{len}_3H+2))$ a každý rozklad
  $H3^\beta+L=xy$, $2\le x\le y$, jehož trojkově volná část $x$ nedělí $H$: $\delta(x)+\delta(y)>\delta_{st}(H)+t$;
- (Q⁻) pro všechna $K$, $c\ge1$ s $W_c\ge\max(T,\,\mathrm{len}_3H+\mathrm{len}_3c+2)$ a každý rozklad $H3^K-c=xy$, $2\le x\le y$,
  v němž trojkově volná část ani jednoho činitele nedělí $H$: $\delta(x)+\delta(y)>\delta_{st}(H)+t$.

**Věta 6′.** Nechť $N=a3^k+b$, $3^\ell\le a<3^{\ell+1}$, $1\le b<3^\ell$, $t_0=\Delta(a)+2$ a
$T\ge2^{t_0+2\psi(t_0)+1}$. Platí-li
- (i′) (Q)$(a;t_0,T)$,
- (ii) $F(a,b)\ge C_*(a)+\Delta(a)+3$,
- (iii) $k\ge5\ell+7+\lceil2(\delta(a)+2)/3\rceil+T$,

pak $C(N)\ge3k+C(a)+3$, tj. (L1\*) platí v bodě $k$.

*Důkaz.* Jako Věta 6 z T0041 s jedinou změnou v uzlu (S):
- Předpokládejme $C(N)\le3k+C(a)+2$, tedy $D:=\delta(N)<\delta(a)+2\le s(a)+2\le2\ell+4$.
- Věta 4 z T0041 dává cestu ke dnu, k (P) nebo k (S).
- Dno a (P) se vyřídí jako ve Větě 6: (P) s $H_m>1$ přes (Q⁺), protože režim $W\ge4\ell+7\ge2(\alpha_m+\mathrm{len}_3H_m+2)$ i
  $W\ge T$ platí; $H_m=1$ přes Větu W.
- *(S):* $y=H_m3^{\beta_m}-c$, $\delta(y)<\delta(Z_m)\le D$, $c\le2\cdot3^{D/3}$, $W_c\ge W-D/3-2$.
  - Z (iii) a $D<2\ell+4$ plyne $W_c\ge4\ell+5+D/3+T\ge2\delta(y)+6$, takže na $y$ platí Věta 1.
  - Pro konec cesty platí $W'\ge W-1{,}06D-3\ge T$ a $\mathrm{len}_3c'\le1{,}06D+3$, takže
    $W'-\mathrm{len}_3H'-\mathrm{len}_3c'-2\ge0{,}09\ell+T-7{,}8\ge0$.
  - Konec (P⁻) s hlavou $H'\mid H_m\mid a$, $H'>1$: (Q⁻) dává $\delta(Z')>\delta_{st}(H')+t_0$. Odtud podle Věty 4 z T0041 a
    Věty 1 (c), (d) vychází $\delta(N)>\delta_{st}(a)+t_0=\delta(a)+2$, spor.
  - Konec (F): $s(Z')\ge2W'\ge2T$. Kdyby $\delta(Z')\le t_0$, dala by Věta W $W'\le2^{t_0+\psi(t_0)-1}<T$. Tedy
    $\delta(Z')>t_0=\delta_{st}(1)+t_0$ a spor vyjde stejně. ∎

**Tvrzení 3 (nejslabší tvar).**
- (a) (RA$_\kappa$)(H) a (RP$_\kappa$)(H) pro všechny dělitele $H>1$ čísla $a$ implikují (Q)$(a;t_0,W^*(t_0+\kappa))$. Implikace
  pro (Q⁻) jde přes $\delta(x)+\delta(y)\ge\delta(xy)$. Věta 6′ tedy Větu 6 zobecňuje.
- (b) (Q) mluví jen o součinových mostech. Žádá konstantní rezervu $t_0=\Delta(a)+2$ na úsecích délky $\ge T$. Pro rodinu
  s $\Delta\le c_0$ (Důsledek 7 z T0041) je $T=T(c_0)$ konstanta, takže práh v (iii) je lineární.
- (c) *Prvočíselné $a$.* Dělitel $H>1$ je jen $a$ a „$u\nmid a$“ znamená $u\notin\{1,a\}$. Protože
  $3\log_3(Z/a)\in(3\beta,3\beta+1)$ pro $Z=a3^\beta+L$ a $\in(3K-1,3K)$ pro $Z=a3^K-c$, je (Q) ekvivalentní celočíselnému tvrzení:
  - $C(x)+C(y)\ge3\beta+C(a)+3$ pro každý rozklad $a3^\beta+L=xy$ výše;
  - $C(x)+C(y)\ge3K+C(a)+2$ pro každý rozklad $a3^K-c=xy$ výše.

  Obojí v uvedených režimech délky úseku.

Pro prvočíselné hlavy z rodiny je to, při splněném (ii), **celý zbývající obsah** podmíněného lineárního prahu pro (L1\*).
Pro mocninný počet je navíc potřeba polynomiální podíl dobrých členů rodiny (T0041 Důsledek 7).

## Rozbor: co most je a proč ho neumíme ocenit (nic z tohoto oddílu není tvrzení)

*Tvar mostu.* V obou případech (P), (P⁻) je $Z=H3^K\pm E$ a $Z=u\cdot y$ s $u\nmid H$, $H=gu+h_0$. Pak
$y=g3^K+B$, kde blok $B$ nese periodické číslice $h_0/u$ (Lemma 2, 2⁻). Protože $H/u=\sum_e3^e/u$ pro řídké $H$, je i hlava $g$ součtem
posunutých kopií téhož periodického vzoru $1/u$. Číslo $y$ je tedy přesně $(H3^K\pm E)/u$, tj. „řídké číslo dělené $u$“.
(Q) chce: $\delta(u)+\delta(y)>\delta_{st}(H)+t_0$.

*Proč to dnešní metody nedají.*
- Jediná známá dolní mez pro $\delta(y)$ je přes ciferný součet (Věta W). Ciferný součet $y$ ale určuje dlouhý periodický
  blok ($\approx W/\mathrm{ord}_u3$), ne hlava. Dostaneme $\log_2W-O(\log\log W)$ bez vztahu k $\delta_{st}(H)$. To je
  Důsledek 5, s prahem exponenciálním v $\delta(a)$.
- Relativní mez by potřebovala strukturní větu pro čísla s *periodickým* blokem. Cestové věty (T0041 Věta 4, zde Věta 1)
  fungují jen pro bloky nul a dvojek, protože jen ty jsou stabilní vůči malým sčítancům *a* mají pevný tvar.
- Blok číslic $\rho/U$ je vůči krokům také uzavřený: součet ho nemění, součin s $v$ změní $\rho/U$ na zlomek se jmenovatelem
  $Uv$. Tak vzniká „racionální cesta“ bez mostů. Na jejím konci ale srovnáváme cenu bloku ($\approx\log_2W$) s cenou zbytků
  $H$ v soustavě se smíšeným základem $u_1,u_2,\dots$ a ta je jen $O(\log H)$. Naivní srovnání proto dává práh
  polynomiální v $a$, tedy horší.
- Pro řídké $H$ neznáme ani $\delta_{st}(H)$ lépe než $\log_2s(H)-\psi\le\delta_{st}(H)\le s(H)$. (Q) žádá srovnat dvě veličiny,
  z nichž ani jednu neumíme odhadnout jinak než přes ciferný součet.
- Sdílení pro periodické hlavy je skutečné: $R_m(3^K+1)$ (T0037, vyvrácení (BA)) a $a_m$ (T0040, T0041). Pro řídké hlavy ho
  data při malém $W$ také ukazují (F2), viz níže. Při velkém $W$ nevíme.

## Omezené $r$ (rozbor; opírá se jen o `PROVEN` Důsledek 5 z T0041)

Pro hlavu z rodiny je $\delta(a)\le s(a)=r+3$ (Horner). Důsledek 5 z T0041 dává afinní mez (a s (ii) i (L1\*)) pro $k\ge3\ell+4+2^{\delta(N)+2\psi(\delta(N))}$,
kde $\delta(N)<\delta(a)+2\le r+5$. Pro $r\le r_0$ je tedy práh $3\ell+2^{r_0+O(\log r_0)}$, lineární v $\ell$. Členů s
$r\le r_0$ a délkou $\le\ell$ je ale jen polynomiálně mnoho v $\ell$. Volba $r_0\asymp\log\log X$ dává $\exp(c(\log\log X)^2)$
nestabilních čísel do $X$. To je tvar R-0351 (`super_unstable`), tedy nic nového. Pro prvočíselné $a$ totéž plyne z Tvrzení 3: (Q) platí z
Věty W automaticky s $T=2^{\delta(a)+O(\log\delta(a))}$. Pro složené $a$ to neplatí, protože dělitel může mít $\delta_{st}$ mnohem
větší než $\delta(a)$, například $3^{3m}+1=(3^m+1)(3^{2m}-3^m+1)$. Krok 4 zadání (omezené $r$) proto **nedává nový výsledek**. Konstantní $\kappa$
v (RA)/(RP) pro omezené $r$ je triviální ($\kappa=O(r)$ z Věty W, T0041) a k mocninnému počtu nevede.

## Data

Tabulka $C(n)$ pro $n\le4\cdot10^9$ (EXP-0011, SHA-256 v `experiments/`). Všechny skripty jen čtou tabulku přes `numpy.memmap`.

**Test T47 (předregistrovaný, `t47.py` → `t47.txt`, 3 s).** Bylo 2582 hlav z rodiny `fama` (224 prvočísel), max
$\delta_{st}^{obs}=8{,}0$.

| předpověď | výsledek | údaje |
|---|---|---|
| (F1) $\min D\ge-3$ | **platí** (na hraně: $-3+7\cdot10^{-10}$) | 90 544 trojic, minimum pro $H=16140827$, $K=5$, $c=1$, $W=4$ |
| (F2) pásma neklesají o víc než 1 | **neplatí** | minima $-0{,}585$, $-1{,}807$, $-2{,}322$, $-3{,}000$ v pásmech $[1,2)$ až $[4,\infty)$ |
| (F2′) totéž v režimu definice | **platí** | jen pásma $[1,2)$, $[2,3)$ ($n=224$, $78$): $-0{,}459$, $-1{,}170$; pásmo $[3,4)$ má jen 28 trojic (vyřazeno pravidlem $\ge50$) a minimum $-1{,}585<m_0-1$ |
| (F3) $\min E\ge-3$ | **neplatí** (na hraně: $-3-4{,}9\cdot10^{-9}$) | 43 990 rozkladů, minimum pro $H=5315177$, $\beta=6$, $L=7$, $u=4$, $W=4$ |

Podle předregistrace: F1 svědčí pro (RA) s $\kappa=3$ v rozsahu tabulky. F3 ho pro (RP) *nepotvrzuje*, je to hrana, ne
vyvrácení, protože $E_{obs}\le E$. Porušení F2 je známka sdílení: při malém $W$ může být $\delta(H3^K-c)$ menší než
$\delta_{st}(H)$. Stejně dopadl test P2 v T0041 (pokles 0,70). Tady je pokles 2,4.

**Dodatečná kontrola (nepředregistrovaná, `t47_confound.py` → `t47_confound.txt`).** Ověřili jsme, zda pokles nezpůsobuje
hrubý odhad $\delta_{st}^{obs}$ u velkých hlav (málo posunů $j$). Pro hlavy s $\ge9$ posuny se $\delta_{st}^{obs}$ v posledních
třech posunech už nemění (posun 0,000). Minima pásem přesto klesají ($-0{,}585$, $-1{,}807$, $-2{,}322$, $-2{,}807$). Artefakt odhadu je proto
nepravděpodobný. Stabilita v posledních třech posunech ho ale nevylučuje, protože $\delta_{st}^{obs}$ je jen horní odhad. Pravděpodobně
jde o skutečné sdílení při $W\le18$ (`OBSERVATION`). (Zeslabeno po oponentuře, původně „není artefakt“.)

**Průzkum mostů (nepředregistrovaný, `explore.py` → `explore.txt`).** Pro nejhorší trojice T47 sleduje optimální cestu.
Ve všech pěti případech končí v (P⁻) s malým $u$ (2, 4, 5, 8, …, 64). Jednou předtím třikrát podědí faktor 2
($20504\to10252\to5126\to2563$). Je to tentýž typ konce jako ve Větě 1. Všech pět případů ale leží mimo její
předpoklad $W_c\ge2\delta+6$, takže to Větu nepodporuje (`OBSERVATION`).

**Kontrola Věty 1 (`check_path.py` → `check_path.txt`, 5 s, seed 4747).** Bylo 950 losování čísel $Y=H3^K-c$ s vracením
($H\le400$, $c\le40$, $W_c\ge2\delta(Y)+6$). Oponent zjistil, že jde jen o 234 různých trojic $(H,K,c)$ a 147 různých čísel; 54 trojic má
$H=1$ (triviální konec F). K tomu 2850 náhodných cest po těsných krocích, kontrolovaný tvar uzlů, (a), (b), (c), mez
$x\le2\cdot3^{\delta/3}$ a typ konce. (d) a (e) skript nekontroluje, ačkoli to jeho docstring tvrdil (opraveno). Žádné porušení.
**Úplná kontrola oponenta** (`red-team/vt1_dfs.py`): všechny kořeny s $2\le H\le1500$, $c\le81$, $W_c\ge2\delta+6$ (219 kořenů),
všechny těsné cesty, kontrola tvaru, (a)–(c) a (e): 0 porušení. Zátěžový běh mimo předpoklad ($W_c\ge\delta+2$, 83 146 kořenů)
také 0 porušení. Je to `COMPUTATIONALLY VERIFIED` sanity check v malém rozsahu. Věta sama je `PROVEN`.

## Překážka a doporučení

**Přesná překážka.** Podmíněný lineární práh pro (L1\*), a s ním mocninný počet nestabilních čísel (H-0013), závisí (vedle
předpokladu (ii) o $F(a,b)$ a polynomiálního podílu dobrých členů rodiny, který je v T0041 také otevřený) jen na (Q)$(a;t_0,T)$: součinový most přes dlouhý blok (číslo „řídká hlava děleno $u$“) musí stát víc než $\delta_{st}$ hlavy plus
konstanta. Součtové mosty a dno jsou vyřízené (T0041 Věta 4, Věta 1 zde). Pro prvočíselné hlavy jde o celočíselné tvrzení
Tvrzení 3 (c).

**Doporučení: opustit.** Je to třetí střet se stejnou překážkou bez nové metody: v T0037 §4 aditivita přes bloky, v T0041
(RA)/(RP) a teď (Q). Podle pravidel smyčky by se směr měl opustit. Dnešní dolní meze (Věta W, pokrytí, cesty) jsou slepé ke
struktuře hlavy uvnitř periodického bloku. Znovu otevřít to má smysl jen s novou dolní mezí pro čísla s periodickým blokem
*relativně* k hlavě. Kandidát je „racionální cesta“ z rozboru, ale naivní verze dává horší práh. Zapsáno do
`research/failed-approaches.md`.

## Jak reprodukovat

Z kořene repozitáře, větev `research/loop`, skripty v commitu 4b6b5ac (oprava docstringu `check_path.py` později); tabulka EXP-0011 (`cost.bin`, 4 GB, regenerace podle `experiments/EXP-0011*`):

```bash
(cd lean && lake build && lake env lean scripts/CheckAxioms.lean | tail -5)
python3 research/atlas2/T0047-sparse-RA/t47.py <cesta>/cost.bin            # T47, 3 s
python3 research/atlas2/T0047-sparse-RA/t47_confound.py <cesta>/cost.bin   # 2 s
python3 research/atlas2/T0047-sparse-RA/check_path.py <cesta>/cost.bin 3000   # 5 s
python3 research/atlas2/T0047-sparse-RA/explore.py <cesta>/cost.bin 16140827 5 1 20504 7 8 2225 10 25 767 14 7 281 10 1
```

Prostředí: 4vláknový Xeon 2,1 GHz, 15 GB RAM, Python 3.13 + numpy, Lean 4.35.0. Vše dohromady pod 1 CPU-min.

## Co ověřeno a co ne

- `FORMALLY VERIFIED`: Lemma 2⁻ a kroky Věty 1, tedy `sum_neg`, `prod_inherit_neg`, `pow_inherit_neg`, `prod_block_neg`,
  `prod_bridge_neg` (`lean/IntegerComplexity/Atlas2/TwoBlock.lean`). Axiomy jsou jen `propext`, `Classical.choice` a
  `Quot.sound` (některé jen podmnožina), bez `sorry` a `native_decide`. Build má 43 jobů.
- `PROVEN` (papírový důkaz, neformalizováno): Věta 1 (cesta, odhady (a)–(e)), Důsledek 2, Věta 6′, Tvrzení 3. Vše je
  podmíněné předpokladem (Q) resp. (RP⁻), kromě Věty 1 a Lemmatu 2⁻, které jsou bezpodmínečné.
- `COMPUTATIONALLY VERIFIED` (sanity check): Věta 1 na všech těsných cestách z 219 kořenů (oponent, `red-team/vt1_dfs.py`) a na náhodných cestách z 234 trojic (`check_path.py`).
- `OBSERVATION`: sdílení při malém $W$ (F2 a dodatečná kontrola); mosty v datech mají malé $u$.
- Předregistrovaný test T47: F1 a F2′ platí, F2 a F3 neplatí (F3 o $10^{-9}$).
- Rozbor (ne tvrzení): racionální cesty, omezené $r$ (opírá se o `PROVEN` Důsledek 5), proč Věta W nestačí.
- **Nedokázáno:** (RA), (RP), (RP⁻) ani (Q) pro žádnou řídkou hlavu s neomezeným $\delta_{st}$. Ani vyvrácení.
- Neformalizováno: celá cesta Věty 1 (formalizované jsou jen kroky), Věta 6′.

## Návrh dalšího kroku

1. Uzavřít relativní aditivitu jako slepou cestu k H-0013 (viz výše). RQ-17 přeformulovat na (Q).
2. Pokračovat produktivními směry: **T0048** (horní mez $K\le g(\delta_{st})$) a **$r$ faktorů** z T0046 (kvazipolynomiální
   nepodmíněná dolní mez pro $K$). Druhé je kandidát na vlastní úkol, až bude fronta prázdná.
3. Kdyby se směr někdy znovu otevíral: nejdřív dokázat aspoň Tvrzení 3 (c) pro jedinou rodinu prvočíselných hlav s
   $\delta(a)\to\infty$, nebo najít protipříklad typu $a_m$ mezi řídkými hlavami. Čísla jsou ale mimo dosah tabulky.

## Oponentura

Nezávislá kontrola v odděleném kontextu (AI, týž model), `red-team/phase1.md` psaný před čtením této poznámky a
`red-team/phase2.md` po něm. **Verdikt: správně s opravami**, bez nálezů MAJOR.
- Oponent sám zrekonstruoval Větu 1, Lemma 2⁻, Důsledek 2, Větu 6′ a Tvrzení 3 (a), (c); všechno platí. Konstanty mají
  rezervu: 0,72 lze nahradit 0,646, pokles 0,93 je ve skutečnosti aspoň 0,977 a (e) platí s $-1$ místo $-2$.
- Lean: build 43 jobů, axiomy standardní, nic zakázaného. Hypotézy jsou splnitelné (`red-team/Nonvacuous.lean`).
- T47 odpovídá předregistraci a všechny výstupy se reprodukují přesně. Novost je formulovaná opatrně. Verdikt C a
  doporučení opustit jsou poctivé.

## Oprava po oponentuře

| # | nález | oprava |
|---|---|---|
| 1 | Prvočíselná věta v článku a ve Verdiktu 4 bez režimu je nepravdivá (`red-team/prime_scan.py`: tisíce protipříkladů při malém $W$) | režim (Q) doplněn ve Verdiktu 4, v článku, v RQ-17 |
| 2 | „není artefakt“ tvrdí příliš | zeslabeno na „nepravděpodobný artefakt“ (Verdikt 5, Data, R-0380); log opraven novým zápisem |
| 3 | „závisí jen na (Q)“ přehlíží (ii) a podíl dobrých členů | doplněno v „Překážce“ a za Tvrzením 3 |
| 4 | sanity check Věty 1 je menší, než se psalo; (d), (e) se nekontrolovaly | popis opraven, docstring opraven, citována úplná kontrola oponenta (219 kořenů, 0 porušení), R-0378 |
| 5 | F1 a F3 jsou tatáž hrana, popsaná nesymetricky | přesné hodnoty v tabulce a ve Verdiktu, R-0380, RQ-17 (i F2′) |
| 6 | Důsledek 2: $\theta(W_m)\le\theta(W_c)$ bez zdůvodnění | nahrazeno argumentem přes $f(W)=\log_2W-\theta(W)$; závěr beze změny |
| 7 | tři drobnosti ve Větě 1 (nerovnost pro $W_i$, $x/y\le6/243$, $W_i\ge5$) | opraveno |
| 8 | „(RA) plyne z (RP⁻)“ bez kvalifikace | doplněn režim a $\kappa'=\max(\kappa+1,5)$ (Verdikt 3, RQ-17, článek) |
| 9 | F2′: vyřazené pásmo $[3,4)$ | uvedeno v tabulce a ve Verdiktu |
| 10 | omezené $r$: Důsledek 5 dává afinní mez; „(Q) automaticky“ jen pro prvočíselné $a$ | opraveno |
| 11 | průzkum mostů leží mimo předpoklad Věty 1 | uvedeno |
| 12 | chybí commit v reprodukci | doplněn 4b6b5ac |
| 13 | připsání Leanu v článku a ve Verdiktu 1 | upřesněno: Lean jen algebraické kroky, předpoklad $W_c\ge2D+6$ |
| 14 | `failed-approaches.md` uvádí heuristiky jako fakta | přeformulováno jako rozbor |
| 15 | drobnosti: 0,1ℓ → 0,09ℓ; R-0378 doplněno $2\le x\le y$; docstring Leanu | opraveno. PREREG (formulace rodiny) se jako předregistrace nemění: testovaná rodina je ta ze skriptu (`fama es l`) |
