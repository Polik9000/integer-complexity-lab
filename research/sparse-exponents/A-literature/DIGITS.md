# Číslice při pevné binární váze

## Lemma D · exponenciální odhad pro pevný základ

**`PROVEN`, vlastní odvození.** Nechť $D\ge 2$ je pevné celé číslo, které není mocninou dvou, $w$ libovolná pevná reálná funkce na $\{0,\ldots,D-1\}$, $\mu=D^{-1}\sum_{d<D}w(d)$ a $I\subset(0,1)$ uzavřený interval. Pro $n\ge 2$ a $s/n\in I$ vyberme $k$ rovnoměrně mezi $n$-bitovými kladnými celými čísly váhy $s$. Položme

$$
\alpha=\log_2 D,\quad J=\lfloor(n-1)/\alpha\rfloor,\quad
d_j=\lfloor k/D^{j-1}\rfloor\bmod D.
$$

Pro každé $\varepsilon>0$ existují $c>0$ a $n_0$, závislé jen na $D,w,I,\varepsilon$, takové, že pro všechna $n\ge n_0$ a všechna uvedená $s$ platí

$$
\Pr\left(\left|\frac1J\sum_{j=1}^J w(d_j)-\mu\right|>\varepsilon\right)
\le e^{-cn}. \tag{D}
$$

Prvních $J$ pozic počítáme od nejméně významné. Zbývající podíl $\lfloor k/D^J\rfloor$ leží v $[1,2D)$, takže jeho konkrétní cena může v aplikaci přidat jen konstantu. Tvrzení se týká průměru přes pozice. Například pro sudé $D$ má parita nejnižší cifry pravděpodobnost jedničky $(s-1)/(n-1)$, která může být daleko od $1/2$.

### 1. Kterou míru lze podmínit

Pevný vedoucí bit ponecháme roven jedné. Zbývajících $n-1$ bitů $b_i$ na pozicích $0\le i\le n-2$ nejprve zvolíme nezávisle s parametrem $p=(s-1)/(n-1)$. Pro velká $n$ je $p$ v nějakém $[\delta,1-\delta]$, kde $0<\delta<1/2$ závisí jen na $I$. Podmínění na $\sum b_i=s-1$ dává přesně požadovaný zákon. Událost má pravděpodobnost alespoň $1/n$, neboť $s-1$ je modus mezi $n$ možnostmi. To plyne z poměru sousedních binomických pravděpodobností $(n-1-t)p/((t+1)(1-p))$ pro přechod $t\to t+1$.

Stačí tedy uniformní exponenciální odhad v součinové míře. Ztrátu faktoru $n$ pohltí zmenšení $c$. Vše až do závěrečného podmínění se děje **před** fixací váhy.

### 2. Cíl pro jednu frekvenci

Pišme $e(x)=\exp(2\pi i x)$ a $\{x\}=x-\lfloor x\rfloor$. Pro každé pevné celé $h\ne0$ a $\tau>0$ dokážeme s kladným $c_h$ nezávislým na $p$ odhad

$$
\Pr_p\left(\left|\sum_{j=1}^J e(hk/D^j)\right|>\tau J\right)
\le O_{D,h,\tau,\delta}(e^{-c_h J}). \tag{1}
$$

Položme $m_j=\lfloor j\alpha\rfloor$, $x_j=2^{m_j}/D^j=2^{-\{j\alpha\}}$. Zvolíme dvě pevné kladné délky $R,L$. Ponecháme jen $j$, pro něž $m_j\ge R$ a $m_j+L-1\le n-2$. Mizí nejvýše $O_D(R+L+1)$ členů. Definujme

$$
k_j=2^{m_j-R}\left\lfloor k/2^{m_j-R}\right\rfloor,\qquad
Z_j=e(hk_j/D^j).
$$

Odříznuté nízké bity mění každý člen nejvýše o $2\pi |h|\,2^{-R}$. Vezměme $R$ tak velké, že je to méně než $\tau/8$.

Označme $\mathcal F_a$ informaci o všech bitech na pozicích $\ge a$. Máme $Z_j$ měřitelné vzhledem k $\mathcal F_{m_j-R}$. Po fixaci $\mathcal F_{m_j+L}$ zůstává mezi jinými volných $L$ bitů na pozicích $m_j,\ldots,m_j+L-1$. Pro $U_j=\mathbb E_p(Z_j\mid\mathcal F_{m_j+L})$ tudíž

$$
|U_j|\le \prod_{\ell=0}^{L-1}|1-p+p\,e(h\,2^\ell x_j)|
\le F_L(x_j),
$$

kde

$$
F_L(x)^2=\prod_{\ell=0}^{L-1}
[1-2v+2v\cos(2\pi h\,2^\ell x)],\qquad v=\delta(1-\delta).
$$

Další volné bity násobí modul čísly nejvýše jedna. Druhá nerovnost plyne z $p(1-p)\ge v$. Mez je tedy nezávislá na hodnotách všech vyšších bitů.

### 3. Proč je průměr podmíněných očekávání malý

Po roznásobení integrálu $\int_0^1 F_L(x)^2\,dx$ přežije pouze konstantní člen $(1-2v)^L$. V každé jiné volbě je největší vybraná mocnina dvou větší než součet všech menších. Kmitočet $h\sum_\ell \sigma_\ell2^\ell$ s $\sigma_\ell\in\{-1,0,1\}$ proto nemůže být nula, má-li alespoň jeden nenulový člen.

Číslo $\alpha$ je iracionální, protože $D$ má lichého prvočinitele. Pro pevné $L$ tedy

$$
\lim_{J\to\infty}\frac1J\sum_{j=1}^J F_L(x_j)
=\int_0^1 F_L(2^{-t})\,dt
\le \frac{2}{\ln 2}(1-2v)^{L/2}. \tag{2}
$$

Poslední krok používá substituci $x=2^{-t}$ a Cauchyovu nerovnost. Rovnost pro iracionální rotaci plyne pro každou nenulovou celočíselnou frekvenci $a$ ze součtu geometrické řady $J^{-1}\sum_{j\le J}e(aj\alpha)\to0$. Přechod od polynomů k funkci s možným skokem na hranici je popsán v bodě 5.

Zvolme $L$ s pravou stranou pod $\tau/8$ a pak dost velké $n$. I po vynechání krajních členů platí $\sum_j |U_j|\le \tau J/4$. Pořadí voleb je zásadní. Nepotřebujeme rychlost aproximace iracionální rotace pro $L$ rostoucí s $n$.

### 4. Fluktuace kolem podmíněných očekávání

Zvolme pevné $K$ s $K\alpha\ge R+L+1$. V každé třídě $j\bmod K$ čteme ponechané indexy **sestupně**. Pro dříve zpracované $i>j$ je $m_i-R\ge m_j+L$. Všechny dřívější rozdíly $Z_i-U_i$ jsou tedy známy v $\mathcal F_{m_j+L}$, zatímco nový rozdíl má vzhledem k ní podmíněný průměr nula. Nevyžadujeme nezávislost rozdílů ani tříd.

Pro reálnou nebo imaginární část $Y$ takového rozdílu platí $|Y|\le2$. Konvexita exponenciály na $[-2,2]$ a nulový podmíněný průměr dávají

$$
\mathbb E(e^{tY}\mid\mathcal F_{m_j+L})
\le\cosh(2t)\le e^{2t^2}
$$

pro každé reálné $t$, kde druhá nerovnost plyne porovnáním řad. Zde $e^{tY}$ značí obyčejnou reálnou exponenciálu. Iterací po jedné třídě s $b$ členy dostaneme pro odchylku součtu v absolutní hodnotě aspoň $u$ mez $2\exp(-u^2/(8b))$, volbou $t=\pm u/(4b)$.

Pro velká $J$ stojí vynechané členy nejvýše $\tau J/8$. Spolu s ořezem a (2) to znamená, že událost z (1) vyžaduje součet rozdílů o modulu větším než $\tau J/2$. V jedné ze tříd proto reálná nebo imaginární část v absolutní hodnotě přesahuje $\tau J/(4K)$. Použitím $b\le J$ a sjednocením dostaneme například $4K\exp(-\tau^2 J/(128K^2))$. To dokazuje (1).

### 5. Od frekvencí k cenám

Cifra $d_j$ je právě $\lfloor D\{k/D^j\}\rfloor$. Periodická schodovitá funkce $f(t)=w(\lfloor D\{t\}\rfloor)$ má integrál $\mu$. Pro libovolné $\eta>0$ existují reálné trigonometrické polynomy $P_-\le f\le P_+$, jejichž integrály se od $\mu$ liší méně než o $\eta$.

Pro úplnost, nejprve kolem konečně mnoha skoků vyhradíme disjunktní krátké intervaly na kružnici. Pro horní obálku na nich spojíme sousední hodnoty lineárně přes jejich maximum v místě skoku, pro dolní přes minimum. Tím lze učinit chybu integrálů libovolně malou a zachovat obě nerovnosti i v bodech skoku. Stejná konstrukce s globálním maximem a minimem a spojitou přechodovou vahou funguje i pro funkci z (2) u konců intervalu. Každou spojitou periodickou obálku lze stejnoměrně aproximovat konvolucí s jádrem $N^{-1}|\sum_{a=0}^{N-1}e(at)|^2$. Je to nezáporný trigonometrický polynom integrálu jedna a mimo jakékoli pevné okolí nuly je $O(1/N)$ podle geometrické řady. Stejnoměrná spojitost dává aproximaci, přičtení či odečtení její chyby zachová obálku.

Vezměme $\eta<\varepsilon/2$ a pak $\tau$ tak malé, že součet absolutních hodnot nekonstantních koeficientů každého polynomu krát $\tau$ je pod $\varepsilon/2$. Mimo konečné sjednocení výjimek z (1) leží průměr $f$ ve vzdálenosti nejvýše $\varepsilon$ od $\mu$. Protože $J=n/\alpha+O_D(1)$, lze nyní podmínit podle bodu 1. To uzavírá důkaz (D).

**Rozsah.** Lemma nedává společnou nezávislost všech cifer. Při $D=2$ a $s/n\to1/3$ by už pro $w(d)=d$ závěr selhal. Pro proměnné $D=D(n)$ zde není žádný uniformní odhad. Příbuzná práce s Fourierovými součty a změnou základu je v [přehledu pramenů](SOURCES.md). Použité analytické kroky jsou výše dokázány přímo.
