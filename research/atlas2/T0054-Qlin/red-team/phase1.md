# T0054 · Oponentura, fáze 1 (naslepo)

Psáno **před** čtením `T0054-Qlin/README.md`, `PREREG.md` a skriptů T0054. Přečteno jen:
zadání `loop/tasks/T0054.md`, README T0053 (hlavně Důsledek 2) a README T0050 (Lemma 3, Tvrzení 1, Data).
Viděl jsem jen názvy souborů v `T0054-Qlin/` a název posledního commitu
(„(Q_lin) not decided (Outcome B); pumping bounds, burial remark, pre-registered reverse search“).

## 0. Co přesně tvrdí (Q_lin)

Z T0053, Důsledek 2:
- $\mathcal P_\ell$ = prvočísla $a\equiv2\pmod3$ v $[3^\ell,3^{\ell+1})$ se $s(b)\ge3$.
- $(\mathrm Q_{\mathrm{lin}})$: existují $A_1,B_1$ a polynom $q$, že pro všechna velká $\ell$ je aspoň $|\mathcal P_\ell|/q(\ell)$
  prvočísel z $\mathcal P_\ell$ **nestabilních, nebo** splňuje (Q)$(a;2,A_1\ell+B_1)$.

Negace (to, co by musel dokázat vyvracející):
- pro **každé** $A_1,B_1$ a **každý** polynom $q$ existuje nekonečně mnoho $\ell$, kde „dobrých“ prvočísel je méně než
  $|\mathcal P_\ell|/q(\ell)$;
- tedy skoro všechna prvočísla z $\mathcal P_\ell$ (až na superpolynomiálně malý podíl, aspoň podél podposloupnosti) jsou
  **stabilní** a zároveň mají porušení (Q) s $W\ge A_1\ell+B_1$;
- a to pro každé $A_1$. Délka porušení musí tedy růst **rychleji než lineárně** v $\ell$ (u skoro všech hlav).

Důsledky, které musí správná odpověď vidět:
1. **Rodina s $W$ lineárním v $\ell$ (Q_lin) nevyvrací.** Dává jen dolní mez na $A_1$. Zadání („lineárně rostoucí
   protipříklady“) je v tomto bodě nepřesné; správná odpověď by to měla říct.
2. **Explicitní řídká rodina (Q_lin) nevyvrací nikdy.** Kvantifikátor je přes polynomiální podíl $\mathcal P_\ell$. Rodina
   o $\ell^{O(1)}$ hlavách na úroveň (nebo i o $o(|\mathcal P_\ell|)$ hlavách) nic neříká. Navíc explicitní rodiny prvočísel
   neumíme (prvočíselnost $a_m$ by byla jen podmíněná / ověřená pro malá $m$).
3. **Disjunkce „nestabilní“.** Vyvrácení by muselo dokázat **stabilitu** skoro všech prvočísel, tj. dolní meze
   $C(3^ja)-3j\ge C(a)$. To je úloha typu (L1\*), mimo dosah. Data T0053 navíc ukazují 18,47 % certifikovaně nestabilních
   prvočísel $\equiv2\pmod3$ u $3^{18}$. Kdyby nestabilní prvočísla měla polynomiální hustotu, platí (Q_lin) triviálně
   (a $\#U(X)\ge X/\mathrm{polylog}$ přímo, bez (Q)).
4. Mez $\delta(a)\le\ldots$: z $C(n)\le3\log_2n$ je $\delta(a)\le3(\log_23-1)\log_3a\approx1{,}755(\ell+1)$. Takže práh
   $O(\delta(a))$ je pro prvočíselné hlavy speciálním případem prahu $O(\ell)$. Opačně to neplatí (hlavy s malým $\delta$).

## 1. Co musí správná odpověď obsahovat

- Přesnou negaci (Q_lin) s kvantifikátory a vysvětlení, proč explicitní rodina nestačí.
- Buď konstrukci (s přiznáním, že jde o čísla $\equiv2\pmod3$, ne nutně prvočísla), nebo přesné místo, kde konstrukce
  selže. Pokud selže, převod na částečný důkaz (zadání, bod 2) – nejspíš jen pro speciální třídy mostů.
- Odlišení stran: (Q⁻) má Lemma 3 (okno šířky $\Delta(a)+C(c)+2$), (Q⁺) analogii nemá.
- Štítky: elementární nerovnosti `PROVEN`; konkrétní porušení `COMPUTATIONALLY VERIFIED` jen s výrazem přijatým
  přísným parserem a $C(a)$ přesně z tabulky; trendy `OBSERVATION`; heuristiky bez štítku.
- Výhradu k pokrytí: tabulka do $4\cdot10^9$, nejdelší porušení budou u hrany (cenzura).
- Pokud verdikt „Outcome B / pohřbít cestu“, musí z textu plynout, **proč** je cesta pohřbena: nejspíš proto, že (Q_lin)
  nejde ani vyvrátit (kvantifikátory, disjunkce), ani dokázat (chybí relativní dolní mez pro (Q⁺)).

## 2. Co by bylo podezřelé

- „(Q_lin) vyvrácena“ na základě explicitní rodiny nebo dat.
- „(Q_lin) dokázána“ (nebo i jen (Q⁻) s lineárním prahem pro všechny mosty) – to by byl velký krok; chtěl bych vidět,
  odkud přichází růst přebytku ve $W$, který Lemma 3 nedává.
- Pumpovací věta prohlášená za obecnou, ač pokrývá jen mosty se *stejným* malým činitelem $x$ (pevný modul).
- Záměna $M\mid 3^e-1$ za $M\mid c(3^e-1)$, chybějící podmínka $y_0\ge1$, nebo ignorování podmínky na trojkově volné části
  (po pumpování musí $\mathrm{tf}(y_t)\notin\{1,a\}$; to obvykle platí, ale je třeba to říct).
- Hlava označená „stabilní“ jen proto, že v tabulce nebyl nalezen pokles ($\Delta_{obs}=0$ ≠ stabilita).
- Lineární fit nejdelších porušení bez zmínky o cenzuře u hrany tabulky.
- Novostní jazyk („poprvé“, „nový výsledek“) bez rešerše.

## 3. Očekávání

### (a) Lze (Q_lin) vyvrátit explicitní rodinou?

**Ne.** Důvody v oddílu 0: kvantifikátor „polynomiální podíl“, disjunkce „nestabilní“ a nutnost superlineárního $W$.
Explicitní rodina může vyvrátit nanejvýš silnější tvrzení typu „(Q) s lineárním prahem pro **každé** stabilní prvočíslo“
(a i to jen pro hlavy, jejichž prvočíselnost a stabilitu umíme ověřit). Očekávám, že správný text to řekne jako hlavní
logickou poznámku a že z toho plyne „nerozhodnutelné dnešními prostředky“, ne „vyvráceno“.

### (b) Mohou periodické kofaktory dát porušení s $W$ rostoucím lineárně v $\ell$?

Na straně (Q⁻) očekávám **afinní pumpování**: má-li $a3^{K}-c=xy$ a $x\mid c(3^e-1)$, pak
$a3^{K+e}-c=3^e xy+c(3^e-1)=x(3^ey+d)$ s $d=c(3^e-1)/x$. Tedy $y'=3^ey+d$ a cena roste nejvýš o $3e+C(d)$, zatímco
mez (Q⁻) roste o $3e$. Přebytek proti mezi roste o $\le C(d)$ za krok. Lemma 3 dává podlahu, takže porušení vydrží
nejvýš asi $(\Delta(a)+C(c)+2)/C(d)$ kroků (horní mez na počet kroků **této** třídy, ne na $W$ obecně – pumpování dává
jen *horní* odhad ceny, skutečná cena může být nižší jinou cestou, ale ne pod podlahu).
- Délka získaná pumpováním je tedy $\lesssim e\cdot(\Delta+C(c)+2)/C(d)$.
- Lineární růst v $\ell$ by chtěl periodu $e\gtrsim\ell$ (velký modul $x$ s velkým řádem trojky) nebo okno řádu $\ell$
  (velké $\Delta$ – pak je hlava nestabilní a nepočítá se –, nebo $C(c)$ řádu $\ell$, což Věta 6′ připouští:
  $\mathrm{len}_3c'\le1{,}06(\delta+2)+3$). V posledním případě by teoreticky šlo i o víc než lineární $W$; chtěl bych vidět,
  že text tuto možnost buď vylučuje, nebo uvádí jako otevřenou.
- Lineární růst **(Q_lin) nevyvrací** (bod 0.1). Takže i úspěšná periodická konstrukce s $W\asymp\ell$ dá jen
  „$A_1$ musí být aspoň …“.

Na straně (Q⁺) přímé pumpování nefunguje: $a3^{\beta+e}+L=3^exy-L(3^e-1)$ potřebuje odčítání. Očekávám buď speciální
třídu (např. $x=3^p+1$, kde $3^p\equiv-1$ a znaménko se střídá s periodou $2p$), nebo přiznání, že pro (Q⁺) mez chybí.

### (c) Co může a nemůže ukázat zpětné hledání (levné dělitele, kofaktor v tabulce)

Může:
- najít konkrétní porušení (certifikát horní meze: $C(x)$ výrazem, $C(y)$ přesně z tabulky, $C(a)$ přesně) s $W$ větším, než
  dovoluje přímé hledání, protože velké levné $x$ posune $a3^K$ až k $x\cdot4\cdot10^9$;
- tím vyvrátit konkrétní horní obálku (např. $W^*\le4\delta+O(1)$) pro konkrétní hlavy, pokud najde delší porušení;
- dát dolní meze na $W^*(a)$ (konečná tvrzení, `COMPUTATIONALLY VERIFIED` s parserem).

Nemůže:
- ukázat, že porušení **neexistuje** (jiné $x$, kofaktor mimo tabulku, jiný rozklad);
- určit růst $W^*$ v $\ell$ (malý rozsah $\ell$, nejdelší nálezy budou u hrany dosažitelnosti → cenzura);
- říct cokoli o polynomiálním podílu $\mathcal P_\ell$ pro velká $\ell$, tedy o (Q_lin) samotné;
- certifikovat stabilitu hlavy (jen „pokles nenalezen“).

Výběrový efekt: hledání najde jen mosty předem zvolené třídy (levné $x$), takže tvar nalezených porušení odráží zvolenou
třídu. Pokud předregistrované předpovědi mluví o „max $W$“, musí text říct, že jde o dolní mez s hranou.

## 4. Co očekávám jako verdikt

- (Q_lin) **nerozhodnuta** (Outcome B), s logickou poznámkou o kvantifikátorech a disjunkci.
- Elementární pumpovací meze pro třídy mostů s pevným činitelem (`PROVEN`), které vylučují dlouhá porušení *v rámci třídy*
  při omezeném okně, ale ne obecně.
- Data: certifikovaná porušení delší než v T0050 (zpětné hledání), bez rozhodnutí lineární/exponenciální.
- Doporučení: (Q) cestu odložit; pokud něco zkusit, pak (Q⁻) s omezeným $\mathrm{len}_3c$ nebo jinou cestu.
