# T0049 red team · fáze 1 (naslepo, před čtením README.md)

Přečteno: `NOTES.md`, docstringy `drec.py` (a hlavičky `runs.py`, `chains.py`, `zfull_r.py`, `lemmaR.py`), z T0046 oddíly
„Věta 1: konstrukce“ a „Věta 1: důkaz“ (hlavně (C), `zfull`, `blockA5`). Zadání úkolu k dispozici nebylo. README.md T0049
jsem v této fázi nečetl.

## Moje rekonstrukce D-rekurence (kontrola kódování)

Cesta z hlavy $a=\prod_k a_k$ s offsetem $x$, $3^ix=Ua+1$, odloupne $x=T_1+3^{v_1}A_{R_1}y_1$, pak
$y_1=T_2+3^{v_2}A_{R_2}y_2$, … a nakonec skončí v hlavě $A_{R_{p+1}}$ (zbytek) s offsetem $y_p$. Položím
$i_0=i$, $i_t=i_{t-1}+v_t$ a $D_t:=U\,A_{[r]\setminus P_t}-3^{i_t}y_t$. Dosazením:
$3^{i_{t-1}}T_t=A_{R_t}D_t-D_{t-1}$ s $D_0=-1$, a z poslední rovnice $T_{p+1}=y_p$, $D_{p+1}=U$. Odtud:

- $D_t\le U A_{[r]\setminus P_t}$ (protože $y_t\ge0$) a také $D_t\le A_{R_{t+1}}D_{t+1}$ (z $T_{t+1}\ge0$);
- $D_t\ge1$ pro $1\le t\le p$: $D_t\le0$ by dalo $A_{R_t}D_t-D_{t-1}<0$ nebo (pro $t=1$, $D_1=0$) $3^{i_0}T_1=1$ s $i_0\ge1$.
  Pro $t\ge2$ a $D_t=0$ je $T_t=-D_{t-1}/3^{i_{t-1}}<0$. Tedy $D_t\ge1$ je důsledek, ne předpoklad. Dobře.
- cena cesty v cifrách je $\sum_t s(T_t)$ (poslední člen $s(y_p)$ je cena zastavení), hlavy stojí $\sum_t C(A_{R_t})$;
  $\mathrm{def}(R)$ odpovídá ztrátě dolní meze $C_*(A_R)\ge\sum_{k\in R}C_*(a_k)-\mathrm{def}(R)$ (analog (A)(i) v T0046,
  kde $\mathrm{def}(\{1,2\})=q_2$).

Kódování tedy pokrývá cesty, které z hlavy odlupují **jen součiny seedů** a mezi tím nedělají nic jiného. Posuny
($u=1$), přičítání a odloupnutí faktoru, který není podsoučinem seedů, musí pokrýt relativní okraj (obdoba
`prod_head` pro $r$ činitelů a pro každou mezihlavu $A_{\text{zbytek}}$). To se v T0049 podle všeho nedokazuje a
v T0046 to pro $r=2$ stálo neexplicitní práh $\ell_2$. Bez toho je (N) jen ciferná část dolní meze. Odhaduji, že
README to musí výslovně říct (viz bod (c)).

## (a) Proč je (N) těžká pro vnitřní běhy

Vnitřní běh: skupina $R_t$ se odloupne, dokud v hlavě zbývá seed $k\notin P_t$ s $k>\min R_t$. Pak

1. **$D_t$ je dlouhé.** Jediná horní mez je $D_t\le UA_{[r]\setminus P_t}$ a ta obsahuje $3^{\ell_k}$ s $\ell_k\gg\ell_{\min R_t}$.
   Násobení $A_{R_t}D_t=\sum_{I\subseteq R_t}3^{\ell(I)}c_{R_t\setminus I}D_t$ pak skládá bloky délky $\approx\ell_k$
   posunuté jen o $\ell(I)$, takže se překrývají a přenosy ciferný součet snižují. Krok „Krátkost“ z Věty T padá.
2. **Multiplikativní krok neplatí ani přibližně.** Telescop ve Větě T potřebuje $s(A_{R_t}D_t)\ge s(D_t)+\sigma(R_t)$.
   Pro dlouhé $D$ to hrubě selže: pro $\beta=\sum_{j<m}(-c_1)^j3^{(m-1-j)\ell_1}$ (kladné, pokud $c_1<3^{\ell_1}$) je
   $a_1\beta=3^{m\ell_1}+(-1)^{m-1}c_1^m$, pro liché $m$ tedy s ciferným součtem $1+s(c_1^m)$, zatímco $s(\beta)$ je řádově
   $m\ell_1$. Cena se tím neztratí, jen se přesune do dalšího $T_{t+1}$: rovnice $t+1$ musí $\beta$ „odečíst“ a
   $s(T_{t+1})\gtrsim s(\beta)-\dots$. Lokální (krokový) argument to ale nevidí. Potřebuje se globální argument přes
   celý běh (jako `zfull` v T0046 pro (δ1b), kde se pracuje se $Z=T+3^va_1T_1$ najednou). Ten v T0046 platil daň
   $s(a_1T_1)\le(1+2q_1)s(T_1)$, odtud podmínka $q_2\ge2q_1+1$.
3. **Výpůjčky při odečtení $D_{t-1}$.** Ani při čistém $D_t$ není $D_{t-1}=A_{R_t}D_t-3^{i}T_t$ nutně „čisté“: odečtení
   může přes hranici bloku vytvořit dlouhé řetězy dvojek (to je přesně výpůjčkový případ `blockA5` v T0046). Dvojky
   zvyšují $s(T_t)$, takže by měly pomáhat, ale nekontrolované výpůjčky ničí strukturu $D_{t-1}$ pro další krok.
4. **$+1$ v $t=1$.** Pro vnitřní $R_1$ je $D_1$ dlouhé, dolní blok $c_{R_1}D_1+1$ už není oddělený od vyšších bloků
   a argument „dělitelnost $3^{i_0}$ jen v dolním bloku, $+1$ nepřenáší“ neplatí bez další struktury.

## (b) Kontrola Lemmatu R a Věty T v NOTES.md

**Lemma R: správně.** Skládání $3^e\mapsto3^{e\bmod qL}$ zachovává třídu modulo $3^{qL}-1$ a nezvětšuje součet cifer
(normalizace jen přenáší). Při hodnotě $\ge3^{qL}$ hodnota ostře klesá, takže proces skončí, a díky kladnosti
skončí v $F\in[1,3^{qL}-1]$. Z $c\mid3^{qL}-1$ plyne $c\mid F$, tedy $F=cD'$, $1\le D'\le3^L-1$ a bloky
$3^{jL}D'$ se nepřekrývají. Pro $2R$: $3^L-1$ je sudé, tedy $2R\mid3^{qL}-1$, $F=R\cdot(2D'')$ s $2D''<3^L$ a
$s(2D'')\equiv2D''\equiv0\pmod2$. Drobnosti: (i) mělo by být výslovně řečeno, že $F\neq0$, protože skládání zachovává
kladnost; (ii) jde o standardní fakt (ciferné součty násobků $(b^{qL}-1)/(b^L-1)$, folklór). Nesmí se prezentovat
jako nový. Numerická kontrola `lemmaR.py` je jen sanity check.

**Věta T: v podstatě správně, menší mezery.**
- *Krátkost:* $c_JD_t\le c_{[r]}U\cdot A_{\text{dolní}}<3^h\cdot2^{r}3^{\sum_{k<m}\ell_k}$, $m=\min R_t$. To je
  $<3^{\ell_m}$ díky $\ell_m\ge2\sum_{k<m}\ell_k+2h+2n+g$ (pro $m=1$ stačí $c_JU<3^h\le3^{\ell_1}$). Rozestup úrovní
  $\ell(I)$, $I\subseteq R_t$: pro $k=\max(I\triangle I')$ je rozdíl $\ge\ell_k-\sum_{j<k}\ell_j\ge\ell_m$ (a pro
  $k=m$ přesně $\ell_m$). Bloky délky $<\ell_m$ se tedy nepřekrývají. **OK.**
- *Krok* pro $D_{t-1}\ge1$: subaditivita, OK. Pro $t=1$: vyšší bloky leží na pozicích $\ge\ell_m\ge\ell_1\ge h\ge i_0$,
  tedy $3^{i_0}$ dělí dolní blok. Ten je $<3^{\ell_m}$ i po přičtení 1, protože rezerva je obrovská (ostrou nerovnost
  $c_{R_1}D_1+1<3^{\ell_m}$ by bylo dobré napsat, z $c_{R_1}D_1<3^{\ell_m}$ samo neplyne). **OK.**
- *Teleskop:* členy $J=\emptyset$ dávají $s(U)-s(D_0)$, pro $D_0=-1$ se $s(D_1)$ bere z rozkladu $T_1$. **OK.**
- *(ii):* $\sum_{k\in R}\sigma_k=\mathrm{def}(R)+\sigma_{\min R}$. **OK.** Mezery: (1) součet
  „$\sum_{t\ge1,(t,|R_t|)\ne(1,1)}\sigma_{\min R_t}$“ zahrnuje i $t=p+1$ s prázdným zbytkem, kde je $\sigma_{\min\emptyset}$
  nedefinované. Mělo by tam být „přes neprázdné $R_t$“. (2) Případ $p=0$ (hned stop, (α) z T0046) se do rámce vejde
  ($R_1$ = zbytek), ale formulace „$D_1..D_p\ge1$“ a „$R_{p+1}$ = zbytek“ ho nerozlišuje. Stálo by za to říct, že $p\ge1$,
  nebo $p=0$ ošetřit zvlášť. (3) Štítek `PROVEN` s poznámkou „kontrola jen AI“: podle CLAUDE.md §4 je `PROVEN` „proof
  written in the repo … checked“. Důkaz je v repu, ale je to pracovní soubor „nejsou výsledek“. Pokud README Větu T
  převezme jako `PROVEN`, důkaz má být v README (nebo odkázaný) a red team ho má zkontrolovat (to dělám zde: souhlasím).
- Věta T opravdu nepotřebuje podmínku na $q_k$. Užívá jen Lemma R (singletony) a krátkost. Je to „triviální“ část
  problému (top-down = každý krok má krátké $D_t$).

## (c) Co čekám od nové poznámky a co se může pokazit

Čekám pokus pokrýt vnitřní běhy. Buď (1) podmínkou na $q$ (obdoba $q_2\ge2q_1+1$, např.
$q_{k+1}\ge2\sigma$-součet předchozích), nebo (2) strukturní větou pro „čisté“ řetězce, kde je každé $D_t$ součtem
nepřekrývajících se bloků na úrovních $\ell(J)$, $J\subseteq[r]\setminus P_t$, a pak (3) rozborem, co zbývá
(výpůjčky). Rizika, která budu ve fázi 2 hlídat:

1. **Překryvy úrovní.** V $A_{R_t}D_t$ jsou úrovně $\ell(I)+\ell(J)$ s disjunktními $I,J$, tedy násobnost $\le1$.
   Násobnost 2 se objeví, pokud se definice čistoty nevztahuje jen k $[r]\setminus P_t$ (např. srovnání úrovní
   $D_{t-1}$ s úrovněmi $A_{R_t}D_t$). Pro součty $\sum m_k\ell_k$, $m_k\in\{0,1,2\}$, je rozestup pro nejvyšší rozdílný
   index $K\ge2$ aspoň $\ell_K-2\sum_{k<K}\ell_k\ge2h+2n+g$ a pro $K=1$ aspoň $\ell_1$. Potřebuje se tedy
   $\ell_1\ge2h+2n+g$ (u `drec.setup` platí rovností). Při násobnosti 3 by rozestup nestačil.
2. **Šířka bloku vs. rozestup.** Bloky $c_JD$ mají délku až $h+(\text{délka bloku }D)$. Pokud „čistota“ dovolí bloky
   délky $\lambda$, součin s $c_J$ má délku $\lambda+h$ a musí se vejít pod rozestup. Hranice $\lambda$ musí být
   konzistentní (odhaduji $\lambda\approx h+2n+g$ nebo méně).
3. **$+1$ v $t=1$** u vnitřního $R_1$ (viz (a)4). Funguje jen tehdy, když je nejnižší blok $A_{R_1}D_1$ oddělený a $<3^{\ell_1}$.
4. **Výpůjčky.** Čistota $D_{t-1}$ není zděděná z čistoty $D_t$. Výsledek „pro čisté řetězce“ je proto podmíněný a je
   potřeba ověřit, že poznámka nenaznačuje, že čisté řetězce jsou „typické“ nebo „jediné nebezpečné“.
5. **Kódování všech cest.** (N) je jen ciferná část. Relativní okraj pro všechny mezihlavy (jiné rozklady, posuny,
   přičítání) se musí zvlášť dokázat nebo jasně označit jako předpoklad. Bez toho nelze tvrdit nic o $K$.
6. **Sílu numeriky:** vzorkovač v `drec.py` bere $D_{t-1}$ jako podmnožinu „oken“ $A_{R_t}D_t$ plus nízké cifry. Tím
   generuje převážně řetězce **bez výpůjček** (odebraná část je $T_t$, zachovaná část je část cifer), tedy skoro čisté.
   Adversariální $D_t$ typu $\beta$ z (a)2 takový vzorkovač nenajde. „0 porušení“ z něj je slabý důkaz.
7. **Štítky.** Lemma R je folklór, Věta T je přímočará. Cokoli o $K$ (kvazipolynomiální/exponenciální růst) je bez
   vnitřních běhů a bez relativního okraje jen rozbor, ne tvrzení.
