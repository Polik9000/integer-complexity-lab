# D2 · Nezávislá oponentura řídkých exponentů

19. prosince 2026 · [Slepé odvození D1](BLIND.md) · [Primární zdroje a alternativní důkaz lemmatu D](SOURCES.md) · [Kontrola A](audit_a.py) · [Konečné výsledky A a B](audit_b.py) · [Test překážky B](audit_barrier.py)

**A — ACCEPT MINOR CORRECTIONS.** Úplný argument dává exponenciální pokles podílu skutečných rovností. Kanonický certifikát prošel. U cizího CSV může Python přijmout potenciál s příliš velkým rozpětím. V §3.2 uvádím konkrétní vstup i opravu. Pro tvrzení o původnosti doporučuji doplnit Shmerkinovu větu 1.11, z níž lze odvodit i celou exponenciální verzi lemmatu o cifrách.

**B — ACCEPT.** Obě lemmata i přenos výpočetního certifikátu obstály. Pro stejná data stačí místo $r\ge1000$ už $r\ge883$. Překážka se týká rozpočtu počítaného po posledním ztrojení. Nedává dolní odhad na četnost rovností.

## 1. Rozsah, logické závislosti a porovnání s D1

| Vstup | Neměnná revize | Obsah |
|---|---|---|
| [#13](https://github.com/Polik9000/integer-complexity-lab/pull/13) | [536c5ddab793c271b338a2e0a3aad023664e9319](https://github.com/Polik9000/integer-complexity-lab/tree/536c5ddab793c271b338a2e0a3aad023664e9319) | Společný základ, §7.2–7.4, H-0004, EXP-0002/0008/0009 |
| [D1](https://github.com/Polik9000/integer-complexity-lab/blob/6115634a1e76b88e781d3c2ffadb8f192103c703/research/sparse-exponents/D-referee/BLIND.md) | [6115634a1e76b88e781d3c2ffadb8f192103c703](https://github.com/Polik9000/integer-complexity-lab/commit/6115634a1e76b88e781d3c2ffadb8f192103c703) | Samostatně uložen před otevřením kandidátů, beze změny |
| [A, #14](https://github.com/Polik9000/integer-complexity-lab/pull/14) | [5209806eee480e0d86f4a0b855612caebd8df7e5](https://github.com/Polik9000/integer-complexity-lab/tree/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature) | [REPORT.md](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/REPORT.md), lemma B o bloku, lemma D o cifrách, programy a prameny |
| [B, #15](https://github.com/Polik9000/integer-complexity-lab/pull/15) | [8bdfa203a14f51c1e2320ca29714ac12f4453423](https://github.com/Polik9000/integer-complexity-lab/tree/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions) | [REPORT.md](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/REPORT.md), odvození, lemmata 1–2, kód a data |

Při převzetí byly vrcholy A a B shodné se zadáním, 9 a 11 commitů nad #13 bez divergence. #13 byl otevřený na větvi `research/mersenne-root-certificates`, šest commitů před `main` na `3a50deaf2c1aec8e7ec9f1bcbda14746d18ff2e8`. Větev `research/sparse-exponents-d-referee` začíná na #13. V D2 přidávám výhradně nové soubory pod `research/sparse-exponents/D-referee/`. Výstupy jiných souběžných větví nejsou vstupem.

### Přesný výrok a stav

$C(m)$ je minimum počtu listů 1 v konečném stromu s operacemi $+$ a $\times$. Pro $k\ge1$ pišme $M_k=2^k-1$, $A(k)=C(M_k)-2k$. Pro $k\ge2$ má $k$ délku $n$, binární váhu $s=H(k)$ včetně první jedničky a binární mez $B(k)=n+s-4$. Na $S(n,s)$ je $\binom{n-1}{s-1}$ rovnoměrně vážených slov. Na $S_r=S(3r,r)$ je $U(k)=2k+4r-4$ a $E_r$ počítá rovnosti $C(M_k)=U(k)$.

**Věta A, PROVED s konečným certifikátem.** Pro každý pevný uzavřený interval $I\subset(0,1)$ existují $\gamma_I>0$ a $n_I$ tak, že pro všechna celá $n\ge n_I$ a $s/n\in I$

$$
 \Pr_{S(n,s)}\{C(M_k)>2k+1329n/1000\}\le e^{-\gamma_I n}.
$$

Při $\min I>329/1000$ to pro dost velká $n$ platí i pro $A(k)=B(k)$. Speciálně pro jisté $c>0$ a všechna dost velká $r$ je $E_r/|S_r|\le e^{-cr}$. V §5 uvádím zvlášť malé zpřesnění z týchž dat.

| Tvrzení | Status | Co je rozhodující |
|---|---|---|
| Stromy, binární mez a přenos úspory přes příponu | PROVED | §2, včetně účtování všech kopií |
| Hodnoty potenciálu A, (2), rozpětí a druhá kontrola | COMPUTATIONAL | §3.1, všech 20 160 stavů |
| Samotné přijetí libovolného CSV v Pythonu zaručí požadované rozpětí | REFUTED | §3.2, protipříklad se změnou jediné hodnoty |
| A, lemma B o bloku | PROVED | §3.3–3.5 z lokální nerovnosti a rozpětí, bez předpokladu ergodicity skutečných podílů |
| A, lemma D o cifrách | PROVED | §4, také nezávislé [odvození ze Shmerkina](SOURCES.md) |
| Kvalitativní cesta A přes pevnou předponu a globální mocnina H-0004 | PROVED | §6, oddělené cesty s vlastními vstupy |
| B, minimum gramatiky a rovnost pro limsup | PROVED | §7, bez předpokladu nulové limity |
| B, všechny čtyři vrstvy, projekce a její čísla | COMPUTATIONAL | §8, přesná konečná reprodukce |
| B, $25E_r<\lvert S_r\rvert$ pro $r\ge1000$ a limsup pod $38715/10^6$ | PROVED | §7–8 s konečným vstupem, nezávisle na A |
| B, kladný podíl neúspěchů s omezeným rozpočtem | PROVED | §9, dokonce existence kladné limity |
| Přenos z téměř jistého úspěchu neomezené gramatiky B | CONDITIONAL | §10, chybí právě téměř jistý úspěch této gramatiky |
| Samotný úspěch neomezené gramatiky B, optimalita zbývajících stromů, světová priorita | OPEN | §10 a [prameny](SOURCES.md) |

PROVED zahrnuje běžný matematický důkaz, případně s přesně označenou a reprodukovanou konečnou premisou. COMPUTATIONAL označuje samotnou konečnou část. Nepoužívám status formální verifikace. Žádný rozhodující důkaz ani datový vstup předaných revizí nezůstal BLOCKED.

### Kde se slepé odvození shoduje a kde se liší

D1 i A používají tutéž rodinu $2,3,5,7$ a modul $20160$. Taková shoda by připouštěla společnou chybu. Každý přechod A proto níže kontroluji z definic. B poskytuje zcela samostatnou konečnou mez. Pro důkaz A nejsou potřeba D1, B, H-0004 ani přesná minima z archivu.

| Krok | D1 před zpřístupněním A | Posuzované A |
|---|---|---|
| Potenciál | měřítko $10^6$, 30 iterací se stropem, sazba $166/125$, rezerva $1/2000$ | $10^4$, $h_{29}$ s podlahou, volba podle 30. kroku, rezerva $1/10000$ |
| Pevný blok | cykly 100 000 kroků, pevné odstranění modulu a nové nezávislé začátky | společná část $Q^{15}$, druhý moment počtů a deterministické kvóty |
| Cifry | kladná trigonometrická majoranta exponenciály, součin po třídách | komplexní součty, centrování podmíněným průměrem a dvě obálky |
| Přesná váha | původně náhodný první bit, následné podmínění | pevná první jednička, modus zbývajících bitů |

D1 předkládá silnější práh $A(k)\ge166n/125-4$ s mezí $C_\eta e^{-\gamma_\eta n}$ na $[\eta,1-\eta]$, tedy pokrývá i hustotu $41/125$. Na $S_r$ se týká už události $C(M_k)\ge U(k)-2r/125$. Zdejší verdikt je nezávislým posouzením A a B. Silnější číslo z D1 do jejich důkazů nevkládám.

## 2. Kontrola stromů a přenosu ceny

**PROVED.** Všude $q\ge1$. Symbol $x=2^q$ znamená při každém výskytu nový součin $q$ dvojic $(1+1)$. Zápis $x^j$ vyžaduje $j$ těchto součinů. Pro geometrické součty $P_p$ platí $P_{2a+1}=1+x(1+x^a)P_a$. Vynásobení $P_a$ výrazem $(1+x^a)$ pokryje stupně $0$ až $2a-1$ právě jednou.

| $p$ | Strom pro $P_p$ | Počet kopií $x$ | Další listy $a_p$ |
|---:|---|---:|---:|
| 2 | $1+x$ | 1 | 1 |
| 3 | $1+x(1+x)$ | 2 | 2 |
| 5 | $1+x(1+x^2)(1+x)$ | 4 | 3 |
| 7 | $1+x(1+x^3)(1+x(1+x))$ | 6 | 4 |

Výraz $M_qP_p(x)$ používá $M_q$ jednou. Má hodnotu $M_{pq}$, přidá $2q(p-1)+a_p$ listů. Následník $(1+1)X+1$ použije $X$ jednou a stojí další 3. Jeho $d$ opakování stojí $3d$, např. 6 při $d=2$. Po odečtení $2(pq+d)$ vychází

$$
 A(pq+d)\le A(q)+a_p+d,\qquad 0\le d<p.
$$

Zde lze vložit i strom realizující skutečné minimum v $q$. Rovnost cen platí pro zvolenou skladbu stromů. Žádné dělení, rozdíl mocnin ani násobné použití jedné zaplacené kopie se nepočítá jako přípustná zkratka.

$M_1=1$ je zvláštní počátek. Pro binární konstrukci začneme $M_2=1+1+1$ nebo jeho následníkem $M_3$ za 6. Přebytky jsou $-1,0$. Pro $q\ge2$ je $B(2q+x)=B(q)+1+x$ pro bit $x$. Proto $A(k)\le B(k)$ a pro $0\le v<2^\ell$

$$
 B(2^\ell q+v)-A(2^\ell q+v)\ge B(q)-A(q).
$$

Tím je pokryta **libovolná přípona včetně nul**. U vnitřního slova musí nejprve klesnout cena celé předpony. Jedna cesta obsahující ztrojení má směrnici dělitelnou 3, takže nemůže jako afinní funkce souhlasit s binárním prodloužením na dvou různých vstupech. I stejný zbytek a váha mohou vést k jiné úspoře, viz §8.1.

## 3. A · [BLOCK.md](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/BLOCK.md)

Pro každý součin $D$ faktorů z tabulky nechť $w_D(r)$ je minimum ceny nad jejich pořadími včetně násobností. Po spotřebování součinu $b$ zbývá index $(D/b)q+\lfloor r/b\rfloor$. Další faktor dělí $D/b$, takže zbytek i volba pořadí mohou záviset pouze na cifře $r$. Ani při nulovém pomocném zbytku nevynecháme žádný faktor. Obrácením všech kroků při $q\ge1$ vzniká přípustný strom a $A(Dq+r)\le A(q)+w_D(r)$. Zbývá doložit dost malý průměr $w_D$.

### 3.1 Konečný vstup

**COMPUTATIONAL.** [audit_a.py](audit_a.py) nečte vstup od A. Seskupil jsem hrany opačným směrem, každý pár následníka $y$ a cifry $d$ má předchůdce $(py+d)\bmod M$, kde $M=20160=2^6 3^2\cdot5\cdot7$. Po vygenerování $h_{29}$ od nuly s podlahou i pro záporná čísla beru nejmenší minimalizující $p$ pro další iteraci. Samotná kontrola používá přímá dělení $y_j=\lfloor(x+Mj)/p\rfloor$, $0\le j<p$. Nikde není potřeba konvergence iterací.

Pro $S=10000$ a $L_p=\lfloor\log_2(p^{13300})\rfloor$ označme

$$
 T_x=p[S(a_p+(x\bmod p))-h(x)]+\sum_{j<p}h(y_j).
$$

Bitová délka mocnin určuje přesné logaritmické podlahy. Ověřil jsem jak $T_x-pL_p\le-31p$, tak přímo $T_x+p\le\lfloor\log_2(p^{13290p})\rfloor$.

| Kontrola | Výsledek |
|---|---|
| $L_2,L_3,L_5,L_7$ | $13300,21080,30881,37337$ |
| Počty akcí ve stejném pořadí | $15498,2875,1317,470$ |
| Minimum, maximum a rozpětí $h$ | $-28668,\ 45987,\ 74655<80000$ |
| Maximum $(210/p)(T_x-pL_p)$ | $-6615<-6510$, poprvé $x=10146$ |
| Minimum $\lfloor\log_2(p^{13290p})\rfloor-T_x-p$ | $24$, poprvé $x=16667$ |
| Soubor bez záhlaví, LF | 153 704 bajtů, bajtově shodný s generátorem A |

SHA-256 je `e3e8e0d67356f1aacda1e4719d6e2b322ce439df897ea4279b02f2a7f4d29caa`. Shodný otisk kontroluje identitu dat, matematickým testem jsou jednotlivé nerovnosti.

### 3.2 První sporné místo a lokální oprava

**REFUTED** je silnější interpretace, že úspěšný návrat [certificate.py](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/certificate.py) s `--check` pro libovolný soubor sám vynutí i rozpětí použité ve (3). Funkce `check` na řádcích 60–79 obě krajní hodnoty jen vrátí. Přechod od lokálních nerovností k chybě $+8$ vyžaduje samostatnou kontrolu.

U zvolených akcí nemá 382 stavů žádnou vstupní hranu. V prvním z nich, $x=23$, změňme řádek 24 CSV z `2808,2` na `1002808,2`. Vlastní levá strana (2) klesne o $2\cdot10^6$, ostatní se nezmění. Python vrací úspěch včetně čtyř záporných kontrol, ale rozpětí je $1031476>80000$. Mutace má SHA-256 `70537d45cfe6d2fec3333df06e84839da5391580ec9744cac39a7898dfaa2d38`. [replay.mjs](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/replay.mjs) ji odmítá na řádku 24, stejně jako má vlastní kontrola rozpětí.

Doporučená změna po kontrole typů v `check` a před průchodem stavů je

```python
require(max(h) - min(h) < 8 * SCALE, "potential span")
```

Doporučuji také přidat tuto mutaci do regresních testů. Pokud je cílem pouze ověřit (2), stačí přesně tak omezit popis rozhraní a nechat kontrolu rozpětí volajícímu. Pro identitu konkrétního svědka lze navíc porovnat otisk. **Kanonický důkaz je platný.** Autor A rozsah uvádí výslovně, druhý ověřovač jej vynucuje a nezávislý výpočet jej potvrdil. Protipříklad se týká pokrytí testem. Nevyvrací (3) ani cílovou větu.

### 3.3 Od lokální nerovnosti ke kvótám

**PROVED.** Pišme $H_0=h/S$, $\lambda=1329/1000$ a $g(x)=a_p+(x\bmod p)-\lambda\log_2 p$. V abstraktním řetězci volíme každý $y_j$ se stejnou pravděpodobností. Po dělení (2) číslem $pS$ je

$$
 g(x)+QH_0(x)-H_0(x)
 \le -31/10000+(1{,}33-\lambda)\log_2p
 \le -1/10000.
$$

Směr zaokrouhlení je bezpečný, protože $L_p/S\le1{,}33\log_2p$ a $\log_2p<3$. Sečtením a odečtením koncových členů dostáváme pro každý počáteční zákon $\mathbb E\sum_{i<t}g(X_i)\le-t/10000+8$.

Volba $j=0$ sníží stav na nejvýše polovinu v každém kroku, nula při ní zůstane nulou. Protože $2^{15}>M$, má každý řádek $Q^{15}$ hmotnost alespoň $\beta=7^{-15}$ v nule. Po odečtení $\beta\delta_0$ a dělení $1-\beta$ je zbytek stochastický. Dostáváme kontrakci v totální variaci s faktorem $1-\beta$. Na konečném prostoru existuje hromadný bod Cesàrových průměrů a posun mění průměr nejvýše o $1/m$ po $m$ krocích. Jde o stacionární zákon $\pi$, kontrakce dává jednoznačnost. Stavy bez vstupní hrany z §3.2 tomu nebrání.

Označme $\pi_p=\pi\{x:p(x)=p\}$ a $N_p$ počet voleb $p$ za $t$ kroků. Pro indikátory centrované kolem $\pi_p$ jsou diagonální druhé momenty nejvýše 1. U dvojice $i<j$ je po podmínění na $X_i$ absolutní hodnota střední hodnoty druhého centrovaného členu nejvýše $(1-\beta)^{\lfloor(j-i)/15\rfloor}$. První člen má modul nejvýše 1. Součet geometrických mezí od odstupu 0 je $B_0=15/\beta$. Tedy

$$
 \mathbb E(N_p-t\pi_p)^2\le t(1+2B_0).
$$

Toto je odhad kolem $t\pi_p$ i při nestacionárním startu. Nevyžaduje nezávislé návštěvy. Pro celé $u\ge1$ vezměme $t=u^3$, $b_p=\lceil t\pi_p+u^2\rceil$ a $D=M\prod p^{b_p}$. Překročení kvóty vyžaduje odchylku větší než $u^2$. Sjednocením přes čtyři faktory vyjde pravděpodobnost nejvýše $4(1+2B_0)/u$. Všechny kvóty jsou deterministické. Stacionární zákon je určen konečným racionálním systémem.

### 3.4 Skutečné dělení v rámci jediné cifry

**PROVED.** Pro rovnoměrné $r<D$ začneme $r=x+Mz$. Po každé přípustné historii stavů má skrytá část $z$ podmíněně rovnoměrný zákon na intervalu délky rovné součinu zbývajících kvótových činitelů. Na začátku to plyne z rozkladu podle $M$. Je-li volba $p(x)$ dovolena, dělí tuto délku. Při $z=pz'+j$ jsou tedy $j,z'$ nezávislé rovnoměrné ve svých rozsazích a

$$
 \lfloor(x+Mz)/p\rfloor=y_j+Mz'.
$$

Hodnoty $y_j$ jsou různé, menší než $M$, s krokem $M/p$. Cena je určena $x$, protože $p\mid M$. Ani podmínění na další stav tak neomezí $z'$ nad uvedený interval. Rozhodnutí, zda kvóta stačí, je známo z historie před odhalením další části. To uzavírá indukci. Rezerva v samotném $M$ se zatím nečerpá.

Při prvním nedovoleném kroku lze abstraktní řetězec dokončit s novou náhodností podle $Q$. Selhání je právě událost, že v dokončeném řetězci některé $N_p>b_p$. Počty jsou neklesající. Skutečné pořadí při selhání lze zvolit celé od začátku pevně. Pro každou cifru tak máme přípustné pořadí, jeho cena je aspoň $w_D(r)$. Žádná vlastnost konkrétního $k\in S_r$ se zde nepředpokládá.

**COMPUTATIONAL.** Pro $x=0,1,105,110,210,637,10146,16667,20159$ a $0\le z<210$ jsem řídil dělení přímo na $x+Mz$ do první chybějící kopie. Každá z 669 odlišných historií při daném startu měla násobnost $210/\prod p_i$. Po délkách 1–4 vyšlo $765,327,193,605$ z celkem 1890 vstupů.

### 3.5 Selhání a zbylé dělitele je nutné zaplatit

**PROVED.** Všech faktorů je nejvýše $t+4u^2+14$ včetně deseti v $M$. Každá cena po odečtení $\lambda\log_2p$ má modul nejvýše 10 a celkem se odečte přesně $\lambda\log_2D$. Na úspěšné dráze zbývá doplatit nejvýše $10(4u^2+14)$. Na selhání srovnáme celé náhradní pořadí s celou sumou za $t$ kroků řetězce, rozdíl je nejvýše $10(2t+4u^2+14)$. Sečtením po všech drahách, bez záměny podmíněného a nepodmíněného průměru, vyjde

$$
 \mathbb E w_D-\lambda\log_2D
 \le -t/10000+8+10(4u^2+14)
       +40(2t+4u^2+14)(1+2B_0)/u .
$$

Po dělení $t$ jsou kladné členy nejvýše $188/u+800(1+2B_0)/u$. Stačí tedy $u=10^9(1+2B_0)=142426845298291000000000$, což jsem ověřil i celočíselně. Rozdíl je ostře záporný. Základ je pevný před volbou délky vstupu, obsahuje lichý prvočinitel a kvóty lze definovat bez vypsání všech $D$ cifer. Obrovská velikost omezuje praktické vyčíslení počátku platnosti.

## 4. A · [DIGITS.md](https://github.com/Polik9000/integer-complexity-lab/blob/5209806eee480e0d86f4a0b855612caebd8df7e5/research/sparse-exponents/A-literature/DIGITS.md)

**PROVED.** Pevné jsou celé $D\ge2$ jiné než mocnina dvou, reálná funkce $w$ na jeho cifrách, kompaktní interval $I\subset(0,1)$ a $\varepsilon>0$. Položme $\alpha=\log_2D$, $J=\lfloor(n-1)/\alpha\rfloor$ a $\mu=D^{-1}\sum w(d)$. Od jistého $n$ je $J>0$. Cílem je odchylka průměru přes posledních $J$ cifer od $\mu$ o více než $\varepsilon$ s pravděpodobností nejvýše $e^{-cn}$.

1. **Zákon před podmíněním.** Vedoucí jednička je pevná. Pro $n-1$ volných bitů volíme nezávisle $p=(s-1)/(n-1)$. Na všech uvažovaných vrstvách je pro velká $n$ parametr v $[\delta,1-\delta]$ pro jisté $0<\delta<1/2$. Poměr sousedních binomických pravděpodobností ukazuje, že $s-1$ je modus. Jeho hmotnost je nejméně $1/n$. Podmínění dá přesně rovnoměrný zákon na $S(n,s)$ a použije se teprve na konci.
2. **Ořez.** Pro pevné $h\in\mathbb Z\setminus\{0\}$ a $\tau>0$ uvažujme $e(hk/D^j)$, kde $e(x)=\exp(2\pi i x)$. Pro $m_j=\lfloor j\alpha\rfloor$ ponechme $R\le m_j\le n-1-L$. Ztrácí se $O_D(R+L+1)$ pozic, protože $m_j$ roste aspoň o jednu a $m_J\le n-1$. Vynulování bitů pod $m_j-R$ změní člen nejvýše o $2\pi|h|2^{-R}$. Zvolíme $R$ dávající méně než $\tau/8$. Ponechané bity $m_j,\ldots,m_j+L-1$ leží mimo pevný vedoucí bit.
3. **Podmíněný průměr.** Nechť $Z_j$ je oříznutý člen, $\mathcal F_a$ zná bity na pozicích alespoň $a$ a $U_j=\mathbb E(Z_j\mid\mathcal F_{m_j+L})$. Při $x_j=2^{m_j}/D^j=2^{-\{j\alpha\}}$ poskytuje $L$ volných bitů faktory $1-p+p\,e(h2^\ell x_j)$. Ostatní volné bity nezvětšují modul. Pro $v=\delta(1-\delta)$ a nezápornou odmocninu je tedy $|U_j|\le F_L(x_j)$, kde

$$
 F_L(x)^2=\prod_{\ell=0}^{L-1}
 \left(1-2v+2v\cos(2\pi h2^\ell x)\right).
$$

4. **Průměr obálky.** Ve Fourierově rozvoji vybíráme z každého faktoru nejvýše jeden ze znaků s frekvencí $\pm h2^\ell$. Největší vybraná mocnina dvou převyšuje součet všech menších. Konstantní člen je proto $(1-2v)^L$ a rovná se integrálu $F_L^2$ na $[0,1]$. Nevyžaduje se nezávislost kosinů. Kdyby $\alpha$ bylo racionální, byla by kladná mocnina $D$ mocninou dvou. Geometrická řada tedy dává rovnoměrné rozdělení $\{j\alpha\}$ pro každou pevnou trigonometrickou aproximaci. Substituce $x=2^{-t}$ a Cauchyova nerovnost dávají

$$
 J^{-1}\sum_{j=1}^J F_L(x_j)\ \longrightarrow\
 \frac1{\ln2}\int_{1/2}^1 F_L(x)\,\frac{dx}{x}
 \le \frac2{\ln2}(1-2v)^{L/2}.
$$

Zvolíme pevné $L$ s pravou stranou pod $\tau/8$, pak velké $n$. Suma $|U_j|$ na ponechaných místech je nejvýše $\tau J/4$. Vypuštění členů nezáporné majoranty ji nezvyšuje. Na rychlosti iracionální rotace při měnícím se $L$ nic nezávisí.

5. **Směr filtrace.** Zvolíme $K$ s $K\alpha\ge R+L+1$. V jedné třídě modulo $K$ postupujeme sestupně. Je-li $i>j$ dříve zpracovaný index, pak $m_i-R\ge m_j+L$. Jak $Z_i$, tak $U_i$ jsou už měřitelné vzhledem k $\mathcal F_{m_j+L}$. Nový rozdíl $Z_j-U_j$ má vzhledem k ní nulový průměr. Pro každou jeho reálnou nebo imaginární složku $Y$ je $|Y|\le2$, což dává konvexitou $\mathbb E(\exp(tY)\mid\mathcal F_{m_j+L})\le\cosh(2t)\le\exp(2t^2)$. Iterací a volbou $t=\pm u/(4b)$ dostaneme při $b>0$ členech oboustrannou mez $2\exp(-u^2/(8b))$. Prázdné třídy se vynechají.
6. **Konstanty.** Vynechané pozice a ořez stojí každý nejvýše $\tau J/8$, průměry $\tau J/4$. Při překročení $\tau J$ musí v některé třídě jedna složka překročit v absolutní hodnotě $\tau J/(4K)$, jinak trojúhelníková nerovnost dává nejvýše $\tau J/2$ pro centrovaný součet. Použitím $b\le J$ vyjde $4K\exp(-\tau^2J/(128K^2))$. Mezi třídami se používá sjednocení.
7. **Od frekvencí k ceně.** Platí $d_j=\lfloor D\{k/D^j\}\rfloor$, včetně hranic. Periodický schod $w(\lfloor D\{x\}\rfloor)$ obložíme spojitými funkcemi, které v malých okolích skoků přecházejí přes příslušné minimum a maximum. Zahrnou správnou hodnotu i ve skoku, včetně 0 na kružnici. Fejérovo jádro má integrál 1 a mimo každé pevné okolí nuly má hodnotu $O(1/N)$ pro řád $N$. Stejnoměrná aproximace a následný posun o chybu dají polynomiální obálky s chybou integrálu pod $\varepsilon/2$. Stejný argument řeší spojení konců v bodě 4. Zvolíme $\tau$ tak, aby součet modulů nekonstantních koeficientů každé obálky krát $\tau$ byl pod $\varepsilon/2$. Frekvencí je konečně mnoho. Protože $J=n/\alpha+O_D(1)$, po podmínění z bodu 1 se faktor $n$ i konečné konstanty pohltí do zmenšeného kladného exponentu.

**REFUTED** jsou dvě možná zesílení. Pro $D=2$, $w(d)=d$ a $S_r$ jde průměr přes zbývající bity k $1/3$ místo $1/2$. Také pro sudé $D$ s lichým faktorem má nejnižší cifra pravděpodobnost lichosti $(s-1)/(n-1)$, takže jednotlivé cifry obecně nejsou rovnoměrné. Důkaz používá pouze průměr přes pozice. O měnícím se $D(n)$ nic neříká.

## 5. A · Přechod k asymptotické větě

**PROVED.** Nejprve fixujeme $D$ z §3, $\mu=D^{-1}\sum w_D$ a $\Delta=\lambda\alpha-\mu>0$. Pro každé $n$-bitové $k$ máme $D^J\le2^{n-1}<D^{J+1}$, tedy $1\le q=\lfloor k/D^J\rfloor<2D$. Na této konečné množině vezměme horní konstantu $K_D$ pro přebytek, včetně $M_1=1$. Použijeme §4 s pevnou chybou $\Delta/2$. Mimo výjimky

$$
 C(M_k)-2k\le K_D+\sum_{j=1}^J w_D(d_j)
 \le\lambda n+K_D-J\Delta/2 .
$$

Jelikož $J\to\infty$, pravá strana je nakonec pod $\lambda n$. Platí-li $s/n\ge329/1000+\eta$ s pevnou $\eta>0$, je úspora alespoň $s-329n/1000-4>0$ pro velká $n$. Na $S_r$ je to $13r/1000-4$, kladné pro $r\ge308$. Současně musí platit $3r\ge n_I$. **Číslo 308 samo není prahem asymptotické věty.** Lze vzít $c=3\gamma_I$ pro interval obsahující $1/3$. Přísně levnější strom vylučuje rovnost pro skutečné minimum přes všechny stromy. Opačná implikace z neúspěchu jedné konstrukce by byla chybná.

### Dodatek D2 z rezervy A

**PROVED, nad rámec formulace A.** S touž tabulkou a kvótami lze vzít $\lambda'=13289/10000$. Z $7^{16}=33232930569601<35184372088832=2^{45}$ plyne $\log_2p<45/16$. V §3.3 tak máme přírůstek nejvýše

$$
 \frac{-31+11\log_2p}{10000}<-\frac1{160000}.
$$

Přitom $988/10^9<1/160000$ a mez 10 v §3.5 zůstává. Získáme pevnou $\Delta'=\lambda'\alpha-\mu>0$. V posledním kroku stačí počkat na $K_D-J\Delta'/2<-4$. Pro každý kompaktní $I\subset(0,1)$ tedy jistá $\gamma>0$ dává pro všechna dost velká $n$ a $s/n\in I$

$$
 \Pr_{S(n,s)}\{C(M_k)-2k\ge13289n/10000-4\}\le e^{-\gamma n}.
$$

V důsledku je pro rovnosti přípustná i levá hranice $s/n=3289/10000$. Na $S_r$ je výjimečná už událost $C(M_k)\ge U(k)-133r/10000$. Jde o přímé použití certifikátu A, které nevyžaduje silnější tabulku D1.

## 6. A · Další tvrzení, H-0004 a kratší důkaz limity

**COMPUTATIONAL.** [audit_b.py](audit_b.py) rozepisuje 272 stromů pro $1\le q\le16$, všechny čtyři dělitele a všechny zbytky, kontroluje hodnoty i počet listů. Pro 35–39 sestavuje vlastní stromy, pro 40–69 kontroluje archivní stromy a pro 70–127 použije binární prodloužení. Z 93 cen je přísných 87, zbývají 64–69. U 127 stojí cesta přes 63 celkem 260 listů a přes 42 celkem 259. Přesná binární rovnost u těch šesti případů z kontroly horních cen neplyne.

**PROVED.** V délce 6 tedy stačí pro možnost rovnosti předpony 32, 33, 34. Jejich limitní hmotnost na $S_r$ je $(2/3)^5+2(1/3)(2/3)^4=64/243$. Toto číslo je horní mez daného testu.

**COMPUTATIONAL.** Pro $D=2^a3^b$ jsem nejprve minimalizoval samostatné součty cifer a přidal $a+2b$ až na konci. Pro $D=96,192,9216,1769472$ vyšly součty $945,2161,176545,52526047$ a všechny histogramy se shodují. Pro $D_0=1769472=2^{16}3^3$ souhlasí také otisk vektoru cen a moment

$$
 F=D_0^{-1}\sum_{d<D_0}(6/5)^{w_{D_0}(d)}
 =\frac{1353593804143891084715495443065408}{5684341886080801486968994140625}.
$$

Z přepočtu platí $2^{105}<96^{16}$, $D_0^{293}>2^{6080}$, $D_0 F^{300}<(6/5)^{9120}$, $4(15/16)^{600}<(7/8)^{279}$ a $\lfloor\log_2(D_0^{10000})\rfloor=207548$.

**PROVED s těmito údaji.** Pro základ 96 dává $945/96<(3/2)\log_2 96$. Na úplné vrstvě tohoto základu jsou koncové cifry nezávislé rovnoměrné, vedoucí cifru stačí zaplatit konstantou. Slabý zákon velkých čísel a obdobný binární odhad pro $B$ dají globální hustotu nula. Neúplný poslední interval lze shora doplnit a sečíst úplné intervaly s geometricky rostoucí velikostí.

Pro kvantitativní verzi rozdělme rovnosti v bodě $c_0\log_2 k$, $c_0=293/200$.

- Jestliže $A(k)\ge c_0\log_2 k$ v $[D_0^t,D_0^{t+1})$, musí cena koncovky dosáhnout alespoň $(152/5)t-O(1)$, protože $c_0\log_2 D_0>6080/200$. Součet vah dává počet $O((D_0F(6/5)^{-152/5})^t)=O(D_0^{299t/300})$.
- Při $B(k)\le c_0\log_2 k$ v $[2^t,2^{t+1})$ je za vedoucím bitem nejvýše $93t/200+O(1)$ jedniček. Pro $v=7/8<1$ má každá taková koncovka váhu aspoň $v^{93t/200+O(1)}$. Počet je $O(((1+v)v^{-93/200})^t)=O(2^{299t/300})$. Umocnění na 600 dává právě poslední momentovou nerovnost.

Po součtu obou řad je globální počet do $X$ roven $O(X^{299/300})$. **REFUTED** je obecná inference z takového počtu na mizivý podíl v $S_r$. Protipříkladem množiny je sjednocení všech $S_r$. Ze Stirlingova vzorce nebo odhadu modu binomického rozdělení v A §3 je $\binom{3r-1}{r-1}=\binom{3r}r/3=\Theta(2^{3rh_2(1/3)}/\sqrt r)$, kde $h_2$ je binární entropie. Sjednocení do $X$ má velikost $O(X^{h_2(1/3)})$, přičemž $h_2(1/3)=\log_2 3-2/3<299/300$, a obsahuje celé vrstvy.

Také záporný výsledek pro ladění jediného prahu je korektní. Poměr $52526047/(D_0\log_2 D_0)$ leží mezi $1{,}430$ a $1{,}431$. Pro práh nejvýše $4/3$ má vysoká cena tohoto návodu na úplných vrstvách podíl jdoucí k jedné. Na $S_r$ to pro stejný návod plyne i z §4. Nad $4/3$ zabere nízká binární větev celé velké $S_r$. U $93/200$ navíc dominuje poslední binomický člen v příslušném ocasu až na konstantu díky poměru sousedních členů oddělenému od 1. Jeho exponent $h_2(93/200)$ převyšuje $h_2(1/3)$. Tyto závěry neomezují levnější návody.

**PROVED, alternativní cesta k limitě.** Mezivýsledek de la Bretèche, Stolla a Tenenbauma v [§2.1 původního článku](https://www.numdam.org/item/10.5802/aif.3300.pdf#page=5) dává pro pevné $p\in(0,1)$ normální četnosti jednotlivých cifer základu $D$ v pravděpodobnosti při nezávislých binárních bitech. Vedoucí jednička stojí faktor $1/p$, při ní se počet sledovaných cifer liší od potřebného o $O_D(1)$. Jestliže cena na bit je ostře pod $1+p$, koncentrace binární váhy i četností v $D$ vylučuje těsnost s pravděpodobností jdoucí k jedné.

Nejprve fixujeme délku předpony $m$. Její konkrétní slovo s $j$ jedničkami má při $s/n\to p$ pravděpodobnost $(s-1)_{\underline{j-1}}(n-s)_{\underline{m-j}}/(n-1)_{\underline{m-1}}\to p^{j-1}(1-p)^{m-j}$, kde jde o klesající faktoriály. Nutnost těsné předpony a konečný součet dávají horní mez pro limsup. Teprve poté vezmeme $m\to\infty$. Na pevné váze mají dva různé volné bity kovarianci $-p_n(1-p_n)/(n-2)$ pro $n>2$, $p_n=(s-1)/(n-1)$. Pouhé $o(1)$ v součinové míře nelze vydělit pravděpodobností přesné váhy řádu $r^{-1/2}$ a usoudit stejnou limitu.

## 7. B · [TRANSFER.md](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/TRANSFER.md)

### 7.1 Gramatika a její minimum

**PROVED.** V obou variantách je $G_i(k)$ minimum přebytku v dané gramatice. Počátky jsou 2, 3 a u $i=1$ také archiv 20–69. Poslední operace je buď začátek, nebo krok z $\lfloor k/p\rfloor\ge2$ za $p-1+(k\bmod p)$ pro $p=2,3$. Všechny indexy lze projít vzestupně a §2 dává $A(k)\le G_1(k)\le G_0(k)\le B(k)$.

V popisu EXP-0009 se samostatným $+1$ po násobení nemůže v minimální cestě následovat $p$ takových kroků. Náhrada $pq+p$ cestou $p(q+1)$ ušetří $p-1$. Z 1 se prvním krokem dostaneme do 2 nebo 3 s cenou alespoň rovnou ceně dostupného začátku. Dva přírůstky z 2 lze zlevnit zdvojením, 3 lze rozvinout jako následníka 2. V archivu platí $c_1(s+1)\le c_1(s)+1$ pro $20\le s<69$ a $c_1(69)=B(69)$, takže úvodní přírůstky pohltí další začátek nebo se na hranici 69 přejde na binární cestu. Spolu s opačnou inkluzí po rozepsání cifer to dokazuje shodu minim. Při shodě ceny rozhodují počet ztrojení, počátek a kód. U stejného počátku a cíle nemůže být jedna cesta vlastní předponou druhé, neboť exponent přísně roste. Lexikografické rozhodnutí proto zůstává platné i po stejném prodloužení.

### 7.2 Lemma 1 pro libovolný strom předpon

**PROVED.** Nechť $\mu$ je zákon vedoucí jedničky a dalších nezávislých bitů s $p=1/3$. Pro strom uzavřený na neprázdné předpony označme $A_m$ událost příslušnosti prvních $m$ bitů a $A_\infty=\bigcap_m A_m$. Pro skutečné rovnosti přidáme slovo 1 a použijeme §2. Nechť $J_r$ je přesná váha $r$ na $3r$ bitech. Pak hledaný podíl je $\mu(A_{3r}\mid J_r)$.

Konkrétní $m$-bitové slovo váhy $j$ má poměr podmíněné a původní hmotnosti

$$
 R_j=\frac{\binom{3r-m}{r-j}}{\binom{3r-1}{r-1}}\frac{3^{m-1}}{2^{m-j}},
 \qquad\frac{R_{j+1}}{R_j}=\frac{2(r-j)}{2r-m+j+1}
$$

na přípustných sousedních vahách. Pro $m=3a$ je maximum při $j=a$, i když $r=a$ a přípustná je pouze tato váha. Po zkrácení faktoriálů

$$
 R(r,a)=\prod_{x=r-a+1}^r f(x),\qquad f(x)=\frac{9x(2x-1)}{2(3x-1)(3x-2)}.
$$

Při porovnání $f(x)-f(x+1)$ po vynásobení oběma jmenovateli zbude $162x^2+18x-36>0$ pro $x\ge1$. Tedy $\mu(A_{3r}\mid J_r)\le R(r,a)\mu(A_{3a})$ i při nahrazení $A_{3a}$ nadmnožinou měřitelnou na prvních $3a$ bitech. Pro pevné $a$ jde $R(r,a)$ k 1. Následným $a\to\infty$ dostáváme horní směr.

Pro druhý směr položme $p_r=\mu(J_r)$, $Z_N=\sum_{r=1}^N{\bf1}_{J_r}$, $D_N=\mathbb E Z_N$. Při váze $r$ je první bit v nepodmíněném modelu $3r$ bitů jedničkou s pravděpodobností $1/3$. Proto $p_r$ souhlasí s nepodmíněnou binomickou hmotností modu a je alespoň $1/(3r+1)$. Tudíž $D_N\to\infty$. Pro $s<r$ má nový úsek nezávisle požadovanou váhu s pravděpodobností $p_{r-s}$. Rozvoj čtverce dává

$$
 \mathbb E Z_N^2=D_N+2\sum_{s<r\le N}p_sp_{r-s}\le D_N+2D_N^2.
$$

Pro pevné $m$ konverguje $\mathbb E({\bf1}_{A_m} Z_N)/D_N$ k $\mu(A_m)$ jako vážený průměr z §6. Chyba po nahrazení $A_m$ průnikem je podle Cauchyovy–Schwarzovy nerovnosti nejvýše $\sqrt{(2+1/D_N)\mu(A_m\setminus A_\infty)}$. Mizí po $m\to\infty$ stejnoměrně pro velká $N$. Jelikož $A_\infty\subset A_{3r}$, je dolní limita vážených průměrů podmíněných podílů aspoň $\mu(A_\infty)$. Horní limita jednotlivých podílů je aspoň tak velká. Celkem

$$
 \limsup_{r\to\infty}\mu(A_{3r}\mid J_r)=\mu(A_\infty).
$$

**REFUTED, možné zesílení na obyčejnou limitu pro všechny stromy.** Jelikož $p_r=O(r^{-1/2})$, vyberme rostoucí $r_i$ se $\sum_i p_{r_i}<1/2$. Odřízněme všechny předpony, které v některé délce $3r_i$ zasáhnou $J_{r_i}$, i jejich potomky. Strom je uzavřený na předpony, má pravděpodobnost nekonečného přežití přes $1/2$, ale podmíněný podíl je podél $r_i$ nulový. Použití horní limity v B je tedy podstatné.

### 7.3 Přechody podílů a projekce

**PROVED.** Pro $q_i=\lfloor n/3^i\rfloor\ge2$, $t_i=q_i\bmod3$ je $a_i$ přebytek ceny existujícího stromu. Z $q_i=3q_{i+1}+t_i$ a $q'_i=2q_i+x_i$ plyne

$$
 x_{i+1}=\lfloor(2t_i+x_i)/3\rfloor\in\{0,1\},\qquad
 t'_i=2t_i+x_i-3x_{i+1}.
$$

Zbývá porovnat binární cenu $a_i+1+x_i$ s ternární $a'_{i+1}+2+t'_i$. Na nejhlubší úrovni $J$ zůstane první možnost. Pro $g_i=a_{i+1}+2+t_i-a_i\ge0$ a $s_i=a_i+1+x_i-a'_i$ dostáváme odečtením binární ceny od ternární

$$
 e_i=(a'_{i+1}+2+t'_i)-(a_i+1+x_i)
 =g_i+t_i-2x_{i+1}-s_{i+1},
 \qquad s_J=0,\quad(g'_i,s_i)=(\max(e_i,0),\max(-e_i,0)).
$$

Pro $s_0>0$ je zlepšena celá předpona. Jinak $a'_0=B(2n+x_0)$. K porovnání dalších voleb stačí $n\bmod 3^J$ a rozdíly $g_i$. Každý reprezentant stavu si nese existenci vlastních svědků. Po zkrácení na hloubku $j$ zůstávají platné všechny již získané stromy úrovní $0,\ldots,j$ včetně těch, které dříve využily hlubší podíly. Jejich složení není třeba rekonstruovat z nového zbytku. Ztratí se jen některé budoucí možnosti. Součet hmotností při projekci proto nemůže vyloučit skutečnou rovnost.

### 7.4 Pokračování s jedním podílem

**PROVED.** Při $J=1$ a $d=g_0$ se $e_0$ liší od $d$ jen při $t_0=1$, tehdy o $+1$ pro bit 0 a $-1$ pro bit 1. Stav 1 je dosažitelný z 0 bitem 1 a z 2 bitem 0. Po vstupu do 1 zaručí $(11)^{d+1}$ překročení hranice. Délka závisí na $d$. V součinové míře se stav 1 vrací skoro jistě, protože z ostatních stavů je jednokroková šance aspoň $1/3$. Výběr každého okamžiku je určen před přečtením aktuálního bitu. Opakovaným podmíněním mají takto vybrané bity původní nezávislý zákon.

Pravděpodobnost zasažení $-1$ před $L>d$ je $(2^{-d}-2^{-L})/(2-2^{-L})$. Má správné okraje a splňuje rovnici $u_d=(2u_{d+1}+u_{d-1})/3$. Konečný interval se skoro jistě opustí, což lze vidět na disjunktních skupinách $L+1$ vybraných bitů. Po $L\to\infty$ vyjde $2^{-d-1}$. Faktor přežití $1-2^{-d-1}$ je oprávněný pro nekonečnou míru v lemmatu 1. Na konečné vrstvě s pevnou vahou ho nelze přímo násobit.

## 8. B · Nezávislá reprodukce a zpřesnění

### 8.1 Vrstvy a svědci

**COMPUTATIONAL.** [audit_b.py](audit_b.py) čte pouze data. U každého výrazu připustí jen list 1 a binární součet či součin. Podstromy vyhodnocuje po jednotlivých výskytech. U všech 52 začátků seděla hodnota $2^s-1$ i počet listů. Archivní pole `exact` a `v_exact` jsou zde pouze porovnáním ceny. Vzestupným předáváním cen všem následníkům jsem obnovil obě gramatiky do $k=262143$ včetně a porovnal každý výsledek s nezávislou rekurencí po samostatných přírůstcích a násobeních. Pro každého svědka ve vrstvách jsem zvlášť přepočítal velké celé číslo pomocí geometrického součtu a listy podle §2.

| $r$ | Velikost | Přísné z 2, 3 | Přísné s archivem | Zbývá, tedy horní mez na $E_r$ | První úspěch s archivem při 0 až 6 trojkách |
|---:|---:|---:|---:|---:|---|
| 3 | 28 | 0 | 25 | 3 | 19, 6, 0, 0, 0, 0, 0 |
| 4 | 165 | 23 | 152 | 13 | 115, 32, 1, 4, 0, 0, 0 |
| 5 | 1001 | 199 | 939 | 62 | 707, 189, 12, 30, 1, 0, 0 |
| 6 | 6188 | 1582 | 5895 | 293 | 4406, 1148, 94, 222, 13, 1, 11 |

Souhlasí histogramy úspor i původ vybraných svědků v `summary.json`. V $S_3$ zbývá 262, 268, 274. Znovu sestavené CSV pro 7382 řádků a 14 764 cen má SHA-256 `05aa0e56950a8ca53236b29bee671406ba7159bfd230625a7acca78dc46d8ae9`.

**REFUTED.** Ani pět ztrojení nestačí pro každé zlepšení dosažitelné v gramatice. Pro $131227$ má minimum s nejvýše $0,\ldots,6$ trojkami postupně přebytek $20,20,20,20,20,20,19$. Svědek se šesti je 45 a `0aaaab0b` v kódu B. Počet ztrojení jsem kontroloval druhou rekurencí, která při odebrání posledního kroku sníží rozpočet právě pro základ 3. Také délka, váha a zbytek modulo 3 samy nestačí k rozhodnutí o úspěchu. Čísla 1030 a 1042 mají stejnou trojici $(11,3,1)$ a obě $G_1=B$. Rozdíl $G_1(\lfloor n/3\rfloor)+3-B(n)$ je 0 a 1. Po přidání jedničky mají 2061 a 2085 úsporu 2 a 0 v gramatice s archivem.

### 8.2 Jiná reprezentace projekce

**PROVED, odvození kontrolního algoritmu.** Místo sousedních rozdílů nebo prostých relativních cen ukládám celkovou přirážku při návratu od úrovně $i$ samými trojkami

$$
 D_i=a_i-a_0+2i+s_3(n\bmod 3^i)=\sum_{j<i}g_j,\qquad 1\le i\le J,
$$

kde $s_3$ je ternární ciferný součet. Přímá binární aktualizace na úrovni $i$ následovaná všemi návraty stojí oproti binárnímu pokračování nahoře

$$
 L_i=D_i+x_i-x_0+s_3((2n+x_0)\bmod 3^i)-s_3(n\bmod3^i).
$$

Bit $x_i$ je parita $\lfloor(2(n\bmod3^J)+x_0)/3^i\rfloor$, neboť vynechaný násobek přidá sudé číslo. Záporné minimum $L_i$ znamená vyřazení. Jinak $D'_i=\min_{j\ge i}L_j$, protože (3) v B dovoluje zvolit první binární pokračování na libovolné hlubší či stejné úrovni a vrátit se po trojkách. Takto kontroluji (4) bez přenosu proměnné $s_i$.

**COMPUTATIONAL.** Na 18 bitech s archivem zůstalo 1163 slov, hmotnost $9488768/3^{17}$. I nejmenší $q_8$ je 19. Po jediném podílu navždy je zde mez $2540320/43046721$. Při projekci v čase $t$ slučuji stavy od hloubky 8 po 2, jestliže $2000000w<3^{17+t}$. Zkrátím zbytek a vektor, přičtu celou váhu. Před testem nižší hloubky jsou zahrnuty všechny příchody. Kontroluji zachování hmotnosti i po obou větvích s čitateli $2w,w$ včetně vyřazené hmotnosti. Souhlasí všech 13 uložených kontrolních bodů, 120 kroků, 2 479 710 přechodů, maximum 52 376 stavů po projekci a 3785 stavů na konci. Pro délku 138 vyšel čitatel

$$
 W=9037492703911616748410162715472499081323823867510512475908358016,
 \qquad P=W/3^{137}<39/1000 .
$$

### 8.3 Přesný práh stejné nerovnosti

**PROVED s konečným vstupem.** Pro $r\ge46$ dává §7.2 mez $P R(r,46)$. Přímo přes všech 138 vah pro $r=1000$ je jediné maximum při 46. Součin dává totéž. Platí $R(r+1,46)/R(r,46)=f(r+1)/f(r-45)<1$. Výpočtem přesných zlomků jsem dostal

| $r$ | $\lfloor 10^{12}P R(r,46)\rfloor$ | Porovnání s $1/25$ |
|---:|---:|---|
| 882 | 40 000 422 896 | nad |
| 883 | 39 999 177 210 | pod |
| 1000 | 39 871 248 937 | pod |

Odtud **pro každé celé $r\ge883$ platí $25E_r<|S_r|$**. Číslo 883 je první úspěch této konkrétní horní meze. Skutečný podíl při 882 může být nižší. Pro limsup navíc v každém koncovém stavu použijeme §7.4 a lemma 1. Vychází přesně

$$
 \limsup_{r\to\infty}\frac{E_r}{|S_r|}
 \le \frac{8984322910661959380657148691061857622073072282330637174675919136}
 {232066203043628532565045340531182604896544238770765380550355483363}
 <\frac{38715}{10^6}.
$$

Obě meze jsou samostatné důsledky B. Z asymptotického A se bez účinného počátku nedá automaticky přečíst odhad pro $r=883$.

## 9. B · [BARRIER.md](https://github.com/Polik9000/integer-complexity-lab/blob/8bdfa203a14f51c1e2320ca29714ac12f4453423/research/sparse-exponents/B-constructions/BARRIER.md)

**Lemma 2, PROVED.** Pro každé pevné celé $K\ge0$ povolme všechny čistě binární cesty. U ostatních nechť $n$ je exponent **bezprostředně po posledním kroku se základem 3** a $b$ celkový počet těchto kroků. Požadujeme $b\le K+(H(n)-1)/10000$. Pro obě varianty počátků má podíl $F_r(K)/|S_r|$ bez přísné povolené úspory kladnou limitu. Pro podrodinu s pevným stropem nebo omezením $b\le f(H(n))$, $f(u)=o(u)$, to dává alespoň kladnou dolní limitu, protože stačí zvětšit $K$ pro konečně mnoho malých vah.

### 9.1 Nutná podmínka a krátké předpony

Počátky $2\le s<128$ splňují $c_s\ge\lfloor\log_2 s\rfloor-3$ a u mocnin dvou $c_s=B(s)$. Obě podmínky jsem ověřil pro všechny uvedené počátky. Po $a$ dvojkách a $b$ trojkách je $s2^a3^b\le n<(s+1)2^a3^b$. Při délce $L$ a součtu přidaných cifer $D_*$ máme $L-1\le\lfloor\log_2s\rfloor+a+2b$. Přebytek je nejméně $L-4+D_*$. Přísná úspora tedy vyžaduje $D_*<H(n)$. Je-li $H(n)=1$, jsou všechny tyto cifry nulové a součin nemůže mít trojku ani lichý faktor v $s$. Pak platí binární cena. Následující binární kroky zachovají přesně rozdíl ceny cesty proti binární mezi.

Fixujme úvodní jedničku a $h\ge6$ nul, pak $m$ bitů $W$, tedy $n=2^{h+m}+W$ s $0\le W<2^m$. Čistě binární cesta používá některou z nejvýše sedmibitových předpon jako začátek, a proto nešetří. Předpony uvnitř úvodních nul již pokrývá případ mocniny dvou. Cesta končící trojkou má pro binární cifry $z_i$ očíslované zprava neklesající počty $1\le j_i\le b$ trojek napravo. Vnořené podlahy se složí na

$$
 z_i=\lfloor n/(2^i3^{j_i})\rfloor\bmod2 .
$$

Pro $i\ge m$ zbytek $W$ zmizí již po dělení $2^i$. Při konstantním $j$ zbývají sousední parity podílů $2^v$ dělených $3^j$ v rostoucím pořadí $v$. Příslušné $v=h+m-i$ je kladné díky $s\ge2$ a $i<a$. Zbytek je nenulový a při nulové paritě se předchozí zbytek zdvojnásobí bez přenosu. Řada delší než $2j$ nul je nemožná, neboť $4^j>3^j$.

Pro $m\le M$ máme $b\le B_*=K+M+1$ a mezi $z_i$ nejvýše $M$ jedniček. V nejvýše $B_*$ úsecích je nejvýše $M+B_*$ běhů nul. Celkem tedy nejvýše $M+2B_*(M+B_*)$ bitů s $i\ge m$. Avšak $a-m\ge h-6-2B_*$. Po volbě $M$ lze jedním dost velkým $h$ vyloučit všechny tyto předpony.

### 9.2 Dlouhé předpony a správný směr podmínění

Nechť jsou bity $W$ nezávislé s pravděpodobností jedničky $1/3$. Pro $m\ge\max(5000,10000K)$ stačí $b\le\beta=\lfloor m/5000\rfloor$, protože $H(n)-1\le m$. Pro $\ell=\min(a,m)$ vychází $\ell\ge m-7-2\beta$ i při $h=0$. Dolní bity $W$ značme $x_i$. Nutná nerovnost $D_*\le H(W)$ dává

$$
 Y=\sum_{i<\ell}(z_i-x_i)\le m-\ell\le7+2\beta .
$$

Před čtením $W$ fixujeme $\ell$, neklesající $j_i\in[1,\beta]$ a seznam ternárních cifer $y_\nu$ zprava doplněný do $\beta$ nulami. Vpravo od trojky číslo $\nu$ leží z vybraných dvojkových kroků právě ty s $j_i\le\nu$. Proto při $u_\nu=\#\{i<\ell:j_i\le\nu\}$ platí

$$
 W\equiv\sum_{\nu<\beta}2^{u_\nu}3^\nu y_\nu
       +\sum_{i<\ell}2^i3^{j_i}z_i\pmod{2^\ell}.
$$

Vyšší binární kroky i počátek zmizí, protože $\ell\le a,m$. U ternárních cifer je skutečný počet pravých dvojek oříznut na $\ell$, což zachová kongruenci. Sjednocení může zahrnout nepotřebné volby. Je jich nejvýše $3^\beta\sum_{\ell=0}^m\binom{\ell+\beta-1}{\beta-1}=3^\beta\binom{m+\beta}{\beta}<2^{16m/5000}$. Stačí člen stupně $\beta$ v rozvoji $(1+1/5000)^{m+\beta}$ a $(5001/5000)^{5001}<4$.

Protože $3^{j_i}$ je liché, po odečtení nižších příspěvků a vydělení $2^i$ je $z_i$ buď $x_i$, nebo $1-x_i$. Volba mezi nimi je určena nižšími bity a předem fixovanými údaji. Je podstatné fixovat i ternární cifry. Přenosy by při jejich dodatečné volbě podle $W$ obecně nebyly předvídatelné.

### 9.3 Dva případy změn

Označme $F$ počet změn. Při změně je podmíněný průměr $(3/4)^{z_i-x_i}$ roven $(2/3)(3/4)+(1/3)(4/3)=17/18$, bez změny je 1. Postupným podmíněním od nižších bitů dostáváme

$$
 \mathbb E[(3/4)^Y(18/17)^F]=1 .
$$

Na průniku $Y\le7+2\beta$, $F\ge\ell/16$ je náhodný součin alespoň $(3/4)^{7+2\beta}(18/17)^{\ell/16}$. Pravděpodobnost je nejvýše převrácená hodnota. Nezávislost pozic změn by byla zbytečná a nebyla použita.

Při méně změnách fixujme pozice i znaménka. Pak je známé $W-\sum2^iz_i$ modulo $2^\ell$, tedy i $\sum 2^i(3^{j_i}-1)z_i$ po odečtení pevné části. V každém úseku délky $d$ s konstantním $j$ po odečtení nižších příspěvků vychází jedna kongruence $(3^j-1)Z\equiv R\pmod{2^d}$. Pro každý již vybraný nižší úsek má nejvýše $2^{\min(d,v_2(3^j-1))}$ řešení. Vyšší úseky jsou po této redukci nulové. Každé $j$ se vyskytne nanejvýš v jediném úseku. Pro liché $j$ je valuace 1, pro sudé $2+v_2(j)$ rozkladem rozdílu čtverců. Jelikož $\sum_{j\le\beta}v_2(j)=\sum_{d\ge1}\lfloor\beta/2^d\rfloor\le\beta$, součet valuací je nejvýše $3\beta$.

Každé řešení určí dolní slovo $W$ s hmotností nejvýše $(2/3)^\ell$. Po sečtení přes znaménka a pozice je horní mez

$$
 2^{3\beta}(2/3)^\ell\sum_{f\le\ell/16}\binom\ell f2^f
 \le 2^{3\beta}[(3/4)2^{1/4}]^\ell .
$$

Použili jsme $16^{\ell/16}(1+2/16)^\ell$ pro součet. Položme $u=m/5000$. Po započtení všech voleb a $\ell\ge4998u-7$ jsou koeficienty u $u$ v logaritmu o základu dvě nejvýše

$$
 17-4998/208<-7,\qquad 19-4998/8<-7 .
$$

Stačí $(4/3)^2<2$, $(17/18)^{13}<1/2$ a $[(3/4)2^{1/4}]^8<1/2$. Úspěch má tedy pravděpodobnost $O(2^{-7m/5000})$ stejnoměrně v $h$.

### 9.4 Kladná limita

Nejprve vybereme $M$ nad počátkem platnosti tak, aby součet mezí za $M$ byl menší než $1/2$. Pak zvolíme $h$ z §9.1. Na součinové míře je pravděpodobnost nekonečného přežití alespoň $(2/3)^h/2>0$. Lemma 1 samo by dalo pouze kladnou limsup.

Pro celé vrstvy použijeme §9.2–9.3 znovu s $h=0$, $m=L-1$. Čistě binární úspěch je rozhodnut do délky 7. Při $L\le3r/2$ doplníme na délku $3a$, $a=\lceil L/3\rceil$. Každý činitel $f(x)\le1+2/x$ pro $x\ge2$, takže $R(r,a)\le\exp(2a/(r-a+1))$ je omezeno společnou konstantou pro $r\ge4$. Pro $L>3r/2$ stačí podmínění za faktor $3r+1$. Suma exponenciálních mezí pro dlouhou část i s tímto faktorem mizí při $r\to\infty$. Ocas od pevného $L_0$ do $3r/2$ mizí stejnoměrně při $L_0\to\infty$. Zbývající konečné předpony mají limitní zákon z §6. Tím je doložena existence kladné limity.

**COMPUTATIONAL, doplňkový pokus o vyvrácení.** [audit_barrier.py](audit_barrier.py) nezávisle sestaví z počátku 69 všech 11 718 smíšených slov o 1–6 krocích končících trojkou. Pro 4095 voleb základen a ternárních cifer a 33 984 zkrácení ověřil extrakci bitů, kongruenci, předvídatelnost, velikost vláken a přesně vážený moment. Prázdné zkrácení je zahrnuto. Pro $1\le j\le256$ ověřil valuace a pro $1\le v\le2048$ běhy nul v podílech $2^v/3^j$. Kontroluje i celočíselné verze všech rozhodujících číselných nerovností v §9.2–9.3.

## 10. Co přesně zůstává otevřené

- **PROVED.** Z §7.2 pro skutečnou rovnost plyne ekvivalence mezi $E_r/|S_r|\to0$ a téměř jistou existencí nějaké přísně levnější předpony mezi všemi legálními stromy. A dokazuje první stranu dokonce s exponenciální rychlostí. Úvodní větu reportu B o otevřenosti limity je proto při společném čtení třeba vztáhnout k samostatným výsledkům B.
- **CONDITIONAL.** Pro samotné B by stačilo, aby s pravděpodobností 1 některé $n$ splnilo $G_1(n)<B(n)$. Dostatečná je i divergence součtu pravděpodobností prvního zásahu v po sobě jdoucích disjunktních úsecích podmíněných dosavadním přežitím. Součin faktorů přežití je nejvýše exponenciála záporného součtu. Jestliže přežití už v konečném čase klesne na nulu, je hotovo. Důkaz této premisy pro $G_1$ chybí.
- **PROVED, kontrola hranice lemmatu 2.** Při rozpočtu měřeném až na cíli $k\in S_r$ a libovolném stropu $b\le g(r)$, $g(r)\to\infty$, má podíl neúspěchů tutéž limsup jako neomezené $G_1$. Zdola zahrnuje všechny neúspěchy neomezené gramatiky. Shora pro každou pevnou délku $m$ nakonec dovolí každého svědka do této délky, protože těchto předpon je konečně mnoho. Svědka prodloužíme binárně. Následuje nejprve $r\to\infty$ při pevném $m$, potom $m\to\infty$ a §7.2. Přenést kladný dolní odhad z §9 na takto měřenou rostoucí mez proto nelze stejným argumentem.
- **OPEN.** Téměř jisté pokrytí neomezeným $G_1$ se z A nedá přímo vyčíst, protože A využívá i 5 a 7. Neúspěch gramatiky neposkytuje dolní mez na $C(M_k)$. Čtyři klesající podíly z §8 jsou konečné pozorování. Žádná extrapolace, optimální exponent poklesu, praktický počátek platnosti A ani rozhodnutí jednotlivých zbývajících minim z nich neplynou.
- **Původnost.** [SOURCES.md](SOURCES.md) odlišuje známé Balodisovy kroky, smíšené základy, Markovovo pravidlo a práci s ciframi od konkrétního svědka na exponentu. Především obsahuje druhé odvození celého lemmatu D z publikované věty P. Shmerkina včetně stejnoměrnosti v délce a hustotě. Elementární důkaz A má vlastní hodnotu. Nejsilnějším kandidátem na původní přínos A je ověřená levná konstrukce na exponentu, převod na jediný pevný blok a jejich spojení s přenosem na přesnou váhu. Klasifikace světového prvenství zůstává **OPEN**.

## 11. Reprodukce a omezení

Z kořene klonu s touto větví a dostupnými revizemi #13, #14 a #15. Na Linuxu stačí CPython 3.10+ a standardní knihovna, pro čtení verzovaných dat Git. Případné chybějící objekty lze stáhnout bez změny pracovní větve pomocí `git fetch origin refs/pull/14/head refs/pull/15/head`. Vlastní kód nepoužívá moduly z posuzovaných větví.

```bash
set -eu
ulimit -v 2097152
ulimit -t 180
d=research/sparse-exponents/D-referee
python3 -I "$d/audit_a.py"
python3 -I "$d/audit_b.py"
python3 -I "$d/audit_barrier.py"
```

V tomto prostředí byl použit režim `python3 -I "$d/audit_b.py" inputs` s plochým exportem týchž devíti souborů z GitHubu. Každý lokální Git blob jsem porovnal se SHA souboru v příslušné neměnné revizi. Vstupy jsou přesně určeny také ve funkci `read` a jejích voláních.

| Zdroj | Soubory |
|---|---|
| #13, EXP-0002 | `results_k20-61.jsonl`, čteny ceny 20–39 |
| #13, EXP-0008 | `results_k40-54.jsonl`, `results.jsonl`, výrazy 40–69 |
| #13, EXP-0009 | `structures.json`, `density.json` |
| #15, B-constructions | `early.json`, `summary.json`, `checked.json`, `projection.json` |

Pro ukázku odlišného chování ověřovačů ze zadaného A lze po nezávislém výpočtu použít ještě následující příkazy. Pracují v novém dočasném adresáři. Poslední dva příkazy s upraveným CSV dokumentují stav před opravou. Python projde a Node skončí na kontrole intervalu.

```bash
set -eu
d=research/sparse-exponents/D-referee
a=5209806eee480e0d86f4a0b855612caebd8df7e5
p=research/sparse-exponents/A-literature
tmp=$(mktemp -d)
git show "$a:$p/certificate.py" > "$tmp/certificate.py"
git show "$a:$p/replay.mjs" > "$tmp/replay.mjs"
python3 -I "$d/audit_a.py" --write "$tmp"
python3 -I "$tmp/certificate.py" --emit "$tmp/actual.csv"
cmp "$tmp/canonical.csv" "$tmp/actual.csv"
node --single-threaded --max-old-space-size=256 "$tmp/replay.mjs" < "$tmp/canonical.csv"
python3 -I "$tmp/certificate.py" --check "$tmp/wide.csv"
if node --single-threaded --max-old-space-size=256 "$tmp/replay.mjs" < "$tmp/wide.csv" 2> "$tmp/reject.log"
then
    exit 1
fi
grep -F 'assert(-28668n <= h && h <= 45987n)' "$tmp/reject.log"
```

Opravu z §3.2 jsem navíc vyzkoušel na dočasné kopii skriptu A. Původní CSV prošlo, mutace skončila výjimkou `ValueError: potential span`. Do zdrojové větve A jsem nezasahoval.

### Provozní záznam

Linux x86-64, CPython 3.12.16, Node.js 24.24.0. Úlohy jsem spouštěl postupně na jednom logickém CPU, limit virtuální paměti 2 GiB. Všechny numerické verdikty jsou celočíselné nebo racionální. Časy referenčních běhů jsou měřené uvnitř procesu a zaokrouhlené. RSS je maximum z `getrusage`.

| Úloha | CPU v s | Uplynulo v s | RSS v KiB |
|---|---:|---:|---:|
| `audit_a.py` | 2,6124 | 2,6158 | 27 628 |
| `audit_b.py inputs` | 21,0286 | 21,0826 | 162 120 |
| `audit_barrier.py` | 0,8319 | 0,8316 | 7 808 |

D1 má vlastní záznam v [§7 BLIND.md](BLIND.md). Uvedená měření jsou pro jeden průchod každého skriptu. Úplný součet CPU všech průzkumných a opakovaných příkazů D1+D2 nebyl měřen jedním čítačem. Výpočty včetně opakování zůstaly s rezervou v rozpočtu 30 CPU minut. Nebylo spuštěno velké hledání přesných minim, opakování dolních certifikátů ani formální verifikace. Jediným odhaleným selháním pokrytí rozhodujícího testu je popsané přijetí širokého potenciálu v Pythonu. Ostatní negativní kontroly proběhly podle očekávání.

## 12. Doporučení

1. **A — ACCEPT MINOR CORRECTIONS.** Doplnit kontrolu rozpětí a negativní test z §3.2. V posouzení novosti citovat také Shmerkina a Hochmana, odlišit elementární odvození od priority samotného lemmatu. Matematický argument pro zadané revize obstál i bez těchto úprav.
2. **B — ACCEPT.** Zachovat obě lemmata s přesnými kvantifikátory. Uvést, že tvrzení o otevřené nulové limitě vyjadřuje dosah samotného B. Zpřesnění na $r\ge883$ lze převzít se stejným certifikátem.
3. Pro další rozhodnutí oddělit důkaz pro všechny stromy, konkrétní konečnou mez a dosud nerozhodnutou sílu gramatiky s děliteli 2, 3. Silnější konstantu ze slepé části nechat zkontrolovat samostatně.

**Celkový verdikt — ACCEPT MINOR CORRECTIONS.**
