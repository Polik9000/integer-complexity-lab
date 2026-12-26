# Rekonstrukce důkazů

Vstup `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Zkratka T odkazuje na odpovídající adresář v `research/atlas2` a bez názvu souboru na README.md. První nezávislé soudy jsou v FIRST-PASS.md. Následující rozbor už bere v úvahu i další materiály, včetně poznámek oponentů. Hodnotím důkaz v tomto stromu. Náčrt na konci oddílu o počtech doplňuji vlastním argumentem.

## Základ

Píšu $C=C(n)$ pro minimální počet jedniček, $s=s_3$, $L_j(n)=C(3^jn)-3j$, $C_*(n)=\min L_j(n)$, $K$ pro **první** index minima a $\Delta=C-C_*$. Minimum existuje, protože $L$ je nerostoucí, celočíselné a zdola omezené. Pro $n=1$ je $C_*=0,K=1$. Položím $\delta=C-3\log_3 n$, $D=\delta_{st}=C_*-3\log_3 n$ a $e=2-3\log_32$. Rozlišuji vůdce (nelze levně oddělit faktor 3) a terminální číslo (žádný těsný součin netriviálních činitelů). Podmínka $3\nmid n$ zaručí jen první vlastnost.

## Exponenciální dolní mez bez prvočísel

T0049 README 9–42, 89–99, 147–185, ZAROVNANI.md 6–160, HLAVY.md 28–154. Výrok o $K$ obstál. Pro přesnou verzi (N) je nutná oprava rozsahu součtu, viz COUNTEREXAMPLES. V důkazu níže je poslední člen započten vždy.

### Účet za cestu a pořadí konstrukce

Zvolím nejprve libovolné konečné $r\ge2$ a kladná $n,q_1,\ldots,q_r$. Píšu $Q_i=\prod_{j\le i}q_j$, $Q_0=1$, $h=nQ_r$, $U=(3^n-1)/2$. Nechť $c_i=\sum_{v<q_i}3^{vnQ_{i-1}}$, jen první $c_1$ ještě zdvojnásobím. Potom $\sigma_i=s(c_i)$ je $2q_1$ nebo $q_i$, $3\nmid c_i$ a $U\prod c_i=3^h-1$. Pro podmnožinu $S$ značí $c_S,A_S$ součiny konstant a čísel $a_i=3^{\ell_i}+c_i$, $\ell(S),\sigma(S)$ součty příslušných parametrů. Definuji $d(S)=\sigma(S)-\sigma_{\min S}$ pro neprázdné $S$, $d(\emptyset)=0$. Znak $d$ zde označuje ztrátu v odhadu ceny, nikoli defekt čísla.

Před volbou úrovní fixuji $G=n+2$, $H=G+\sum\sigma_i$, $C_0=n+1+\sum_{i>1}\sigma_i$ a rozestup $\Gamma$ z následujícího oddílu pro $C_0$. Každé $\ell_m$ volím až po $\ell_1,\ldots,\ell_{m-1}$, nad maximem těchto konečně mnoha mezí.

1. $\ell_m\ge2\sum_{j<m}\ell_j+\Gamma$. Dvě různé kombinace s koeficienty 0,1,2 se tedy liší aspoň o $\Gamma$ podle nejvyššího odlišného místa.
2. Práh izolovaného semínka pro $c_m,H$ zaručí stabilitu, $C(a_m)=3\ell_m+\sigma_m$ a při netriviálním rozkladu cenu v $C_*$ větší než $C_*(a_m)+H$. Plyne z afinní věty pro hlavu 1 a separace součinu, protože menší činitel bez trojek by musel dělit 1.
3. Pro každý neprázdný starší podsoučin $B$ zařadím separaci pro $(B,c_mB)$ s rozpočtem níže a současně $C_*(3^{\ell_m}i+v)\ge3\ell_m+C_*(i)$ pro $1\le i\le B,0\le v\le c_mB$. Tady je nutná **stabilní** mez, samotná nerovnost pro $C$ by nestačila. Odkazy v Leanu jsou Atlas/Affine 172 a Atlas/Separation 78, použití HLAVY 55–74.

Definuji $L(S)=\sum_{i\in S}C_*(a_i)$. Indukcí současně platí $C_*(A_S)\ge L(S)-d(S)$ a každý netriviální rozklad mimo rozdělení indexů stojí v součtu $C_*$ více než $L(S)+H-d(S)$. Při přidání nejvyššího $m$ ke starší množině $T$ vezmu $B=A_T$. První nerovnost je bod 3 s $i=B,v=c_m B$. Pro druhou by levný rozklad $uv$ s $u\le v$ měl cenu nejvýš $3\ell_m+L(T)+H-d(T)$. Separace s pevným zbytkem rozpočtu $L(T)+H-d(T)$ dává $u\mid 3^{\ell_m}B$, tedy $u\mid B$. Píšu $B=ui$. Pro $i=1$ byl rozklad povolený. Pro $i>1$ stojí $v$ aspoň $3\ell_m+C_*(i)$ a levný rozklad $ui$ vynutí indukcí rozdělení indexů $T$. To dá rozdělení i po přidání $m$. Žádná nesoudělnost mezi semínky ani jednoznačnost jejich faktorizace se nepoužívá.

### Od cesty k číslům $D_t$

Skóre $F(a,b)$ je minimum ceny cesty s cílovou hlavou $a$ a posunem $b$. Začíná s cenou $C_*$ na hlavě a nulovým posunem. Přičtení $x$ stojí $C(x)$, násobení posunu $3^\rho u$ zvětší hlavu faktorem $u$ a stojí $L_\rho(u)$. Cestu čtu od konce. Kumulované přičítání včetně posunů trojkami stojí alespoň součet cifer příslušného bloku, protože $s(x)\le C(x)$ a přenosy součet jen sníží. Násobení s $u=1$ pouze eviduji v posunu.

Při oddělení podsoučinu $A_{R_t}$ zaplatím alespoň $L(R_t)-d(R_t)$. Narazím-li na jiný netriviální rozklad, předchozí indukce a cena zbytku cesty alespoň $C_*$ zaplatí i celou rezervu $G$, neboť ztráty disjunktních skupin včetně zbývající hlavy dají nejvýš $\sum\sigma_i$. Při samých povolených krocích označím $P_t=\bigcup_{u\le t}R_u,\ S_t=[r]\setminus P_t$. Po $p$ odstraněních zůstane $R_{p+1}=S_p$, případně prázdná. Pro $x=3^jb$, $b=(UA_{[r]}+1)/3^h$, $0\le j<h$ mám
$$y_0=x,\qquad y_{t-1}=T_t+3^{v_t}A_{R_t}y_t,\qquad T_{p+1}=y_p.$$
Za poslední posun se platí i u hlavy 1. Stačí tedy
$$\sum_{t=1}^{p+1}s(T_t)\ \ge\ n+2+\sum_{t=1}^{p+1}d(R_t).\tag{N}$$
Při $p=0$ dává rozvinutí $UA+1$ oddělené bloky, z nich prázdný a jednoprvkové doplňky a spodní jednička dají $1+n+n\sum\sigma_i$, což stačí pro $r\ge2$.

Pro $p\ge1$ nastavím $i_0=h-j,\ i_t=i_{t-1}+v_t,\ D_t=UA_{S_t}-3^{i_t}y_t,\ D_{p+1}=U$. Tak $D_0=-1$ a
$$X_t=A_{R_t}D_t-D_{t-1}=3^{i_{t-1}}T_t\ge0,\quad 3\mid X_t.$$
Kdyby některé vnitřní $D_t\le0$, zpětně by $D_1\le0$. Pak $X_1\in[0,1]$ a dělitelnost třemi by dala $A_{R_1}D_1=-1$, nemožné. Testuji tedy silnější úlohu jen s uvedenými podmínkami na $X_t$ a kladnými vnitřními $D_t$.

### Nezávislá kontrola zarovnání (věta Z)

Předpokládám $\sum s(X_t)\le C=C_0$, jinak (N) platí, protože $\sum d(R_t)\le\sum_{i>1}\sigma_i$. Zde je konkrétní kontrola velikostí použitých při přesouvání cifer. Píšu
$$M=2^r C,\ B=2M(h+1),\ u=\lceil(C+B)/2\rceil+2,\ \lambda=h+2+\lceil\log_3 M\rceil,\ v=u+M\lambda,$$
$$w_0=h+n,\quad w_1=w_0+v,\quad w_*=w_1+r(h+v)+n,\quad
\Gamma\ge w_*+2h+3v+\lceil\log_3(r+1)\rceil+4.$$
Teleskopováním dostanu $Z_t=\sum_{j\le t}A_{P_{j-1}}X_j=1+A_{P_t}D_t$, tedy $Z_{p+1}=\Omega=1+UA$. Bloky $\Omega$ mají začátky $\ell(K)$ a šířku nejvýš $w_0$, dole je přesně $3^h$. Rozvinu $\Xi=\Omega-X_1$ po jednotlivých cifrách ostatních $X_t$ a podmnožinách prefixů. Vyjde nejvýš $M$ kladných členů $3^f z$, $z\le2c_P<3^{h+1}$, tedy $s(\Xi)\le B$.

* **Výpůjčky v rozdílu.** Je-li v nulové mezeře před dalším začátkem $b'$ první aktivní místo $a$ (nenulová cifra $\Xi$ nebo příchozí výpůjčka), od $a+1$ po $b'-1$ se výpůjčka nezastaví. V $X_1$ tam zbude alespoň $2(b'-a-1)-B$ jednotek ciferného součtu. Tedy $a>b'-u$. V hlubší části mezery jsou obě čísla nulová. Nad posledním oknem je to důsledek nezápornosti a $\Xi,X_1\le\Omega$.
* **Přenosy v součtu.** Z pouhého tvrzení o cifrách $\Xi$ ještě neplyne tvrzení o jednotlivých sčítancích. Spojím překrývající se intervaly $[f,f+\lambda)$ do komponent. Součet v komponentě je menší než $3^{\max f+\lambda}$, nejvyšší cifra leží alespoň na $\max f$, nejníže lze začít na $\min f$. Různé komponenty se při sčítání neovlivní. Nejvyšší cifra tedy patří do některého okna rozšířeného dole o $u$. Každé $f$ ve stejné komponentě leží nejvýše $M\lambda$ míst pod ní. Odtud $f\in[\ell(K)-v,\ell(K)+w_0)$ pro nějaké $K$.
* **Podpora.** Pro cifru v $X_t$, $t\ge2$, s exponentem $e'$ existují sčítance se začátky $e'$ a $e'+\ell(P_{t-1})$. Odečtením a využitím rozestupu pro koeficienty 0,1,2 se přidá přesně prefix bez průniku. První okno tedy odpovídá $K\subseteq S_{t-1}$. Pouhá různost běžných podmnožinových součtů by zde nestačila.
* **Zpětný krok bez předpokladu o výpůjčkách.** Označím $b_\emptyset=0,\ b_K=\ell(K)-v$ jinak. V těchto bázích mají $X_t$ šířku $w_1$. Násobení disjunktním $A_R$ zvyšuje šířku nejvýš o $h+v$ podle rozvoje po podmnožinách. Pro všechna $Z_t$ stačí $w_1+h+v+\lceil\log_3(r+1)\rceil+1$. Začnu s $D_{p+1}=U$. Předpokládám rozklad $D_t$ na okna podmnožin $S_t$ s nezápornými kusy, položím $E_t=A_{R_t}D_t$. V identitě
$$Z_{t-1}-1=A_{P_{t-1}}(E_t-X_t)$$
porovnám **podepsané** koeficienty, ještě před normalizací. Po nejvýše $r$ násobeních v indukci stačí $w_*$ pro $D$. Absolutní hodnota koeficientu rozdílu obou stran je pod $3^{w_*+2h+2v+1}<3^{\Gamma-v}$. Nejnižší nenulový koeficient by byl dělitelný aspoň $3^{\Gamma-v}$, spor. Při $t\ge2$ pro každou $K\subseteq S_{t-1}$ vezmu kopii v okně $P_{t-1}\cup K$. Je neprázdné, tedy vlevo nezasáhne $-1$. Vpravo je přesně rozdíl kusů $E_t-X_t$ krát 1, pro $K=\emptyset$ krát $3^v$. Dostávám nezápornost i dole. Tím mám indukčně potřebný rozklad až po $D_1$. Argument funguje i pro $q_i=1$ a pro netříděné skupiny.

### Dokončení (N)

Každý kladný násobek $R=\sum_{j<q}3^{jL}$ složím opakovaně modulo $3^{qL}-1$ nahrazením horní části jejím posunem k jednotkám. Výsledek je kladný, nejvýš $3^{qL}-1$, ciferný součet nevzrostl. Jde o $q$ kopií téhož nenulového bloku délky $L$. U násobku $2R$ je blok sudý, protože i modul je násobek $2R$, takže součet bloku je aspoň 2. Platí $s(c_i z)\ge\sigma_i$ pro $z>0$.

V $E_t$ zachovám kopie všech kusů $D_t$ s prázdným doplňkem a všechna jednoprvková doplnění. Různé dvojice obsadí disjunktní okna. Dostanu $s(E_t)\ge s(D_t)+m_t\sigma(R_t)$, kde $m_t\ge1$ je počet nenulových kusů. Pro $2\le t\le p$ odečtu $s(D_{t-1})$ pomocí subaditivity. Na konci přímo $s(A_{R_{p+1}}U)=n\prod_{i\in R_{p+1}}(1+\sigma_i)$, protože smíšená soustava se základy $q_i$ odliší bloky délky $n$ a první faktor pouze zdvojuje jednotky. I prázdná skupina dává $n$. V $X_1=E_1+1$ je spodní kus $D_1$ nenulový díky $3\mid X_1$. Spodní blok po přičtení dává alespoň 1 a nepřeteče do dalšího. Cena jednoprvkového doplňku tím může zmizet jen při $|R_1|=1$, u jediného kusu. Součet po teleskopování tedy činí nejméně
$$n+1+\sum_i\sigma_i-[|R_1|=1]\sigma(R_1).$$
Nad součtem ztrát $d$ zbývá alespoň jednotka z minima některé neprázdné skupiny, neboť $r\ge2$. To je (N).

### Dosažená velikost

Sloupce $j<h$ mají podle (N) cenu $F(A,3^jb)\ge L([r])+n+2$. V $h$ stačí vytvořit $U$, vynásobit posun hlavou $A$ a přičíst 1, tedy nejvýš $L([r])+n+1$. Až teď zvolím jeden dost velký $k$ pro konečně mnoho sloupců afinní věty. Ta překládá skóre do $L_j(N)=3k+F(A,3^jb)$ pro $N=3^kA+b$. Proto pro všechna taková $k$ platí $K(N)\ge h$ a $D(N)\le\sigma([r])+n+1$, bez požadavku rovnosti v $h$.

Volba $n=3,q_1=1,q_i=3$ pro $i>1$ dává $K\ge3^r,D\le3r+3$. Pro **reálné** $D\ge9$ vezmu $r=\lfloor D/3\rfloor-1$. Tím padá každý pevný polynom včetně mezí s aditivní konstantou. Ani růst skutečného defektu zde není pouhý předpoklad, plyne z horní meze níže. Zůstává rozdíl mezi $\liminf\log K_{\max}(D)/D\ge(\ln3)/3$ a $\limsup\le\ln2$.

## W, explicitní práh a horní mez pro $K$

### Kde se bere exponenciální báze

T0031 9–15, 53–97. Využívám přesně konstrukci pokrytí v důkazu Altmanovy věty 4.10. Pro $D=\delta(n)$ vynechám trojky, které lze vytknout za cenu 3 bez změny defektu. Vůdce je efektivně pokryt při $\alpha=1-1/(D+2)$ a $k=\lfloor D/\alpha\rfloor+1$, tedy stupeň nejvýše $k-1\le D+1$. Případ $n=1$ stačí zvlášť. Nechť $t=1+2{,}731/(1-\alpha),\ \beta=\max(512,t),\ c=\log_3(\beta t)$. Z katalogu AZ 1.6 a cen v něm plyne pro vůdce pod $\alpha$ buď hodnota nejvýše 512, nebo $3^j+1$ s $3^j<3/((1-\alpha)\ln3)$. U $T_\alpha$ používám přímo definiční nerovnost a zvlášť prvek 1.

Na úrovni $k$ je $\log_3 f(\mathbf 1)\le ck^2$. V indukci na úroveň $k+1$ stojí součin při $k\ge2$ nejvýše $c(k^2+4)\le c(k+1)^2$, protože oba indexy jsou aspoň 2. Při $k=1$ jsou nejvýše tři faktory. Lineární připojení $b<2\cdot3^{(k+1)/3}$ a případný vůdce přidá nejvýše $(k+1)/3+1+\log_3\beta$. Zbylé dva typy jsou konstanty nejvýše $\beta t$. Tím se hlídá celá suma koeficientů, i když se jednotlivé ciferné součty při násobení chovají špatně.

Multilinearita dává nejvýše $2^{k-1}$ nenulových koeficientů. Každý přispěje nejvýše $2ck^2+2$ a posun příspěvek nemění. Z $\log_3(512\cdot3{,}231)<6{,}75$, $2\log_32<1{,}262$ vychází
$$s(n)\le2^{D+1}P(D),\qquad P(D)=(D+2)^2(14{,}5+2{,}53\log_2(D+2)).$$
Platí i pro $D=\delta_{st}$ aplikací na $3^Kn$. Ostrost báze dává $3^{2^r}-1=2\prod_{i<r}(3^{2^i}+1)$ se součtem $2^{r+1}$ a cenou nejvýše $3\cdot2^r+r-1$. Pro správný směr je potřeba horní mez defektu. Nelze psát $\delta-r\to0$, už tato cena dává $\limsup(\delta-r)\le-1$. Věta W dává opačně $\delta\ge r-O(\log r)$. U repunitů $R_m$ je $s=m$, zdvojení délky a přidání jedné cifry každé zvyšuje $C(R_m)-3m$ nejvýše o 1. Binární průchod má nejvýše $2\lfloor\log_2m\rfloor$ kroků.

### Valuace a součet přes terminální činitele

T0013 15–27, T0048 57–108. Pro nestabilní $n\ne1$ a $m=3^Kn$ jsou všechny faktory po úplném rozdělení podél těsných součinů samy stabilní. Levnější posun jediného by zlevnil posun $m$. Žádný nemůže být 3, protože by to umožnilo vytknout trojku už na předchozím stupni. Pro $w=3^vu$ mezi nimi je $K(u)=v$, protože při $v>0$ je poslední pokles nutně přísný a po něm je $w$ stabilní. Při $v=0$ je to stabilita $w$. Tudíž $K(n)\le\sum v$ a $\sum d_i=D$ s $d_i=\delta(w_i)\ge e$. To dokazuje i opačnou část ekvivalence lineární hypotézy po sečtení přes kladná $v$. Případ $w=3$ se musí vyloučit.

Má-li $v>0$, optimální součet $x+y=w$, $x\le y$, dává $x\le 2\cdot3^{d_i/3}$ z $3\log_3(xy)\le C(w)$ a $w/y\le2$. Dále $\delta(y)<d_i$ (pro $x=1$ je $y\ge3$). Číslo $y$ má dvojky od délky $x$ do $v-1$, takže
$$v\le d_i/3+1{,}64+s(y)/2\le d_i/3+1{,}64+2^{d_i}P(d_i).$$
Přes $t$ kladných valuací konvexita koncentruje přebytek nad $e$ do jednoho členu, $\sum2^{d_i}\le2^D+1{,}08t$. S $t\le D/e<9{,}328D$ vyjde $K\le P(D)(2^D+10{,}1D)+15{,}7D$. Pro stabilní $n$ je odhad automatický. Toto odvození nepoužívá ani (N), ani zobecněné afinní prahy. V kombinaci s KO vychází exponent v $n$ přibližně $0{,}350276+o(1)$, neplyne z něj přesná mez $n^{0{,}35}$.

### Afinní věta

T0003 39–83, T0022 §2 a T0031 45–51,112–122. Používám $B$ pro mez délky malého sčítance jako v T0003. Ve větě s předpokladem $\delta(a3^k+b)\le\Lambda$ stačí
$$k\ge2\lceil2^{\Lambda+2}P(\Lambda)^2\rceil+V_W(\Lambda+1)+3\log_3(b+1)+\log_3(a+b)+3,$$
kde $V_W(d)=\lfloor d/e\rfloor(B(d)+\lfloor2^dP(d)\rfloor)$. Skutečně při dělení na součin jsou defekty aditivní, a proto je součin obou ciferných součtů nejvýše $2^{\Lambda+2}P(\Lambda)^2$. U stabilních cen se stejný výpočet používá na stabilizovaných činitelích, s případnou rezervou přidanou k $\Lambda$.

Rozepíšu mechanismus separace. V těsném součtu s menším sčítancem $x>b$ by druhý člen měl pod $k$ dlouhý blok dvojek z odečtení $x-b$. To odporuje W a mezi na délku $x$. V součinu $df$, $d\le f$, označím $m=s(d)s(f)$ a $L=\lfloor\log_3 b\rfloor$. Rozepíši oba činitele na ciferné jednotky. Celkem $m$ párů vyžaduje při normalizaci nejvýše $m/2$ jednotkových přenosů, každý spotřebuje dvě jednotky. Má-li některý pár exponent $z\in[L+1,k)$, musí nastat alespoň jeden přenos na každém místě od $z$ do $k-1$, protože výsledné cifry jsou tam nulové. Tedy $z\ge k-m/2$. Stejně nelze ani přenést jednotku do místa $L+1$, pokud $k-L-1>m/2$, což náš práh splňuje.

Jednotlivá ciferná jednotka v $f$ dává celou posunutou kopii $d$. Obsahuje-li tato kopie pár pod $L+1$, její konec je nejvýše $L+\lfloor\log_3 d\rfloor\le L+(k+\log_3(a+b))/2<k-m$, takže všechny její páry jsou pod $L+1$. Jinak nemá příspěvek pod $L+1$. Součet celých spodních kopií tedy činí právě $b$, neboť přenos ze spodní části do místa $L+1$ je vyloučen. Odtud $d\mid b,d\mid a3^k$.

Následuje indukce podle $b$. U součtu přejdu k $b-x$, u součinu $d=3^\rho u$ přejdu k $b/d$, $a/u$, $k-\rho$. Defekt nestoupne a pokles členu $3\log_3(b+1)$ pokryje $\rho$. Pro $b=0$ stačí stabilizace hlavy. To dává $C(a3^k+b)\ge3k+F(a,b)$. V opačném směru realizuji minimální cestu. Její násobitele spotřebují nejvýše $\log_3 b$ pozic, protože první přičtený offset je kladný. Z již dokázané nerovnosti a součtu logaritmických cen vychází stabilní defekt počáteční hlavy pod $\Lambda+1$ (použít $3^k\ge3b$). Zbývající exponent stačí k její stabilizaci, pro hlavu 1 stačí jediná pozice. Tím je vyloučen kruh.

## Počty, intervaly a bariéry

**Původní R-0350.** T0028 13–55. Pro $a=\sum3^{\ell_i}+11$, $\ell_r=\ell$, $b=(a+1)/3$ zaručí dost velká poslední mezera stabilitu a rezervu aspoň 3. Čistě trojková cesta platí $s(b)=r+2$, vlastní dělitel stojí rezervu, násobení celou hlavou vyloučí $b<a$. Levné $N=a3^k+b$ s $C(N)\le 3k+C(a)+2$ by mělo defekt pod $r+4$, a proto při uvedeném prahu odporuje $F\ge C(a)+3$. Naproti tomu $3N=a(3^{k+1}+1)+1$ má cenu nejvýše $3k+C(a)+5$. Jde už o pokles v prvním kroku. S $L=\lfloor\log_3 X\rfloor-1$, $r=\lfloor\theta e\log_2 L\rfloor$, $0<\theta<1$, je $(r+5)2^{(r+5)/e}=o(L)$. Výběr $r-1$ míst v intervalu délky $\asymp L$ dává logaritmus počtu $(\theta e/\ln2+o(1))(\ln L)^2$. Například vezmu $r-1$ míst do $L/40$, poslední kolem $L/7$ a $k$ kolem $4L/5$. Pro pevná $\ell,k$ určuje $N$ hlavu podílem, takže není potřeba předpoklad o jednoznačném čtení měnící se mezery.

### Doplnění auditu k náčrtu T0031 137–139

Následuje vlastní spojení W, T0056 31–56 a dichotomie T0053. Nejde o nový evidovaný výsledek kontrolované revize ani o Lean důkaz. **Pro každé $\varepsilon>0$ a všechna dost velká $X$ dostávám**
$$\#U(X)\ge\exp\left((1/\ln2-\varepsilon)(\ln\ln X)^2\right).$$

1. Pro libovolnou neprázdnou množinu $r$ míst od 3 do $\ell$ s maximem $\ell$ zvolím výše uvedená $a,b$. Hornerův zápis dává $C(a)\le3\ell+r+2$. V každé cestě stojí hlava a násobitele aspoň $C_*(a)$ ze subaditivity stabilní ceny. Pokud zbývají na přičtení nejvýše dvě jedničky, pak buď $b=x3^v u$ s $x\in\{1,2\}$, $u\mid a$, nebo $b=(3^v u+1)3^w z$ s $uz\mid a$. Platí $\gcd(a,b)=1$ a $3\nmid b$. První případ by dal $b\le2$, druhý $b-1=3^v u$ s $u\mid a$ a $u\mid a-2$, tedy $u\mid2$. Ale $b-1$ má alespoň dvě nenulové cifry. Proto $F(a,b)\ge C_*(a)+3$ **bez předpokladu stability a bez mezer mezi místy**.
2. Položím $L=\lfloor\log_3 X\rfloor$, $\ell=\lfloor L/8\rfloor$, $k=6\ell$, $r=\lfloor\theta\log_2 L\rfloor$ pro pevné $0<\theta<1$. Pro velké $X$ je $1\le r\le\ell-2$ a $N=a3^k+b<3^{7\ell+1}\le X$. Při nestabilní hlavě počítám přímo $a$. Při stabilní by $C(N)\le3k+C(a)+2$ implikovalo $\delta(N)<r+4$. Afinní práh výše při $\Lambda=r+4$ je nejvýše $4\ell+O(1)+O(2^r(r+6)^6)=4\ell+o(\ell)$. Platí tedy afinní rovnost, což odporuje prvnímu kroku a stabilitě $a$. Proto se $N$ zlevní už při ztrojnásobení.
3. Výstupy z obou případů jsou v disjunktních velikostech a z každého zjistím $a$, z něj pak místa. Dostávám aspoň $\binom{\ell-3}{r-1}$ různých nestabilních čísel. Logaritmus je nejméně $(r-1)\ln((\ell-3)/(r-1))=(\theta/\ln2+o(1))(\ln\ln X)^2$. Vyberu jednou $\theta$ dost blízko 1 a potom práh pro $X$.

Tato verze počítá $U$. Pro samotný první pokles lze navíc omezit menší místa na $[3,\lfloor\ell/10\rfloor]$ a použít stabilitu semínka $3^\ell+c$ s $s(c)=r+2$. Pro úplnost lze stabilitu v tomto podvýběru odvodit přímo. Pro všechna $j\ge0$ má $3^j a$ defekt pod $r+2$ a Hornerovu cenu nejvýše $3(\ell+j)+s(c)$. Všechny poklesy splňují $j\le K(a)\le 2^{r+O(\log(r+2))}=o(\ell)$ podle horní meze. Pro všechna $j\le K(a)$ aplikuji afinní větu s hlavou 1, posunem $3^jc$ a exponentem $\ell+j$. Práh je nejvýše $4\ell/10+o(\ell)$ a $F(1,3^jc)=s(c)$. Všechny tyto sloupce dávají stejnou normalizovanou cenu. Tak odpadá i volba mezi $a$ a $N$. Podvýběr má stejný vedoucí člen logaritmu. Tuto dodatečnou argumentaci doporučuji samostatně oponovat před převzetím.

### Intervaly a omezení metody

T0030 50–109. Pro pevnou délku $L$ vezmu $H=2+\max_{0\le i<L}C(3i+1)$ a $r=H-1$. Nejnižší pozici zvolím nad číslicemi všech $4+i$ a nejvyšší dost vysoko pro stabilitu a rezervu aspoň $H$. Pak $s(b+i)\ge H$ a $b+i<a$. Platí $F(a,b+i)\ge C(a)+H$, zatímco $3N_i=a(3^{k+1}+1)+3i+1$ dává $L_1(N_i)\le3k+C(a)+1+C(3i+1)$. Konečně mnoho posunů má společný práh. Pro stabilní interval od $3^k$ použiji hlavu 1 a konstantní sloupce pro každý offset, zvlášť nulu. V intervalu délky $qL$ vyberu $L$ členů libovolné třídy modulo $q>0$. Obě množiny mají horní Banachovu hustotu 1 a dolní 0, ani jedna proto nemusí mít přirozenou hustotu 1/2, ani její existence není určena.

T0008 19–52. Po oddělení těsných součinů spotřebuje každý vrchol sčítání v kostře alespoň $e$ defektu (u 2 se přechod k 1 už dále nerozvíjí). Při $m\le D/e$ je nejvýše $4^m$ tvarů uspořádaného stromu, $m$ malých sčítanců do $2\cdot3^{D/3}$ a $m+1$ exponentů do $\log_3 X$. Pro $D=O(\ln\ln X)$ je výsledný počet $\exp(O((\ln\ln X)^2))$. To omezuje metody, které samy vynucují tak malý defekt. Nevylučuje to nerovnost $X^c$ jinou cestou.

T0025 15–30, T0053. Při pevném kroku $G$ a lineárním $k$ dávají $r=\lfloor\theta m\rfloor$ míst z $m$ kandidátů logaritmus počtu $mH(\theta)+O(\ln m)$. Délka je nejvýše $m((1+c_0)G+c_1\theta)+O(1)$, pro pevné $r$ určuje délka $\ell$ a tím $k$. K vyvození mocninného počtu stačí exponenciálně početná podrodina s potřebným dolním odhadem nebo s nestabilní hlavou, po případném faktoru 2 za překryv. Její existence je právě nedokázaná část. T0056 řeší dvě pozice podmíněně na správnosti konečného pokrytí, nedává uniformitu v $r$.

T0058 76–119. Každý pokles je první pokles pro některý trojkový posun, tedy $U=\bigcup_{j\ge0}\{n:3^jn\in F_1\}$. Těsný násobek dědí pokles. Z nulové hustoty $U$ by pro pevné nestabilní $x$ plynula nulová hustota $T_x$ ze srovnání s $U(xX)$. KO omezuje výjimky pro každý pevný počet posunů konečným sjednocením množin velikosti $o(X)$. Pro neomezené posuny výměna limity a sjednocení doložena není. Kladná dolní hustota z H-0016 je silnější než pouhé popření $o(X)$. Model relativního defektu v omezeném pásmu není důkaz ani jednoho.

## Další zpřesnění z auditu a kratší důkaz horní meze

Tento odstavec je doplnění recenzenta. Zachovávám $c,\alpha,k$ ze sekce o W. V indukci na velikost polynomů lze odstranit jednu mocninu $k$. Pro $k\ge2$ stačí
$$\log_3 f(\mathbf 1)\le3c(k-1).$$
Při $k=2$ pokryje $3c$ součin až tří konstant, dvojici z $T_\alpha$ s případným násobitelem i připojení $v(fx+b)$, neboť $f(\mathbf 1)\le\beta$, $b<2\cdot3^{2/3}\le\beta$, $v\le\beta$ a $2\beta^2\le(\beta t)^3$. Při přechodu z $k\ge2$ na $k+1$ je pro součiny zásadní $(i-1)+(j-1)=k$ a $i,j\ge2$. Pro připojení sčítance použiji
$$\log_3(v(f(\mathbf 1)+b))\le\log_3(2\beta)+\max\{\log_3 f(\mathbf 1),\log_3 b\}.$$
Zde $\log_3 b<\log_32+(k+1)/3\le3c(k-1)$ a $\log_3(2\beta)\le c$. To uzavírá indukci bez sčítání všech horních mezí pro velikost $b$.

Součet trojkových délek nenulových koeficientů je tedy nejvýše
$$B_0(D)=2^{D+1}(1+3c(D+1))=O(2^D(D+2)\log(D+2)).$$
Platí i pro úroveň 1 přímo z $\beta$. Dostáváme $s(n)\le2B_0(\delta(n))$. Pro $m=3^{K(n)}n$ je při $K>0$ první minimum vůdcem efektivně reprezentovaným bez předřazené mocniny 3. Pro $K=0$ není co dokazovat. Altmanovo lemma 6.1 z [arXiv:1606.03635](https://arxiv.org/pdf/1606.03635) pro bázi 3, nenulový konstantní člen a nezáporné koeficienty dává rovnou
$$K(n)\le\nu_3(m)\le B_0(\delta_{st}(n))-1.$$
Výrok o vůdci tu užívám pro $K>0$. Stabilní násobek 3 obecně vůdcem být nemusí. Alternativní kontrola posledního kroku je elementární. V součtu posunutých koeficientů vezmu část od exponentu nula. Jestliže dosud spojené členy mají hodnotu $z$ a další začíná až nad $\nu_3(z)$, valuace se už nezmění. Jinak po přidání $a3^i$ s $i\le\nu_3(z)$ vzroste trojková délka celého součtu nejvýše o délku $a$, protože $z+a3^i<3^{\mathrm{len}_3(z)+\mathrm{len}_3(a)}$. Seřazením členů vznikne tatáž mez. Není zapotřebí W v plné podobě ani rozklad na terminální činitele. Toto zpřesnění neřeší H-0010 ani přesnou exponenciální bázi pro $K$.

## Kontrola výšky trojí exponenciály R-0310

Prošel jsem i [odkazovaný rukopis PR 30](https://github.com/Polik9000/integer-complexity-lab/blob/32764320a3d6c7f7e135da40c3287abe8b28c435/papers/integer-complexity-drop-patterns/manuscript/main.tex#L636-L651), verzi `32764320a3d6c7f7e135da40c3287abe8b28c435`, zvláště řádky 636–651, 778–802, 821–901 a 973–1011. Přebírám jeho lemma o vkládání a cifernou indukci. Kontroluji jejich použití a všechny prahy v T0003 130–163. Tato kontrola není novou recenzí celého PR 30.

* Z $Q_R=1$ vyjde $Q_0=K+3R+1$. Při plánování odzadu je $D_i=\sum_{\lambda\le i}(G_\lambda+3(R-i)h_\lambda)$ a $g_i=G_i+3(R-i)h_i$, obojí nejvýše $\Gamma=\Delta+3RK$. Každý převzatý pokles před další etapou převyšuje trojnásobek své mezery. Po odpočtu se získá přesně plánovaný seznam.
* Pro $m=\lceil m^*\rceil$ z T0003 stačí odečíst v čitateli $3z_1$ nejvýše $\Gamma+2h+4$ a v rozdílu $3(z_{i+1}-z_i)$ nejvýše $2\Gamma+2h+4$ od $S_i$. Jelikož $S_i\ge W_0-h$, platí přísný růst a $z_1\ge\max\{Z_0,Q_0+K+1\}$. Navíc $W_{R-1}\le2^{R-1}(m+Q_0+2)<2^R m$, takže $z_R\le W_{R-1}/3<P-K$. Tím je (27) a všechny tři volby zbytku mají stejný dostatečný práh. Dosazení $C(t_i)=3z_i+h_i+2\varepsilon_i$ dává $S_i-1-C(t_i)-D_{i-1}=g_i$.
* Píšu $W=W_R$. Je $2^R m\le W\le 2^R(m^*+Q_0+3)$, dolní směr plyne z $W_i=2W_{i-1}+1-h_i$ a $Q_0>K$. Tudíž $P\le2W$. Podmínku (15) pokryje pro každý vstup exponent nad $W^2+2W$, protože $\log_3t_i\le W$, $\beta_i\le W$ a $W_{i-1}S_i/2\le W^2/2$. Hornerův výraz nad běžnou cenou dává $\delta(a_i)<W_i-1$. Pro $H_i=\sum_{\lambda>i}S_\lambda$ platí $\delta_{st}(a_{i-1})+S_i+H_i<W-1$. Zbývá tedy celá jednotka pro argument $V(\Lambda+1)$. Na začátku potřebujeme rezervu $\sum S_i$, pak vždy $H_i+S_i$, což je přesně (30). T0003 85–110 tak pokrývá současnou rovnost i přenos rezervy v každé etapě.
* Při $\ell=\lceil\ell^*\rceil$ a $k_i=\lceil k_i^*\rceil$ je bezpečný zápis $\alpha_i=\log_3a_i<\alpha_{i-1}+k_i^*+2$. V T0003 ř. 155–158 bych zde nahradil +1 hodnotou +2, protože zvlášť zaokrouhluji a zvlášť přičítám $b_i$. Jelikož $L(b_i)\le\alpha_{i-1}+1$ a $\log_3(a_{i-1}+1)\le\alpha_{i-1}+1$, dostávám $\alpha_i\le7\alpha_{i-1}+7\Phi(W)+W^2+5W+14\le7\alpha_{i-1}+8\Phi(W)$. Také $\alpha_0\le8\Phi(W)$. Řešení rekurence je menší než $10\cdot7^R\Phi(W)$ a vejde se do uváděných 17.
* Po dvou logaritmech stačí $\log_2\log_3w\le2W/e$. V posledním kroku $m^*+Q_0+3=21\Phi(h+5)+19Q_0+3K+2\Gamma+3h+21\le21\Phi(h+5)+60(\Delta+RK+K+R+1)$. Použiji součet nejvýše dvakrát maximum a $\log_2(4/e)<5{,}23$, $\log_2 21<4{,}40$, $\log_2 60<5{,}91$. Konečné konstanty tedy obstály i po opravě mezikroku. O dolním řádu růstu minim to nerozhoduje.
