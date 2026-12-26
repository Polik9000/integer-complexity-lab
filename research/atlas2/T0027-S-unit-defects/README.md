# T0027 · Defekty S-jednotek jdou do nekonečna

Vlastní úkol `…/loop/tasks/T0027-self.md`. Navazuje na T0026 (R-0348).

## Věta

Pro konečnou množinu prvočísel $P$ označme $\Gamma_P$ multiplikativní grupu kladných racionálních čísel generovanou
$P\cup\{3\}$ a $U_P=\Gamma_P\cap\mathbb N$.

**Věta 1 (`PROVEN`; opírá se o recenzované výsledky Altman 2015, Michigan Math. J. 64, Thm 4.10, a Evertse–Schlickewei–Schmidt
2002, Ann. of Math. 155. Altmanův důkaz jsme četli, ESS jen ve znění abstraktu).** Pro každé reálné $D$
existuje konečná množina $M_D\subset U_P$ taková, že
$$\{n\in U_P:\ \delta(n)<D\}=\{3^jm:\ j\ge0,\ m\in M_D\}.$$
Ekvivalentně: pro každou posloupnost $n_t\in U_P$ s $n_t/3^{\nu_3(n_t)}\to\infty$ je $\delta(n_t)\to\infty$.

**Důsledek 2.** $\|2^a3^b\|-3\log_3(2^a3^b)\to\infty$ pro $a\to\infty$, a to stejnoměrně v $b$. Speciálně
$\|2^a\|-3a\log_32\to\infty$. Obecněji $\|q^a\|-3a\log_3q\to\infty$ pro každé celé $q\ge2$, které není mocninou 3.

*Důkaz Věty 1.*
1. *Redukce na vůdce.* Je-li $n=3m$ a $C(n)=C(m)+3$, je $\delta(n)=\delta(m)$. Opakováním dostaneme $n=3^jm$, kde $m$ je vůdce
   ($3\nmid m$ nebo $C(m)<C(m/3)+3$) se stejným defektem a $m\in U_P$. Stačí tedy ukázat, že vůdců $m\in U_P$ s $\delta(m)<D$
   je konečně mnoho. Opačná inkluze je triviální, protože $\delta(3^jm)\le\delta(m)$.
2. *Pokrytí.* Podle Altmanovy Věty 4.10 (arXiv:1310.2894) existuje pro každé reálné $r\ge0$ konečná množina $S_r$ low-defect
   dvojic $(f,C)$ taková, že každý vůdce $m$ s $\delta(m)<r$ má tvar $m=f(3^{e_1},\dots,3^{e_d})$ s $C(m)=C+3\sum e$ (bez
   prefaktoru $3^i$; ten má až Věta 4.15 pro všechna čísla). Vůdce je zde ve smyslu Altmanovy Def. 2.3 (nejmenší číslo s daným
   defektem), což je podle jeho Věty 2.1(2),(3) totéž jako „$3\nmid m$ nebo $C(m)<C(m/3)+3$“. Low-defect polynomy jsou
   multilineární s nezápornými celými koeficienty a kladným absolutním členem (Prop. 4.2).
3. *S-jednotková rovnice.* Pevnou dvojici $(f,C)$ zapišme jako $f=\sum_{S\in\mathcal S}c_Sx^S$ přes nosič $\mathcal S$
   (tedy $c_S\ge1$), kde $\emptyset\in\mathcal S$ podle Prop. 4.2.
   Je-li $m=f(3^{e})\in U_P$, pak čísla $y_S:=3^{\sum_{i\in S}e_i}/m$ leží v $\Gamma_P$ a splňují
   $$\sum_{S\in\mathcal S}c_S\,y_S=1 .$$
   Vektor $(y_S)_S$ leží v podgrupě $\Gamma_P^{|\mathcal S|}$ grupy $(\mathbb Q^*)^{|\mathcal S|}$ konečné hodnosti
   $\le|\mathcal S|(|P|+1)$. Řešení je nedegenerované, protože žádný vlastní neprázdný podsoučet $\sum_{S\in I}c_Sy_S$ není nulový
   (všechny členy jsou kladné). Podle Evertse–Schlickewei–Schmidt (Ann. of Math. 155 (2002), arXiv:math/0409604) má taková
   rovnice jen konečně mnoho nedegenerovaných řešení. Protože $y_\emptyset=1/m$, dává každá dvojice jen konečně mnoho $m$.
4. Dvojic je konečně mnoho, takže vůdců $m\in U_P$ s $\delta(m)<D$ je konečně mnoho. ∎

*Důkaz Důsledku 2.* Pro $P=\{2\}$: $n=2^a3^b$ a $n/3^{\nu_3(n)}=2^a\to\infty$. Pro $q$ se vezme $P$ = prvočíselné dělitele $q$; protože
$q$ není mocnina 3, je $q^a/3^{\nu_3(q^a)}\to\infty$. ∎

## Co to říká a co ne

- Je to kvalitativní tvrzení: žádný explicitní růst. Věta ESS dává explicitní mez pro *počet* řešení, ne pro jejich *velikost*,
  takže z ní plyne jen konečnost. Kvantitativní tvar, který by plynul z H-0010 ($\delta(2^k)\ge\log_2s(2^k)-3$), zůstává daleko.
- Domněnka $\|2^k\|=2k$ (A45, Conjecture 1; ověřeno pro $k\le48$, A45 Thm 1.6) říká $\delta(2^k)=k\,\delta(2)$, tedy lineární růst.
  Věta 1 dává jen $\delta(2^k)\to\infty$.
- V přečtených zdrojích (Appendix B souhrnu, AZ2012, A45, Altman 2015, TCS 2016) jsme Větu 1 ani Důsledek 2 nenašli. Mohou být
  známé jinde.

## Literatura

- Altman, *Integer complexity and well-ordering*, Michigan Math. J. 64 (2015), arXiv:1310.2894, Thm 4.10 (přečteno, T0015).
- J.-H. Evertse, H. P. Schlickewei, W. M. Schmidt, *Linear equations in variables which lie in a multiplicative group*,
  Ann. of Math. (2) 155 (2002), 807–836, arXiv:math/0409604. Přečten abstrakt na arXiv (24. 12. 2026): konečnost a mez počtu
  nedegenerovaných řešení $a_1x_1+\dots+a_nx_n=1$ v podgrupě $(K^*)^n$ konečné hodnosti, závislá jen na $n$ a hodnosti.
  Explicitní mez a důkaz jsme nečetli.

## Oponentura M (independent-context AI check, same model)

`red-team/`: důkaz je správný. Opravy jsou zapracované:
- citace Věty 4.10 bez prefaktoru $3^i$;
- nezáporné koeficienty;
- hodnost „≤“;
- ekvivalence definice vůdce;
- štítek.

Oponent poznamenává, že pro $\mathbb Q$ by stačily i starší výsledky (van der Poorten–Schlickewei 1982, Evertse 1984; z paměti,
neověřeno). Větu 1 si v přečtených zdrojích také nevybavuje.


## Oprava po recenzi (24. 12.)

Recenzent: štítek hlavního tvrzení má znít „`PROVEN` relativně k `LITERATURE` (ESS 2002, znění z abstraktu)“. Upraveno
v RESULTS (R-0349). Doplnění z T0031: efektivní (a silnější) tvar pro $2^a3^b$ a $q^a3^b$ plyne z ciferného součtu a Stewartovy
věty, viz `../T0031-effective-defect/README.md`. Tato jednoduchá cesta zde byla přehlédnuta.

Doplnění (T0031, Důsledek 1′): efektivní tvar pro libovolnou konečnou $P$ plyne z Věty W a z Bugeaud–Kaneko Cor. 1.5:
$\delta(3^jm)\ge(1-\varepsilon)\log_2\log\log m$ pro $P$-jednotky $m$ (R-0357).
