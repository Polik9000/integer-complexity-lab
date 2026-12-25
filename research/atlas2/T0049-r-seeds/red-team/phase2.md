# T0049 red team · fáze 2 (po přečtení README.md)

Nezávislý oponent (čerstvý kontext, stejný model). Nic necommitováno, mimo `red-team/` nic neměněno.

## Verdikt: **correct with fixes** (správně s opravami)

- **Lemma O** je správně. Ověřil jsem ho i nezávislým testerem (vyčerpávajícím i adversariálním). Je to ale okamžitý
  důsledek Kummerovy identity pro přenosy, takže ho nelze označovat za „nové“ (nález 5).
- **Věta C** je v podobě z README dokázaná **chybně**. Krok „Nepřekrývání“ neplatí pro definici čistoty, kde uzly $K$
  probíhají *všechny* podmnožiny $[r]$: různé dvojice $(J,K)$ mohou padnout na stejnou úroveň. Po zúžení definice na
  uzly $K\subseteq S_t=[r]\setminus P_t$ je důkaz správný a numericky ostrý (rezerva 0, žádné porušení). Štítek `PROVEN`
  tedy platí jen pro zúženou verzi (nález 1). Široká verze numericky drží, ale je nedokázaná.
- **Oddíl „Co zbývá“ je nepřesný.** Podmínka (P) je pro (N) postačující, ale **sama neplatí**: explicitní platný řetězec
  ji porušuje, přičemž (N) v něm platí s velkou rezervou (nález 3). „Redukce (N) na případ výpůjček“ dokázaná není,
  protože nepokrytá třída je širší (nález 4).
- Data se reprodukují přesně. `adv.py` ale prakticky navštěvuje jen řetězce, které už pokrývá Věta C (nález 7).
  Tvrzení „0 porušení pro $r\le4$“ u `drec.txt` neodpovídá výstupu: běh pro $r=4$ skončil na časovém limitu bez
  výsledku (nález 6).

Žádný nález nevyvrací tvrzení, které by po opravách zůstalo `PROVEN`. Proto „correct with fixes“, ne „serious problems“.
Věta C ale nesmí jít do `RESULTS.md` jako `PROVEN`, dokud se neopraví definice (nález 1).

## Srovnání s fází 1

V `phase1.md` jsem předpověděl tato rizika: (1) násobnost úrovní 2 při čistotě vůči celému $[r]$, (2) výpůjčky,
(3) $+1$ v $t=1$, (4) pokrytí cest relativním okrajem, (5) slabou numeriku. Dopadlo to takto: (1) se potvrdilo jinak,
než jsem čekal. Rozestup multimnožin README spočítalo správně, ale zobrazení $(J,K)\mapsto J\uplus K$ není prosté.
(3) je ve Větě C v pořádku, chyba je jen v hraničním případě v Poznámce. (4) README poctivě uvádí jako nezačaté
(`prod_head`, `F_two_lower` pro $r$ seedů). (5) se potvrdilo (instrumentace `adv.py`).

## Kontrola po bodech zadání

### 1. Lemma O
Tvrzení i důkaz jsou správně. Rovnice pro interval sedí:
$s_P(y)+s_P(z)=s_P(x)+2\sum_{\alpha<g<\beta}c_g+3c_\beta-c_\alpha$. Případy mezery ($c_\beta=1$: přenos projde celou
mezerou; $c_\beta=0$: nuly až do první nenulové $z_{g_0}$, pak $y_g=2-z_g$) i sčítání (mezera mezi intervaly dá
$2c_\beta\ge0$, spodní mezera vyruší $-c_\alpha$) jsou správně. U horní mezery chybí věta: $y,z\le x<3^{\beta_{\rm last}}$,
takže $c_{\beta_{\rm last}}=0$ (NIT).
**Kratší důkaz.** Sečtení $y_g+z_g+c_g=x_g+3c_{g+1}$ přes všechna $g$ dá $s(y)+s(z)=s(x)+2C$, kde $C$ je počet
přenosů (Kummer/Legendre: $C=v_3\binom{x}{z}$). Pro $g\notin W$ je $x_g=0$, takže každá nenulová $z_g$ vynutí přenos
z pozice $g$, tedy $2C\ge\sum_{g\notin W,\,z_g\ne0}2$. Odtud
$s(y)\ge s(x)-s_W(z)+\sum_{g\notin W,z_g\ne0}(2-z_g)$, což je přesně Lemma O.
**Test:** `my_lemmaO.py` vyčerpávajícím způsobem prošel všechna $x<3^6$, $z\le x$ a všechny nadmnožiny
$W\supseteq\mathrm{supp}(x)$ uvnitř $[0,\mathrm{top}(x)+3)$, celkem 8 017 627 trojic. K tomu 200 000 adversariálních
vstupů: dlouhé běhy dvojek v $z$, řídké $x$, $z$ těsně pod $x$, $W$ s pozicemi nad vrcholem $x$. Porušení 0, minimální
rezerva 0. Současně se kontroluje Kummerova identita.

### 2. Věta C
- Rozestup úrovní multimnožin s násobností $\le2$ je správně: pro nejvyšší index $k$ s rozdílnou násobností je rozdíl
  $\ge\ell_k-2\sum_{j<k}\ell_j\ge2h+2n+g$ ($k\ge2$). Při rozdílu jen v indexu 1 je rozdíl $\ge\ell_1\ge2h+2n+g$.
  Předpoklad $\ell_1\ge2h+2n+g$ už plyne ze superrůstu pro $k=1$ (NIT).
- **Chyba:** z rozestupu *různých* multimnožin neplyne nepřekrývání kusů, protože různé dvojice $(J,K)$ dávají stejnou
  multimnožinu, kdykoli $K\cap R\ne\emptyset$. Příklad: $(J=\{k\},K=K_0)$ a $(J=\emptyset,K=K_0\cup\{k\})$ pro $k\in R$,
  $k\notin K_0$. Oba kusy leží na úrovni $\ell(K_0)+\ell_k$ a sčítají se s přenosem. Explicitně
  (`collision_example.py`): $n=2$, $q=(1,3)$, $\ell_1=22$, $\lambda=15$, $R=\{1\}$, $D=3^{22}+(3^{14}-2)$ (uzly $\{1\}$
  a $\emptyset$). Pak $s(a_1D)=30<s(D)+\sigma_1N(D)=32$. Náhodně (`my_vetaC.py`, část A) vychází deficit až $-14$.
- Pro uzly $K\subseteq S_t$ (dosud neodloupnuté seedy) je $J\cap K=\emptyset$, úroveň $\ell(J\cup K)$ určuje dvojici
  jednoznačně ($J=(J\cup K)\cap R_t$) a důkaz je správný. Mez $c_{[r]}<3^h$, kusy $<3^{\lambda+h}=3^{2h+2n+g-1}$,
  krok $t=1$ (nejnižší kus $B$, ostatní na pozicích $\ge\ell_1>h\ge i_0$, $B<3^{\lambda+h}+1\le3^{\ell_1}$,
  $D_1^{(\emptyset)}\ne0$), sčítání, silná forma i odvození (N) pro $r\ge2$ jsem prošel a souhlasí.
- Identita $s(c_JU)=n\prod_{k\in J}\sigma_k$ platí. Zdůvodnění „cifry $c_J$ leží na násobcích $n$“ ale nestačí. Je
  potřeba dodat, že nenulové cifry $c_J$ leží na *různých* pozicích $n\sum_{k\in J}j_kQ_{k-1}$ (smíšená soustava,
  $j_k<q_k$), mají hodnotu 1 nebo 2 (bez přenosů) a bloky $d\cdot U$ délky $n$ se nepřekrývají. Ověřeno
  (`extra_checks.py` (a)): 2048 případů, 0 chyb.

### 3. Poznámka (kombinace s Větou T)
Pro $t\ge2$ je krok správný. Úrovně $\ell(I)$, $I\subseteq R_t$, mají rozestup $\ge\ell_{\min R_t}$ (pro
$k=\max(I\triangle I')$ je to $\ge\ell_k-\sum_{j\in R_t,j<k}\ell_j\ge\ell_{\min R_t}$) a bloky jsou $<3^{\ell_{\min R_t}}$,
takže se nepřekrývají. **V $t=1$ je hraniční případ:** z $c_{R_1}D_1<3^{\ell_{\min}}$ neplyne
$c_{R_1}D_1+1<3^{\ell_{\min}}$. Příklad (`collision_example.py`): $n=1$, $q=(1,1,1)$, tedy $c_2=1$, $R_1=\{2\}$,
$D_1=3^{30}-1$. Pak $T_1=3^{59}$, $s(T_1)=1$, zatímco krok tvrdí $\ge s(D_1)+1=61$. V Krátkosti Věty T to nevadí
(rezerva je obrovská), v Poznámce ano. (N) pro takové řetězce podle mých úvah platí (horní výpůjčka v $T_2$), důkazový
krok ale neplatí.

### 4. Nezávislý numerický test Věty C (`my_vetaC.py`, 1500 pokusů na pořadí pro $r=2$, 500 pro $r=3$)
Řetězce jsem konstruoval shora: $D_{t-1}$ je čisté z konstrukce (okna $E_t$ celá, oříznutá, náhodná, bloky dvojek, nuly),
nízké cifry dorovnané podle kongruence a $1\le D_{t-1}\le E_t$. Testoval jsem všechna pořadí včetně vnitřních běhů a
**přesný vzorec Věty C**, silnou formu a (N). Nastavení: $(n,q)=(2,(1,1)),(2,(1,3)),(2,(2,1)),(1,(1,1,1)),(2,(1,3,7)),(1,(1,2,2))$,
$g=6$.
- Zúžená definice ($K\subseteq S_t$): **0 porušení, minimální rezerva vzorce 0** ve všech šesti nastaveních. Vzorec je
  ostrý (např. `1|2`, `1|2|3`, `1/23`). Minimum (N) je 0 pro $q=(1,1)$, pořadí `1|2`.
- Široká definice (README) i s cílenými kolizními kusy: 0 porušení vzorce. Řetězce, kde opravdu nastane kolize, mají
  rezervu $\ge36$ (`extra_checks.py` (b): 873–2414 takových řetězců na nastavení, minima 52, 82, 36, 62). Uzel mimo
  $S_t$ totiž vynutí výpůjčku přes dlouhou mezeru. Široká verze proto vypadá pravdivá, chybí jí ale důkaz.

### 5. Data
- `lemmaO.py 200000 49`: výstup je **identický** s `lemmaO.txt` (3 s; README uvádí 10 s).
- `CASES=… adv.py . 30 3000 11`: výstup je **identický** s `adv.txt` (66 s).
- **Instrumentace** (`adv_instr.py`, stejné hledání, 10 restartů × 3000 kroků, $q=(1,1),(1,3),(1,1,1),(2,2,2)$): ze všech
  přijatých stavů bylo 2262 hodnot $D_t$ čistých ve zúženém smyslu (tedy ve třídě, kterou už pokrývá Věta C). Jen 59 jich
  bylo „jiných“, všechny pro $q=(2,2,2)$, s nejvýš 2 nenulovými ciframi mimo okna a bez běhu dvojek delšího než 1. Výpůjčkové
  bloky `adv.py` **nikdy** nevytvořil. Pro otevřený případ je tedy jeho síla nulová.
- **Přesný test pro $r=2$** (`exact_r2.py`, číslicové DP přes *všechna* $D_1$ včetně výpůjček, porovnané s hrubou silou na
  malých vstupech): pro $q_1=1$, $q_2\le4$, $n\le2$, $g\le2$ platí (N) pro vnitřní pořadí `1/2` i `1|2` bez výjimky.
  Rezerva 0 vyšla pro $(n,q)=(1,(1,1))$ `1/2` a pro $(2,(1,1))$ `1|2`. Ve všech těchto instancích podmínky T0046
  neplatí. To je skutečná (konečná, jedna implementace) podpora hypotézy „podmínky T0046 nejsou pro ciferný krok
  potřeba“, kterou `adv.py` nedává.

### 6. Overclaiming
- Outcome B je přiměřený. „Co by z (N) plynulo“ je označeno „rozbor, neověřeno… Ani jedno netvrdíme“, to je v pořádku.
  Exponent ale nesedí: pro $q_k=2$ a $n=1$ je $K\ge2^r$ při $\delta_{st}\le2r+4$, tedy $2^{D/2-2}$, ne
  $2^{D/3-O(\log D)}$. Stálo by za to doplnit, že je to v souladu s horní mezí R-0358 ($K\le2^{\delta_{st}+O(\log)}$).
- „Věta C (nová)“, „Lemma O (nové, elementární)“, „V repozitáři je nové: … redukce (N) na případ výpůjček“: Lemma O je
  dvouřádkový důsledek Kummerovy identity a „redukce“ dokázaná není (nález 4). Formulace „novost netvrdíme“ je správná,
  slova „nová/nové“ by ale měla zmizet nebo být nahrazena „(v tomto úkolu)“.
- Věta větou „Podmínky T0046 tedy možná jsou artefaktem hrubého odhadu“ stojí na datech z `adv.py`, která pokrývají jen
  čisté řetězce, a ty už bez podmínek dokazuje Věta C. Je potřeba ji přeformulovat a opřít o přesný test pro $r=2$.

### 7. „Co zbývá“
- **Postačitelnost (P):** ano. Z Lemmatu O plyne $s(T_{t+1})\ge s(E_{t+1})-s_{W_{t+1}}(D_t)$. Spolu s (P) pro
  $2\le t\le p$ a s obdobou pro $t=1$, kterou README nevypisuje a kterou je potřeba napsat jako
  $s(T_1)\ge s_{W_2}(D_1)+1+[|R_1|\ge2]\sigma(R_1)$, to po sečtení dá silnou formu a z ní (N).
- **(P) ale neplatí.** Je-li blok dvojek délky $L>\ell(R_t)$ uvnitř $\mathrm{supp}(E_{t+1})$, je
  $s(A_{R_t}(3^L-1)3^g)=2L=s(\text{blok})<2L+\sigma(R_t)$. Vzorec z README to přímo ukazuje, jen se mlčky předpokládá,
  že blok leží mimo $W$. Takové bloky přirozeně vznikají: výpůjčka v $D_{t+1}$ dá blok dvojek v $E_{t+1}$ a $D_t$ ho
  levně zkopíruje. Explicitní platné řetězce (`p_counterexample.py`):
  - $r=4$, $n=1$, $q=(1,1,1,1)$, pořadí `3|2|1/4`: **(P) v $t=2$** selže o $-32$ ($478<510$), přitom
    $\sum s(T_t)=430\ge3$.
  - $r=3$, $n=1$, $q=(1,1,1)$, pořadí `2|1/3`: obdoba pro $t=1$ selže o $-33$ ($117<150$), přitom $\sum s(T_t)=132\ge3$.

  Náhodně (`my_P.py`, `extra_checks.py` (c)) vyšlo pro $r=3$ 71–122 porušení obdoby v $t=1$ (deficit až $-546$) a vždy
  s velkou rezervou (N). Krokový přístup s odečítáním $s_W(D_t)$ je tedy pro výpůjčkové bloky principiálně ztrátový.
  Potřeba je amortizovaný argument přes více kroků, protože bloky dvojek se zaplatí jinde (v příkladu v $T_1$).
  „Návrh dalšího kroku 1“ (dokázat (P) nejdřív pro `1|2/3`, `2|1/3`) by vedl k dokazování nepravdivého tvrzení.
- **Nepokrytá třída je širší než „bloky dvojek“:** patří sem každé $D_t$, které není čisté ani krátké. Tedy jedničky
  v mezerách, kusy delší než $\lambda$ a (po opravě nálezu 1) uzly mimo $S_t$. Věta „náhodné cifry v mezerách se zaplatí
  samy“ je jen polovina: Lemma O dá $+1$ v $T_{t+1}$, ale (P) tento bonus vůbec nepoužívá. Kolize takových cifer
  s čistými kusy v $A_{R_t}D_t$ (efekt $22222+100=100022$) nic neomezuje.

## Nálezy

1. **MAJOR – Věta C: krok „Nepřekrývání“ je pro definici z README chybný.** Při uzlech $K\subseteq[r]$ padnou dvojice
   $(J=\{k\},K_0)$ a $(\emptyset,K_0\cup\{k\})$, $k\in R$, na stejnou úroveň a $s(A_RD)\ge s(D)+\sigma(R)N(D)$ neplatí
   (protipříklad výše; náhodně deficit až $-14$). Celý vzorec numericky drží (kolizní řetězce mají rezervu $\ge36$),
   ale je nedokázaný.
   *Oprava:* definovat čistotu vzhledem ke kroku, „$D_t$ je čisté, má-li uzly jen $K\subseteq S_t=[r]\setminus P_t$“.
   Pak stačí rozestup různých podmnožin (násobnost 1) a zbytek důkazu platí beze změny. Větu o násobnosti $\le2$
   vypustit nebo nahradit touto. Uzly mimo $S_t$ přidat do seznamu nepokrytých případů (nebo dokázat zvlášť: vynucují
   výpůjčku přes mezeru délky $\ge\ell_1+h+1$ nad nejvyšším novým uzlem, ale úplný argument jsem nedotáhl).
   Do opravy nesmí Věta C nést `PROVEN` ve formulaci z README.
2. **MINOR – Poznámka (kombinace s Větou T), $t=1$:** „krátké vůči $R_1$“ nestačí na to, aby $+1$ nepřeneslo.
   Protipříklad $c_2=1$, $D_1=3^{\ell_2}-1$: $s(T_1)=1$. *Oprava:* v $t=1$ žádat $c_{R_1}D_1+1<3^{\ell_{\min R_1}}$
   (tj. $c_{R_1}D_1\ne3^{\ell_{\min}}-1$). Stejnou ostrou nerovnost napsat i v kroku Věty T v `NOTES.md` (tam platí
   s obrovskou rezervou).
3. **MAJOR – (P) neplatí; „Co zbývá“ a „Návrh dalšího kroku 1“ míří na nepravdivé krokové tvrzení.** Bloky dvojek
   uvnitř $\mathrm{supp}(E_{t+1})$ délky $>\ell(R_t)$ dávají $s(A_{R_t}D_t)=s_W(D_t)$ bez $+\sigma(R_t)$. Explicitní
   platné řetězce s porušením (P) v $t=2$ ($r=4$, $-32$) a obdoby v $t=1$ ($r=3$, $-33$) při velké rezervě (N).
   *Oprava:* (P) přeformulovat jako amortizované tvrzení přes běh (např. sledovat bloky dvojek až do kroku, kde se
   zaplatí, nebo použít ostřejší Lemma O, které v mezeře počítá $2-z_g$ i za nulové pozice uvnitř výpůjčkového běhu).
   Protipříklad uvést v README a výslovně napsat obdobu pro $t=1$.
4. **MAJOR – Overclaim „Otevřený zůstává jediný typ řetězců: bloky dvojek“ a „redukce (N) na případ výpůjček“.**
   Nedokázáno, protože nepokrytá je každá $D_t$, která není čistá ani krátká (jedničky v mezerách, kusy $>\lambda$, uzly
   mimo $S_t$). (P) nepoužívá bonus $+1$ z Lemmatu O a kolize cifer z mezer s čistými kusy nikdo neomezil. *Oprava:*
   ve Verdiktu, v „Proč nové“ i v „Co zbývá“ psát „heuristicky se zdá, že…“. Jako cílovou podmínku uvést aspoň
   (P′) $s(A_{R_t}D_t)\ge s_W(D_t)-\#\{g\notin W:(D_t)_g=1\}+\sigma(R_t)$, tedy to, co Lemma O opravdu dovoluje.
   I (P′) ale padá na nálezu 3.
5. **MINOR – Lemma O: formulace „nové“.** Je to okamžitý důsledek $s(y)+s(z)=s(x)+2\cdot\#\text{přenosů}$ (Kummer).
   *Oprava:* uvést dvouřádkový důkaz (viz bod 1 výše), vypustit „nové“ a ponechat `PROVEN`. Doplnit větu
   o $c_{\beta_{\rm last}}=0$.
6. **MINOR – data a reprodukovatelnost.** (a) README: „`drec.txt` … 0 porušení (N) pro $r\le4$“. Pro $r=4$ ale
   `drec.txt` obsahuje jen hlavičku a `drec.time` ukazuje `real 10m0.003s`, tedy běh byl zastaven limitem. *Oprava:*
   „$r\le3$; běh pro $r=4$ nedoběhl“, a upravit příkaz v „Jak reprodukovat“ (trvá $>10$ min). (b) „Silná forma
   (`drec_strong`, scratch…)“: skript není v repozitáři, což porušuje CLAUDE.md §3.4. *Oprava:* commitnout, nebo
   tvrzení vypustit (silnou formu pro čisté řetězce nezávisle ověřuje `red-team/my_vetaC.py`).
7. **MINOR – síla `adv.py` a závěr o podmínkách T0046.** Instrumentace ukazuje, že `adv.py` prakticky navštěvuje jen
   zúženě čisté řetězce (2262 ze 2321 přijatých $D_t$; zbytek nejvýš 2 cifry mimo okna, žádné běhy dvojek). K otevřenému
   případu tedy nic neříká a popis „zaměřuje se … aby vznikaly výpůjčky“ je zavádějící. *Oprava:* to napsat. Větu
   o „artefaktu“ opřít o přesný test pro $r=2$ (`red-team/exact_r2.py`: všechna $D_1$, (N) platí, rezerva až 0)
   a označit ji jako `OBSERVATION`. Pro (N) přes všechna $D$ chybí test pro $r\ge3$.
8. **MINOR – Věta T: `PROVEN`, ale důkaz je jen v `NOTES.md` („nejsou výsledek“).** *Oprava:* přenést důkaz do README
   (nebo do samostatného souboru s důkazem). Opravit drobnosti: $\sigma_{\min R_t}$ u prázdného zbytku (sčítat jen přes
   neprázdná $R_t$), případ $p=0$ (vyloučit, nebo říct, že je to (α)) a ostrou nerovnost $c_{R_1}D_1+1<3^{\ell_{\min}}$.
   Jinak jsem Větu T i Lemma R prošel a souhlasím (fáze 1).
9. **NIT – zdůvodnění $s(c_JU)=n\prod\sigma_k$:** doplnit různost pozic (smíšená soustava), cifry 1/2 bez přenosů
   a nepřekrývání bloků $dU$.
10. **NIT – exponent v rozboru:** $q_k=2$, $n=1$ dává $2^{D/2-2}$, ne $2^{D/3-O(\log D)}$. Opravit a dodat srovnání
    s R-0358.
11. **NIT – redundance:** předpoklad „$\ell_1\ge2h+2n+g$“ ve Větě C plyne ze superrůstu ($k=1$). Lze ho ponechat jako
    poznámku, že je to vázaný případ pro rozdíly jen v indexu 1.
12. **NIT – terminologie:** ve vzorci Věty C upřesnit, že $N(D_t)$ počítá uzly v (zúžené) rodině, a že vzorec je podle
    numeriky ostrý (rezerva 0 u více pořadí). To je užitečná informace pro další práci.

## Příkazy (spuštěné; `<repo>` = kořen worktree)

```
cd <repo>/research/atlas2/T0049-r-seeds
python3 lemmaO.py 200000 49                                     # 3 s, shodné s lemmaO.txt
CASES='[(2,(1,3)),(2,(1,1)),(2,(2,1)),(2,(1,2)),(2,(1,3,7)),(3,(1,2,5)),(2,(2,2,2)),(1,(1,1,1)),(1,(1,2,2))]' \
  python3 adv.py . 30 3000 11                                   # 66 s, shodné s adv.txt (bez řádků time)
cd red-team
python3 my_lemmaO.py 6 200000 2049 > my_lemmaO.txt              # 33 s
python3 my_vetaC.py 1500 4949 > my_vetaC.txt                    # 5 s
python3 adv_instr.py .. 10 3000 11 > adv_instr.txt              # 7 s
python3 exact_r2.py > exact_r2.txt                              # 10 s (numpy)
python3 my_P.py 600 77 > my_P.txt                               # 3 s
python3 extra_checks.py > extra_checks.txt                      # 17 s
python3 p_counterexample.py > p_counterexample.txt              # <1 s
python3 collision_example.py > collision_example.txt            # <1 s
```
Celkem asi 3 min CPU. Python 3, standardní knihovna a numpy (jen `exact_r2.py`). Hardware jsem nezaznamenával
(kontejner, jedno jádro na úlohu).

## Soubory v `red-team/`
`phase1.md`, `phase2.md`; skripty `my_lemmaO.py`, `my_vetaC.py`, `adv_instr.py`, `exact_r2.py`, `my_P.py`,
`extra_checks.py`, `p_counterexample.py`, `collision_example.py`; výstupy `*.txt` ke každému skriptu.
