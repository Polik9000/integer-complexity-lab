# Kdy lze zlepšit Balodisovu mez pro Mersennova čísla

**Výsledek k externímu posouzení.** $C(m)$ je minimum počtu listů 1 ve stromu s operacemi $+$ a $\times$ bez sdílení. Pro $k\ge2$ položme $M_k=2^k-1$, $A(k)=C(M_k)-2k$. Na rovnoměrné množině $S(n,s)$ všech $n$-bitových exponentů s přesně $s$ jedničkami včetně první dává Balodisův důsledek 2 u [Iraidse a kol.](https://arxiv.org/pdf/1203.6462v1#page=9) mez $A(k)\le B(k)=n+s-4$.

Pro každý pevný uzavřený interval $I\subset(0,1)$ existují $\gamma_I>0$ a $n_I$ tak, že pro všechna celá $n\ge n_I$ a $s/n\in I$

$$
 \Pr_{S(n,s)}\{A(k)\ge13289n/10000-4\}\le e^{-\gamma_I n}.
$$

Událost v odhadu zahrnuje všechny rovnosti $A(k)=B(k)$ při $s/n\ge3289/10000$. Na $S_r=S(3r,r)$ je $U=2k+4r-4$. Pro nějaké $c>0$ a všechna dost velká $r$ má i událost $C(M_k)\ge U-133r/10000$ pravděpodobnost nejvýše $e^{-cr}$. Tím spíše tentýž odhad platí pro počet skutečných rovností dělený $\binom{3r-1}{r-1}$.

**Důkaz.** Rozklady geometrických součtů pro $p=2,3,5,7$ dávají $A(pq+d)\le A(q)+a_p+d$ s $a_p=1,2,3,4$ a $0\le d<p$. Každá kopie $2^q$ stojí $2q$. Tabulka na 20 160 stavech dává při dělení podle zbytku zápornou střední odchylku po korekci omezeným potenciálem. Přesný zákon řetězce se realizuje uvnitř jedné rovnoměrné cifry, dokud stačí předem zvolené počty faktorů. Po zaplacení zbylých faktorů i selhání dostaneme pevný základ $D$ s průměrnou cenou pod $(13289/10000)\log_2D$. Fourierův odhad v oddělených skupinách bitů dává exponenciální koncentraci průměru přes pozice. Teprve poté podmíníme na přesnou váhu za faktor nejvýše $n$.

**Co zkontrolovat.** [Úplný důkaz](PROOF.md) a `python3 -I research/sparse-exponents/E-synthesis/verify.py` stačí k hlavnímu tvrzení. V §3 se musí rovnoměrnost zachovat po celé historii a očekávání v (4) se nesmí omezit jen na úspěšné dráhy. V §4 je zásadní sestupné pořadí filtrace. Původní Python nekontroloval rozpětí cizího potenciálu. [Oprava a regrese](REPRODUCE.md) nemění kanonický certifikát.

**Přínos a meze.** [Shmerkinova věta 1.11](https://doi.org/10.4007/annals.2019.189.2.1) implikuje potřebný odhad cifer přes [redukci D2](SOURCES.md). Za možný vlastní přínos považujeme konstrukci pevného bloku na exponentu a aplikaci na přesnou váhu. [Nezávislá mez B](COMPLEMENTS.md) dává pod 4 % pro každé celé $r\ge883$. Počátek exponenciálního odhadu není prakticky vyčíslen. Žádné nové přesné minimum ani závěr pro váhu jedna. [D1](D1.md) zůstává bez auditu. Jde o výstup AI s reprodukovaným konečným vstupem, bez lidské recenze a formální verifikace.
