# Navržené opravy podle závažnosti

Všechny cesty a řádky se vztahují k `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Změny popisuji zde. Původní zdroje, jejich historii a registrace ponechávám beze změny. T označuje příslušný adresář v `research/atlas2`, bez dalšího názvu jde o README.md.

## Vysoká závažnost

1. **R-0359, formální doména.** V `lean/IntegerComplexity/Atlas2/Reduction.lean` 24–27 přidat před `Asc` také `3 ≤ l →`. Předat důkaz v 168–180. V dokumentaci k 202–205 opravit status až spolu s tím. Přesná generovaná změna i kontrola obou důkazů jsou v `repair.py`. U SubCount 15–24 a Dichotomy 35–42 buď obdobně omezit doménu, nebo vyžadovat filtr správných hlav. V regresi ponechat `Audit.impossible` nad starou definicí. Novou implikaci inzerovat jako podmíněnou.
2. **R-0390, R-0398, koncový krok.** V T0049 19–29 důsledně psát
   $$\sum_{t=1}^{p+1}s(T_t)\ge n+2+\sum_{t=1}^{p+1}d(R_t),\quad d(\varnothing)=0.$$
   Výraz s minimem indexu definovat jen na neprázdných skupinách. Koncový člen $s(y_p)$ je povinný i po odebrání celé hlavy. Převzít tutéž konvenci pro T, C, C′ a N*. Přidat test $n=3,q=(1,1)$ z COUNTEREXAMPLES. V T0049 HLAVY.md 125–138 je tato verze již použita, proto není třeba oslabit závěr R-0399.
3. **R-0361, falešná část věty 2.** V T0036 16–19 a 67–74 buď zavést $k\ge\ell+2\sigma$, nebo omezit tvrzení $e^*\le k$ na případ (i). Při silnější podmínce je dolní součet $<3^{\ell+2\sigma-2}<3^k$, takže pro $e^*>k$ nemůže být kongruentní s $N$ modulo $3^{e^*}$. Regresní test s $f=(3x+1)y+1$ je v examples.py. Důsledek 3 již má dostatečnou délku.
4. **R-0386, chybná stabilita.** V T0052 `negshare.py` 36–45,69,96–99 změnit název pozorovacího příznaku na `shifts_after_observed_min_ge_3`. Uvést k jakému číslu se vztahuje. V T0052 167–170, RESULTS.md 138 a souvisejících přehledech vypustit „all stable“. Test pouze ověřil tři další posuny po dosažení pozorovaného minima hlavy. V 309 řádcích má sama hlava viditelný pokles. Tři uzly Z mají také viditelný pokles. Doplnit H=887 a Z=14564 jako negativní kontroly. Tabulku 177–180 přepsat jako $W^{obs}_{neg}(d)\le4$ pro testované $d\le4$ s rovností při $d=4$. Pro menší d není rovnost obecná.
5. **H-0006, vyvrácený výrok.** V `hypotheses/H-0006-least-witnesses-single-exponential.md` 5–9 oddělit nepravdivou konečnou formulaci od otevřené asymptotiky. V T0004 53–67 označit tabulku jako nalezené prefixy. Např. $w(004)>150\,000\,000$ dokládá extend.cpp. Pro každou délku uvést i počet nedostupných minim.
6. **Neaktuální hlavní přehledy.** V `papers/atlas2/PREHLED.md` 220,234,277–285 a `papers/atlas2/main.md` 1042,1066–1067,1290,1345 odstranit aktuální status CONJECTURE pro H-0013. Historickou podobu testu lze ponechat s datem. Doplnit R-0394–0397, H-0015 a R-0404–0406, odlišit změnu po odhalení protipříkladů. Doplnit i H-0016 jako hypotézu o **dolní** hustotě. V PREHLED 89 a main 996,1224,1338 zúžit tvrzení o formalizaci na přesné předpoklady `cubic_family` a specializaci $(3,1,3)$, pro rozpočet $9\le D<12$. Celá rodina s libovolnými dvěma semínky není tímto strojem ověřena.

## Střední závažnost

| Místo | Doporučená změna a důvod |
|---|---|
| T0003 155–171, RESULTS 62–63 | Zaokrouhlení v rekurenci pro velikost pokrýt +2. Ponechat $3-3\log_32=1{,}1072107\ldots$ nebo použít ve jmenovateli 1,1073. Výsledek R-0310 přežije beze změny. |
| RESULTS 64, T0003 173–192 | Doplnit u $h\ge9$ podmínku $3^h n\le4\cdot10^9$ nebo dodat dalších 1839 důkazů konce. Žádné takové minimum se v dostupných pozicích nevyskytuje. |
| RESULTS 72–73, H-0008 6–7 | Napsat $n>1$ a na terminální straně $w>3$, $3\mid w$. T0013 15–24 má potřebné výjimky. |
| RESULTS 77, T0011 170–183 | Nahradit $\delta_{st}$ v popisu testu pozorovanou horní mezí. Hypotéza zůstává o skutečném minimu. |
| RESULTS 80, T0014 11,52–55 | U ekvivalence požadovat i $L_k(a)=C_*(a)$. Přidat test 123707, k=4. |
| RESULTS 86,100, T0017 a T0026 16–44 | U horních výrazů vykazovat jen absenci nalezeného porušení. Vynásobení dvou nerovností s konstantou ztratí konstantu, což není důkaz nemožnosti každé indukce. |
| RESULTS 98, T0025 35–38 | U vedlejšího Hornerova odhadu přidat $k-\operatorname{len}_3 b\ge K(a)$, nebo vypustit důsledek o Δ. Pro odhad počtu stačí původní jednobodová premisa. |
| T0031 14,124–126, T0037 37–38 | Napsat pro příslušná čísla $\delta=r+O(\log r)$, ne konvergenci rozdílu k nule. U T0037 dokázáno $\delta_{st}\ge2$ a $C_*\ge3\ell+3$, což samo neimplikuje $\delta_{st}\ge3$. |
| T0040 109–119, H-0014 5–10 | Specifikovat $2\le m\le1400$, jelikož $a_1=17$. Pro ostré horní meze u m=18,155,295 použít 8,108, 13,108, 14,108. Z předložených cen pro m=7 a 295 jsou bezpečné dolní poměry 2,46 a 54,88. Závěr o H-0008 se nemění. |
| RESULTS 133, T0048 87–108 | Při přechodu na n použít $n^{0{,}3503+o(1)}$. Přísnější desetinný exponent nevyplývá z KO. |
| RESULTS 136, T0050 165–170 | Pro zápornou obálku použít 0,17. Hlava 19 převyšuje uváděných 0,16. |
| RESULTS 144, T0054 80–98 | Změnit obecné vyloučení konstrukce na tvrzení o nedostatečnosti rodiny vynechávající alespoň převrácený polynomiální podíl. To je přesný obsah negace Q_lin. |
| RESULTS 151, main 1222 | Zachovat celočíselnou podlahu. Pro reálné $D\ge9$ lze použít $2^{D\log_2(3)/3-2\log_2(3)}$. Žádná limita báze zatím dokázána není. |

## Nízká závažnost a reprodukce

* V `papers/atlas2/main.md` 178–191 a 981–990 používat ve větách přesné $e/\ln2=0{,}15467240\ldots$. Pro každé kladné ε má zaokrouhlení nahoru v tvrzení význam. Dřívější desetinná čísla ponechat jen se znakem přibližné rovnosti.
* `Cubic.lean` 621–626 má v komentáři starší $3q_1+1$. Podle typu věty platí $2q_1+1\le q_2$ a $q_2+1\le2q_1n$.
* T0056 246 upřesnit velikost vstupu vedle SHA. U T0059 51–57 evidovat matematický důsledek odděleně od interního statusu podle B-6. Projekt může vyžadovat samostatný dolní certifikát. Změna důkazního původu v registru náleží autorům.
* Nepoužívat stejnou zkratku $K_{\max}$ pro omezení velikosti vstupu a defektu. Navrhuji $K_{\le X}$ a $K_{\max}^{st}(D)$. Hypotéza o růstu v jedné proměnné neplyne prostým přejmenováním druhé.
