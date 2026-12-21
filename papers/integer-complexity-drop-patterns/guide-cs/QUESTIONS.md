# Zkouška porozumění a otázky k oponentuře

Navazuje na [průvodce](PRUVODCE.md) a [rukopis](../manuscript/main.pdf). Při prvním pokusu si vystač s papírem. Řešení jsou až za sadou úloh. U důkazových otázek počítej odpověď za úplnou, jen pokud víš, které předpoklady jsi použil.

## A. Dokážeš vysvětlit výsledek?

1. Proč z výrazu $12=(1+1+1)(1+1+1+1)$ plyne jen jedna z potřebných nerovností? Dokaž přesnou cenu 12.
2. Co znamená pokles 2, 3 a 7 pro změnu běžné ceny v daném kroku? Jaký je první pokles u 107, když $C(107)=16$ a $C(321)=18$?
3. Pro poklesy $0,0,2,0,1,0,\ldots$ se samými nulami od šestého kroku napiš prvních sedm hodnot $L_j-C(n)$ od indexu 0. Urči $K,\Delta$ a dvojice čekání a úspory.
4. Proč z nulových prvních deseti poklesů ještě neplyne stabilita? Proč nemůže existovat číslo s nekonečně mnoha kladnými poklesy?
5. Které z dvojic $(0,0),(0,3),(4,0),(4,3),(1,100)$ nastávají? U každé možné uveď předpis.
6. Co má zvláštního číslo 1? Jak vyrobíš nekonečnou rodinu se samými nulami?
7. Vysvětli rozdíl mezi „pro každé $j$ existuje práh $k_0(j)$“ a hlavní větou. Uveď jednoduchou nerovnost mezi $j,k$, pro kterou první tvrzení stačí a druhé neplatí.

## B. Umíš zopakovat potřebné výpočty?

8. Zapiš 53 v trojkové soustavě. Spočítej $s(53)$ a bez dlouhého odečítání $s(3^5-54)$.
9. Ukaž, že $s(14)=4$, a vypiš cestu v (10) od $(1,14)$ až k nulovému posunu s cenou 4. Proč nemůže být levnější?
10. Uvažuj $a=10$, $b=12$. Vypiš všechny přípustné násobitele v (10) a pro $d=6$ odvoď výraz pro cenu dítěte po odečtení $3k$. Neurčuj minimum.
11. Pro jediný pokles $h=2,G=2$ spočítej $B_0,c,s(c),s(b)$. Jaké jsou hodnoty $L_j-3(k+\ell)$ před druhým krokem a po něm? Která část výpočtu vyžaduje dost velké exponenty?
12. Ověř v opačném pořadí operace na posunu 75 z části 9 průvodce. Proč se druhá odečtená trojka vrací jako devítka?
13. Nechť $W=5,S=3$. Jakou nejmenší celočíselnou hodnotu $u$ by v části důkazu se $z>0$ dovolovala nerovnost $u>\beta+\lfloor WS/2\rfloor$? V čem spočívá spor s vahou cifer?
14. Vyhodnoť $3^4A+3^2B+3^2C+3D$ Hornerovým schématem. Kolik trojek potřebuješ a co se stane, když poslední vynecháš? Zde $A,B,C,D$ označují hodnoty kladných částí výrazu.
15. Pro dva poklesy z příkladu 7.2 vezmi pro zkoušku $d=30$. Spočítej $m,W_0,z_1,z_2,S_1,S_2$. Smíš už jen z těchto čísel vyhlásit konkrétní ověřenou realizaci?

## C. Nová úloha se třemi poklesy

Chceme přesně $2,1,3,0,0,\ldots$.

16. Urči chronologické dvojice a pořadí stavby. Vypočti všechna $g_i$ a $D_i$. Vypiš seznam po každém vložení.
17. Ověř přechod z druhé etapy do třetí výpočtem běžných cen v druhé etapě vzhledem ke počáteční ceně. Proč dvě přebírané hodnoty nezmizí?
18. Urči $Q_0,Q_1,Q_2,Q_3$, $J$ a $P$. Pro $m=90$ spočítej první $S_i,W_i,\varepsilon_i,z_i$ a ověř (23) s formálním výrazem pro cenu $t_i$. Co ještě v úplném důkazu zbývá?

## Řešení A–C

1. Výraz dává $C(12)\le7$. Protože $12^3=1728>3^6=729$, platí $3\log_3 12>6$. Po zaokrouhlení dostaneme dolní mez 7.
2. Změny jsou postupně $+1,0,-4$, neboť změna je $3-d_j$. U 107 je pokles $16+3-18=1$. Z toho samotného neznáme konec dráhy.
3. Vyjde $0,0,0,-2,-2,-3,-3$. Tedy $K=5,\Delta=3$. Dvojice jsou $(3,2),(2,1)$.
4. Jedenáctý krok může podle tvrzení 4.3 přinést jediný pokles. Nekonečná řada kladných poklesů by časem snížila celočíselné $L_j$ pod $3\log_3 n$.
5. $(0,0)$ má prázdný seznam. Pro $(4,3)$ stačí $d_4=3$ a pro $(1,100)$ stačí $d_1=100$, ostatní poklesy nulové. Zbylé dvojice odporují (3).
6. $C(1)=1$, $C_*(1)=0$, takže první pokles je 1. Naproti tomu $C(3^j(3^k+1))=3(j+k)+1$ pro $k\ge1,j\ge0$ podle dolní meze a přímého výrazu.
7. Třeba $k\ge j$. Pro pevné $j$ stačí $k_0(j)=j$. Pro jakékoli pevné $k$ však lze vzít $j=k+1$. V hlavní větě jediný práh funguje pro neomezené $j$.
8. $53=27+2\cdot9+2\cdot3+2=(1222)_3$. Tedy $s(53)=7$ a $s(3^5-54)=10-s(53)=3$.
9. Při koeficientu 1 jsou posuny $14,13,12,4,3,1,0$. Dvě dělení třemi jsou po normalizaci zdarma. Čtyři odečtení po jedné stojí 4. Menší cena by nedokázala snížit váhu ze 4 na 0, protože odečtení $x$ ji sníží nejvýše o $C(x)$.
10. Povoleny jsou $2,3,6$. Činitelé 4 a 12 mají část nesoudělnou s trojkou rovnou 4 a ta nedělí 10. U $6=3\cdot2$ zbývá $5\cdot3^{k-1}+2$. Cena této větve po odečtení $3k$ je $F(5,2)-3$ pro velké $k$. K celé možnosti přičti $C(6)$.
11. $B_0=13$, $c=116=(11022)_3$, $s(c)=6$, $s(b)=4$ při $\ell>4$. Hodnoty jsou 10 a 8, druhá už v kroku 2. Velké $\ell$ zajišťuje přesnou cenu, stabilitu a příplatek za rozklad $a$. Velké $k$ dává platnost rekurze pro všechna $j$.
12. $1\cdot21=21$, pak $21+3=24$, $24\cdot3=72$, $72+3=75$. Druhá odečtená trojka se vrací před obnovením prvního dělení třemi, a tak je v původním měřítku $3\cdot3$.
13. $\beta=1$, $\lfloor WS/2\rfloor=7$, takže $u\ge9$. Dostali bychom $s(az)\ge2u-2\beta\ge16$ a zároveň $s(az)\le15$. Zkoušíme pouze tuto nerovnost, nepředpokládáme existenci všech parametrů lemmatu.
14. Výraz je $(((A\cdot3)\cdot3+(B+C))\cdot3+D)\cdot3$. Čtyři trojky stojí 12 jedniček nad cenu částí. Vynecháním poslední získáme jen třetinu požadované hodnoty.
15. $m=90$, $W_0=104$, $z_1=27$, $z_2=62$, $S_1=102$, $S_2=205$. To kontroluje cifry. Nedokazuje stabilitu $t_i$ ani dostatečné $\gamma$ a prahy pro vložení.
16. Časové pořadí je $(1,2),(1,1),(1,3)$. Začínáme poslední dvojicí. Dočasné velikosti jsou $g_1=9,g_2=4,g_3=2$. Seznamy velikostí po etapách jsou $(9)$, $(4,6)$, $(2,1,3)$. Všechny čekací doby jsou jedna. Součty $D_1,D_2,D_3$ jsou $9,10,6$.
17. V druhé etapě jsou relativní běžné ceny $0,3-4,6-4-6$, tedy $0,-1,-4$. Druhé i třetí číslo tvoří nový rekord, postupně o 1 a 3. Vložení přidá dopředu 2.
18. $Q_0=13,Q_1=9,Q_2=5,Q_3=1$, $J=3$, $P=10m$. Při $m=90$ je $W_0=105$, $S_1=105$, $W_1=210$. Zvolíme $\varepsilon_1=2$ a $z_1=(105-9-2-4)/3=30$. Formální cena je $3\cdot30+1+4=95$, takže $105-1-95-0=9$. Pro dokončení potřebujeme dostatečné $m$ pro skutečnou stabilitu všech přídavků, ověření cifer v dalších etapách a postupné volby $\ell,k_i$ jako v §7.3.

## D. Co se může zeptat odborný recenzent

Níže jsou cvičné námitky s jádrem odpovědi. Nejde o posudek skutečného recenzenta.

**Proč je vůbec možné omezit exponent trojky prvního stabilního násobku?**

Při $K>0$ by odhalená trojka v optimálním součinu pro $3^K n>3$ zpochybnila první dosažení minima. Rozložíme až na koncové faktory. Jejich počet omezuje mezera v defektu. Trojky skryté v jednotlivých součtech omezí doplněk v trojkovém zápisu. Ukaž obě části důkazu lemmatu 2.2.

**Mohou přenosy propojit dvě zdánlivě oddělené části součinu?**

Sleduj původ jednotlivých jednotek. Délka každého řetězce přenosů je nejvýše $M'$. Nerovnost (9) ponechává po započtení těchto přenosů mezeru větší než rozpětí jedné kopie menšího činitele. Vysvětli zvlášť, proč nízký součet zůstává přesně $b$.

**Proč nestačí analyzovat jen běžně optimální rozklady?**

Při přenosu $\gamma$ srovnáváme stabilní ceny činitelů i tehdy, když jejich běžné ceny nejsou optimální. Potřebujeme druhou část lemmatu 3.1 pro libovolný pevný příplatek $H$.

**Co uděláš, když $a$ a $t$ mají společný faktor?**

Z $3\nmid b$ a $d\mid b,a3^k$ plyne $d\mid a$. Vlastní dělitel je vyloučen cenou. V důkazu $w>0$ stačí $3\nmid a$ a $0<t<a$. Nikde se nekrátí společný faktor $a,t$.

**Proč v (16) není $C(3^v a)-3v$?**

Samotný násobitel má tuto normalizovanou cenu. Všechny dřívější odečty však splňují $\sum C(x_i)\ge C(t)+3u+3v$ díky stabilitě $t$ a nejvyšší pozici nejvýše $r-v$. Po sečtení se $3v$ vyruší. Napiš příslušnou nerovnost od začátku.

**Může tehdy nastat $u=0$ nebo $v=0$?**

Ano. Pro $u=0$ už $0\le z<1$ dává $z=0$. Pro $v=0$ je nejvyšší možná pozice $r$. Při $r=v$ leží všechny předchozí odečty na pozici nula. Hornerův odhad nepotřebuje žádné násobení navíc.

**Proč předpis nevyžaduje, aby všechny požadované úspory byly velké?**

Nerovnost $f>3q$ platí těsně před přenosem staré dvojice díky přidaným $3q$ za každou zbývající etapu. Při posledním přenosu může zbýt i jediná jednička.

**Co zaručí stabilitu $t_i$, když se s $m$ mění i zbytek?**

Při pevném cíli existují nejvýše tři nízké části pro každé $i$. Polohy $z_i$ rostou do nekonečna i přes změny zbytků. Konečný počet prahů pokryjeme současně.

**Proč na místě $z_i$ nečeká cifra z mnohem dřívější kopie?**

Rozliš části zkopírované vysokým posunem, spodní úpravy a dřívější jednotlivé prostřední cifry. Ukaž intervaly ohraničené $Q_0$, $z_i$ a $P-J_i$ v důkazu lemmatu 7.1. Zvlášť prověř $Q_i=h_i=1$.

**Zaručuje výsledek realizaci na prvočíslech nebo kladnou hustotu?**

Ani jedno z něj nevyplývá. Výběr podposloupností zachovává už získané dělitele. Jedna rodina roste exponenciálně a nepopisuje všechny možné realizace.

**Jakou část publikované otázky rukopis řeší a jaká je úloha AI?**

Uveď přesný rozdíl mezi otázkou 2 a jejím číslováním 2.5 v preprintu. Rozliš neomezenost, horní meze a hustotu. Přiznej možný překryv s oznámenou prací o afinních rodinách. Odděl lidské vedení od generování a kontrol matematických argumentů v konverzacích s AI. Uveď, že F1 posuzovala syntézu E, F5 formální důkaz F3 a lidská recenze rukopisu teprve čeká.

## E. Zkontroluj důkaz i zápis v Leanu

19. Pro $t=4,u=3,w=2$ vypočti $s(t3^u-w)$ přímo i doplňkem. Kterou část argumentu bys musel změnit při $w=0$?
20. V příkladu se dvěma poklesy a $m=90$ použij $z_1=27,z_2=62$ a $h_1=3,h_2=2$. Na kterých místech jsou po druhé etapě obě původní prostřední jedničky v intervalu lemmatu 7.1? Kde je vysoká hranice?
21. Dokázal jsi pro každé $j$ zvlášť, že od určitého $k$ výrok platí. Uveď jednoduchý výrok o $j,k$, u něhož tento postup nestačí. Co zachrání důkaz v článku?
22. Jakou chybu uděláš, když v `IsCx` ponecháš jen existenci výrazu dané ceny? Co by se stalo, kdyby naopak vypadla podmínka existence?
23. Proč ve F3 nevadí počítání v nezáporných číslech? Co kontroluje F5 samostatně a co přebírá?
24. Která z následujících tvrzení jsou formálně pokryta? Pevná rodina pro všechny kroky, explicitní mez $V(D)$, přesný rozsah dvojic, prvenství, existence libovolně mnoha různých prvočinitelů jednoho svědka, prvočíselní svědci.
25. Jak může kontrola důkazu projít při změně cíle? Proč nestačí ani kontrola otisku cíle? Jsou `con-leche` a `con-ron` dva nezávislé návrhy?
26. Která veličina v součinové separaci Leanu je nejvýše $b$? Najdi pro $b=2$ zbytek modulo $3^b$ s ciferným součtem větším než $b$.

### Řešení E

19. $106=(10221)_3$ má součet 6. Druhou cestou $s(3)+6-s(1)=1+6-1=6$. Pro $w=0$ už $3^u-w$ nezapadá do $u$ míst a $s(w-1)$ není definován. Proto se nulový zbytek v důkazu vyloučí předem.
20. $J_1=3,J_2=5$. Starší jednička je na $27-5=22$, novější na $62-2=60$. Interval je $[12,535)$, protože $P=6\cdot90=540$. Vysoké kopie se do výčtu nepočítají.
21. Například $k\ge j$ nakonec platí pro každé pevné $j$. Společný práh by selhal při $j=k+1$. V článku je nezávislá mez $K\le V$. S její pomocí nejprve porovnáš konstanty pro každý $j>V$ se sloupcem $V$ a potom stačí konečné maximum prahů.
22. Pouhou existencí lze šestce přisoudit cenu šest. Pouhou dolní mezí by prošla i nula. Proto jsou obě části důležité. `TargetCx` navíc vylučuje, že by další části platily jen proto, že na některém vstupu není žádná cena.
23. Vztah $C(3^i n)+3=C(3^{i+1}n)+d_{i+1}$ nic nezaokrouhluje. Nezápornost skutečných rozdílů plyne z možnosti přinásobit trojku. Při výpočtu $L_i$ je prokázáno $C(3^i n)\ge3i$. F5 definuje vlastní stromy, minimum a rozdíly v celých číslech. Dokáže spojení s F3 a použije jeho důkaz.
24. Pokryta jsou první, třetí a pátá tvrzení. Páté znamená pro každé $r$ alespoň $r$ různých prvočinitelů, přičemž svědek se s $r$ může měnit. Pro $V(D)$ existuje jiná, hrubší náhrada. Prvenství vyžaduje rešerši a prvočíselné realizace zůstávají otevřené.
25. Slabší cíl může mít platný důkaz. Otisk sám zase nezjistí, že jsme ke stejnému cíli přiřadili jiný, nesprávný důkaz. Proto se provádějí obě kontroly. `con-ron` sdílí s `con-leche` návrh a pevná data, takže je jako nezávislé návrhy počítat nelze.
26. Při $N=df$ je to za předpokladů separace nízká část součinu $l=d(f\bmod 3^b)$. Dokonce $l=b$, protože $l\equiv b\pmod{3^b}$ a $0\le l\le b<3^b$. Samotný zbytek může obecně být třeba $8=(22)_3$, jehož váha je 4. Rozliš zde dvě důkazové cesty. Rukopis sleduje jednotlivé přenosy.

## Poslední nácvik bez poznámek

Vysvětli výsledek spolužákovi během minuty bez symbolů. Pak zkus za pět minut s papírem vysvětlit, proč se v příkladu 13 změní na 4. Nakonec sepiš celý sled implikací od lemmatu 2.2 k (11), od (18) k (16) a od (23) k (30). U každého použití slov „dost velké“ napiš, co už je v tu chvíli pevné. Kde to nedokážeš, tam má smysl vrátit se k důkazu.
