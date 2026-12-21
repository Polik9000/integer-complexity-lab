# D1 · Verdikty po jednotlivých tvrzeních

Identifikátory C0–C22 přebírám z [registru v revizi 48f5a47](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/CLAIMS.md). Odkazy na oddíly níže míří do [rekonstrukce D1](PROOF-RECONSTRUCTION.md). `PROVEN` označuje zkontrolovaný psaný důkaz, u implikace jen výrok se všemi uvedenými předpoklady. `COMPUTATIONALLY VERIFIED` je omezeno na označený konečný rozsah. Žádné tvrzení D1 nemá status `FORMALLY VERIFIED`.

## Hlavní řetězec

| ID | Verdikt | Důvod a přesný dosah |
|---|---|---|
| C1 | **Přijmout** · `PROVEN` | §§1–2. Oba modely. Ostrá výjimka pro hodnotu 1 u minimálního indexu je zahrnuta. Mez $V$ platí jednotně na třídě s danou horní mezí reálného defektu. |
| C2 | **Přijmout** · `PROVEN` | §§3–4. Obě smíšené polohy vylučují dva velké činitele. Indukce porovnává přesné ceny všech možných těsných operací. Pro $b=0$ jen cena, obecně žádný nárok na malé $k$. |
| C17 | **Přijmout v plném rozsahu** · `PROVEN` | §§5–9. Každý konečně podporovaný sled nezáporných celých poklesů včetně nulového se realizuje na nekonečně mnoha $3\nmid n$. Po posledním poklesu se žádný další neobjeví. Pro kladná $K,\Delta$ lze mít jediný pokles. |
| C18 | **Přijmout** · `PROVEN` | §5. Každá celá hodnota alespoň $-1$ nastává nekonečně často. Opačnou mez dává přičtení 1. |
| C19 | **Neprokázáno** · `CONJECTURE` | C17 nezaručuje prvočíselná $n$. I nekonečné rodiny $a3^k+b$ mohou mít společného dělitele. K vyvrácení by stačil jeden vzor s nejvýše konečně mnoha prvočíselnými realizacemi. |
| C20 | **Přijmout** · `PROVEN` | §9. Pro každý pevný počet dělitelů zůstane nekonečná podposloupnost s alespoň tímto počtem různých prvočíselných dělitelů. |
| C22 | **Zesílení vyvráceno** · `REFUTED` | §§12–13. Bez podmínky velkého $a$ vychází u $(79,53,1)$ v kroku 2 přirážka 4 místo 6. Ruční kontrola všech možností do ceny 3 a vlastní přepočet 407 trojic níže. Původní (4) toto zesílení netvrdí. |

### Rozpad C17 na jednotlivé kroky

| Krok | Verdikt | Rozhodující kontrola |
|---|---|---|
| Nutnost, definice a indexace | **Platí** | Teleskopický součet, $K$ je poslední kladný index s konvencí 0. U jedničky je $K=1$, $C_*=0$. |
| (1) | **Platí** | Každé dělení hradí alespoň stabilní cenu části koeficientu. Při pouhých mocninách 3 je přesným dodatečným rozpočtem váha zbytku. |
| (2) | **Platí** | Omezená stabilní přirážka omezuje součet defektů. Po oddělení zbývají jen konečně mnozí dělitelé $b$, díky $3\nmid b$ jsou i vlastními děliteli $a$. |
| (3) | **Platí** | Společný dělitel $3^\ell$ a $c$ nad 1 je vyloučen. Stabilita plyne zvlášť z případu koeficientu 1. |
| Jeden přesný pokles | **Platí** | Před $h$ nelze dělit celým $a$. Od $h$ je nutný kladný odečet a kladný zbytek. Cena se dosáhne a dál se drží. |
| (4), horní mez | **Platí** | Identita v kroku $h+v$ a monotónnost přenesou kandidáta do všech dalších kroků. |
| (4), dolní mez | **Platí** | Celočíselnost $w$ plyne z rovnice, kladnost z $3\nmid a$ a $t<a$. Doplněk číslic vyloučí $z>0$ jednotně. Stupeň Hornerova výrazu je nejvýše $r-v$, takže se zaplatí i $3v$. |
| (4), všechny indexy | **Platí** | Po fixaci $a,b$ stačí konečné maximum přes $0\le j\le\max(V,h+K(a))$. Nezávislé argumenty určují oba konstantní konce. |
| (5) | **Platí** | Cena před prvním poklesem minus hodnota druhého kandidáta při $v=0$ je $S-1-C(t)-\Delta(a)$. Je požadována kladnost. |
| (6) | **Platí** | Dřívější pokles přijde o $3q$ při každém vložení před něj. Těsně před přenosem je jeho velikost ostře nad $3q$. |
| (7) | **Platí** | Jediná volba modulo 3, zbytek $r_i$ je určen již předepsanými nízkými číslicemi a $\epsilon_i$. |
| (8) | **Platí** | $h_i$ povinných a 0, 1 či 2 dodatečné přenosy. Oddělené kopie a volná pozice $z_i$ jsou ověřeny v §8. |
| Volba exponentů, nekonečnost | **Platí** | $m$ předchází $\ell$ a všem $k_i$. Rezervu do dalšího kroku chrání (2). Volný poslední exponent dává různé hodnoty bez horního omezení. |
| Nulový seznam | **Platí** | Již rodina $3^\ell+1$ pro $\ell\ge1$ dosáhne zaokrouhlené dolní meze pro každý vnější exponent. |

## Ostatní tvrzení a jejich závislosti

| ID | Verdikt | Důvod a omezení |
|---|---|---|
| C0 | **Potvrzeno v citovaném rozsahu** · `LITERATURE` | [Primární prameny](SOURCES.md) potvrzují definice, pokrytí i speciální rodiny. U ceny 73 jde o dřívější oznámení, jehož úplný důkaz jsem v ohlášeném rukopisu neověřil. §11 ji dokazuje přímo. |
| C3 | **Přijmout** · `PROVEN` | §10.1–2. Počet výjimek je menšího řádu než počet prvočísel. U $h=\lfloor m/1000\rfloor$ stačí $k_0+m$, takže obě veličiny mají současnou dolní mez řádu $\log\log n$ na podposloupnosti. |
| C4 | **Přijmout** · `PROVEN` | §10.2. Pro pevné $d$ jsou dodatečné náklady omezené a zbývá kladný lineární člen v $m$. U $3^k-1$ je váha $2k$. |
| C5 | **Přijmout** · `PROVEN` | §10.3. Rozhoduje první odečet z rozpočtu $C(t)$, každá rovnost se realizuje. Pevný dělitel na podposloupnosti zajišťuje složenost i pro $t=1$. |
| C6 | **Přijmout** · `PROVEN` | §11. Cena 73 se stabilitou je odvozena z mezery v defektu. Sedm zbytků a neklesající váha podílu vyloučí levnější posuny pro všechny vnější exponenty. Neomezenost rozdílu používá zvláštní výběr $p,t$. |
| C7 | **Přijmout jen podmíněně** · `PROVEN` pro implikaci | §11. Při identifikaci funkcí na kompaktech podle Ariase de Reyny jsou množiny různé. Plná konstrukce druhého kompaktu zůstává mimo tento závěr. |
| C8 | **Přijmout** · `PROVEN` s `LITERATURE` a konečnými cenami | §§12–13. Obecný výrok je pro stabilní prvočíslo jako koeficient. Malé vstupy mají navíc nezávislou kontrolu. Rodina 230 platí pro každé $j\ge0$. Chyba I1 se týká jiné úvahy o četnostech a minimalitě. |
| C9 | **Přijmout jen podmíněně** · `PROVEN` pro implikaci | §13. Pro pevné $j\ge1$ při přesnosti celé masky stačí substituce a přeskupení optimálních součinů. U testu s trojkou musí být bit nula vynechán. |
| C10 | **Potvrzeno konečně** · `COMPUTATIONALLY VERIFIED` | Po přehrání 4 275 220 dvojic do milionu, ceny a čtyři příznaky do 400 milionů. Šest sčítání bez přírůstku, jen jedno bez součinové alternativy. Převzatých řídkých cen je 606, masek 65, řezů 242. K řídkým klíčům se nepřisuzuje úplnost kořenů. |
| C11 | **Potvrzeno konečně** · `COMPUTATIONALLY VERIFIED` | Vlastní přepočet dává 62/64 a 370/640 společných shod, zlepšení logaritmické meze 372 301krát a nově přesnou cenu ve 344 případech. |
| C12 | **Přijmout jako pozorování** · `OBSERVATION` | Po přehrání obou panelů odpovídají směry rozdílů a podmíněné četnosti. Například 22 182 z 22 706 v horní skupině s různými délkami. Nejde o důkaz kauzality ani o nepodmíněnou četnost. |
| C13 | **Univerzální verze vyvráceny** · `REFUTED` | Pro první nápady 1–6, 8 postupně 4, 126 483 083, 245, 299, 230, 34, 513 v parametrech původní tabulky. Při 38 249 je první zjištěná úspora až v kroku 6. Už 4 vyvrací okamžitou správnost všech kořenů A. Oprava minimality u bodu 5 viz [I1](ISSUES.md). |
| C14 | **Neřešeno v C** · `UNVERIFIED` pro obecné odpovědi | C17 uzavírá jediný předepsaný pokles. D nedává přesný práh u 73 ani nerozhoduje $k=21$. Hustota a obecná H-0003 z těchto výsledků neplynou. |
| C15 | **Meze evidence potvrzeny** · `UNVERIFIED` mimo rozsah | Ohlášená práce nepřipouští kontrolu priority bez obsahu. Zbývajících 133 řídkých záznamů není přijato jako nezávislá minima. Nad milionem nelze z příznaků vyčíst celé seznamy kořenů. |
| C16 | **Potvrzeno konečně** · `COMPUTATIONALLY VERIFIED` | Druhý průchod podle délky řetězce potvrzuje 26+1 společných svědků z 9 876 542 vstupů se třemi dostupnými přechody. Jde o dolní meze, nikoli konečné hodnoty. |
| C21 | **Potvrzeno konečně** · `COMPUTATIONALLY VERIFIED` | Přepočteno všech 60 řádků včetně jmenovatelů a nejmenších příkladů. Sjednocení 30 začátků, z toho 29 na prvočíslech a 27 na složených číslech. Bez závěru o zbytku trajektorie. |

## Záznam přehrání a oddělení evidence

Pracuji s [A na 70d0c62](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data) a [B na c847aec](https://github.com/Polik9000/integer-complexity-lab/tree/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit) v mezích `AUDITED-RANGES.md` a `CORRECTIONS.md`. Tyto starší vstupní verze byly potřeba pouze pro přehrání dat. Přehrání není druhou nezávislou implementací celé databáze. Zejména u 606 řídkých minim používám výběr B a neprovádím nové hledání certifikátů. Nové kontrolní výpočty D1 níže mají dané vstupní ceny společné s C, ale nepoužívají její analytické skripty. Samostatnou malou dynamickou tabulku používám v §12 důkazu a v [I1](ISSUES.md).

Na čistém checkoutu `48f5a47259b9461bbab543cc8df6df4474949af7` jsem provedl [přípravu, ověření a plné přehrání C](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/README.md#replay-from-the-repository-root). Vstupy jsem načetl podle SHA přes Git bez omezení hloubky. Linux Debian 13, AMD EPYC 9V45, jedno jádro pro přehrání, CPython 3.12.16, SQLite 3.55.0, GCC a G++ 14.2.0. Limit adresního prostoru při přehrání 1 950 000 KiB. Příprava 104,93 s, běh `replay.sh` 67,63 s. Osm místních testů prošlo, všech pět poškozených vstupů bylo odmítnuto, kontrola `validate.py` prošla. Všech 18 výstupů se shoduje po bajtech a `cmp` potvrdilo shodu obnoveného manifestu. Výsledky nadměrného rozsahu se do PR nekopírují.

| Soubor | SHA-256 po přehrání |
|---|---|
| `1m/cost.bin` | `8b01d94156e7ffb802e42b058e449a2b2126b2cf4285fa144f7b123738036f58` |
| `400m/cost.bin` | `939a78d3ddf819c042cbbb386b7f46f1dd4177639947d5708e9f41e42ef7bc6f` |
| `C-patterns/MANIFEST.json` | `59c9173409c8e3347e52fee91283b0ca805c73f2a3508ec9faa3e766d1fe1c97` |

Pro kontroly D1 ponechat proměnné `A,B,W` z odkazovaného návodu, neměnit uzavřené vstupy a v adresáři `C-patterns` spustit nejdřív následující příkaz.

```bash
python3 "$B/preflight.py" "$A" "$W/1m" "$W/400m"
```

Poté pro každý blok použít `python3 -` s jeho textem na standardním vstupu bez `-O`. Kód je přímo zde, výstupy níže. Dvě doplňkové kontroly pracují s NumPy 2.3.5 kvůli paměťovému mapování a přesným celočíselným operacím na blocích. Na projektu nevzniká nová běhová závislost. Časy jsou skutečné doby jednotlivých průchodů bez přípravy. Při prvním vývoji druhého bloku vynechaná hodnota $s(1)=1$ způsobila chybu při záporném exponentu. Opravená verze inicializuje jedničku, kontroluje $r\ge0$ a byla znovu spuštěna od začátku. Tato chyba byla jen ve vlastním kontrolním kódu D1.

### Kontrola trajektorií C16 a C21

Namísto chůze od každého vstupu do konce rozdělím vstupy podle přesného počtu $j$ dostupných přechodů. Podmínka je $N/3^{j+1}<n\le N/3^j$, $n>1$, $3\nmid n$. Stačí $j\le17$, neboť $2\cdot3^{18}>400\,000\,000$. Poslední kladnou pozici určím maximem a celkovou úsporu rozdílem krajních cen. Délka kódu zachovává počáteční nuly. Pro dvě nulové úspory lze porovnat krajní normalizované ceny díky monotónnosti. Na daném rozsahu je $S\le17\cdot9<1000$ a desítkový kód zabere nejvýše 17 číslic.

<details>
<summary>Úplný přepočet obou tabulek, 4,35 s</summary>

```python
from collections import Counter
import csv, os
from pathlib import Path
import numpy as np
N = 400000000
c = np.memmap(Path(os.environ["W"])/"400m"/"cost.bin", mode="r", dtype="u1")
assert len(c) == N+1
prime = np.ones(N//3+1, dtype=bool)
prime[:2] = False
for p in range(2,11548):
    if prime[p]:
        prime[p*p::p] = False
den,hit,last,first,both,flat = Counter(),Counter(),Counter(),{},{},{}
joint,minimum = Counter(),{}
for j in range(1,18):
    lo,hi = N//3**(j+1)+1,N//3**j
    for a in range(max(2,lo),hi+1,500000):
        n = np.arange(a,min(hi+1,a+500000))
        n = n[n%3 != 0]
        if not len(n): continue
        L = np.stack([c[n*3**v].astype("i2")-3*v for v in range(j+1)])
        D = L[:-1]-L[1:]
        assert D.min() >= 0 and D.max() <= 9
        J = np.max((D>0)*np.arange(1,j+1)[:,None],axis=0)
        S = L[0]-L[-1]
        for val,cnt in zip(*np.unique(J*1000+S,return_counts=True)):
            key = divmod(int(val),1000)
            joint[key] += int(cnt)
            m = int(n[J*1000+S==val].min())
            minimum[key] = min(m,minimum.get(key,m))
        mask = prime[n]
        code = np.zeros_like(n)
        for v in range(1,j+1):
            code = 10*code+D[v-1]
            for t in (0,1):
                den[v,t] += int((mask==t).sum())
            for z in np.unique(code[D[v-1]>0]):
                for t in (0,1):
                    q = (code==z)&(mask==t)
                    if not q.any(): continue
                    key = (str(z).zfill(v),t)
                    hit[key] += int(q.sum())
                    last[key] += int((q&(J==v)).sum())
                    m = int(n[q].min())
                    first[key] = min(m,first.get(key,m))
                    if j>=v+2:
                        both[key] = both.get(key,0)+int(q.sum())
                        flat[key] = flat.get(key,0)+int((q&(L[v]==L[v+2])).sum())
rows = [list(map(int,l.split())) for l in open("data/joint.txt")]
assert joint == {(i,s):k for i,s,k,*_ in rows}
for i,s,k,n,*seq in rows:
    assert minimum[i,s]==n and n*3**(len(seq)-1)<=N<n*3**len(seq)
    assert seq==[int(c[n*3**v])-3*v for v in range(len(seq))]
table = list(csv.DictReader(open("data/prime-prefix.csv")))
assert len(table)==len({(r["drops"],r["prime"]) for r in table})==60
assert {k for k in hit}=={(r["drops"],int(r["prime"])) for r in table if int(r["hits"])}
for row in table:
    s,t = row["drops"],int(row["prime"])
    q = s,t
    assert list(map(int,list(row.values())[2:])) == [
        den[len(s),t],hit[q],first.get(q,0),both.get(q,0),flat.get(q,0),last[q]]
print(len(joint),sum(joint.values()),den[3,0]+den[3,1],
      sum(k for (i,s),k in joint.items() if min(i,s)>=3))
print(len(table),len({s for s,t in hit}),[sum(t==d for s,t in hit) for d in (1,0)])
```

</details>

Výstup udává počet buněk, počet všech vstupů a vstupů se třemi dostupnými přechody, počet společných svědků, pak počet řádků, počet začátků a počty na prvočíslech a složených číslech.

```text
19 88888888 9876542 27
60 30 [29, 27]
```

### Kontrola cen, kořenů, dolních mezí a omezení (4)

U 640 položek vytvářím posuny zdola podle zbytku a ověřuji skutečné kořeny přímo z cen. U součtů lze zastavit teprve při $(x(n-x))^3>3^{C(n)}$, protože levá strana do poloviny roste. Příznaky se prohledávají po blocích a každý nalezený případ se znovu rozloží. U celočíselné meze stačí testovat původní logaritmický rozpočet, skutečnou cenu a o jedničku nižší cenu.

U stabilního prvočísla $a>3$ lze poslední test zjednodušit. Po odečtení $C(a)$ vyjde $R(0)=0$. Z produktů stačí nabídnout $R(b/3)$ při $3\mid b$ a $s(b/a)$ při $a\mid b$. Vyšší mocniny 3 se složí opakováním a případné $a3^v$ dá stejnou váhu jako $a$. Proti těmto dvěma možnostem zkouším všechny odečty. Tato verze nezávisí na implementaci `affine.py`. Stabilní ceny do 106 jsou ověřeny v §12. Pro $b\ge1$ a $3^j b\le640$ platí $j\le5$.

<details>
<summary>Úplný přepočet vybraných výroků C10, C11 a C22, 8,28 s</summary>

```python
import os
from math import isqrt
from pathlib import Path
from bisect import bisect_left
import numpy as np
W = Path(os.environ["W"])
c = np.memmap(W/"400m"/"cost.bin",dtype="u1",mode="r")
f = np.memmap(W/"400m"/"flags.bin",dtype="u1",mode="r")
def price(n): return int(c[n])
def roots(n):
    v = price(n)
    out = set()
    for x in range(1,n//2+1):
        if (x*(n-x))**3>3**v: break
        if price(x)+price(n-x)==v: out.add(("+",x))
    for x in range(2,isqrt(n)+1):
        if n%x==0 and price(x)+price(n//x)==v: out.add(("*",x))
    return out
B = (1,2,5,7,13,73)
F = {(a,0): price(a) if a>1 else 0 for a in B}
hits = [0]*5
for b in range(1,81):
    for a in B:
        p = {("+",x): price(x)+F[a,b-x] for x in range(1,b+1)}
        for d in range(2,b+1):
            if b%d: continue
            q,v = d,0
            while q%3==0: q,v = q//3,v+1
            if a%q==0: p["*",d] = price(d)-3*v+F[a//q,b//d]
        F[a,b] = min(p.values())
        R = {x for x in p if p[x]==F[a,b]}
        for k in range(1,13):
            n = a*3**k+b
            if 200000<n<=1000000 and b<3**k:
                ok = price(n)==3*k+F[a,b]
                full = ok and roots(n)==R
                hits = [x+y for x,y in zip(hits,[1,ok,full,b<=8,b<=8 and full])]
print(hits)
exc = []
for m in range(1,len(f),1000000):
    block = f[m:m+1000000]
    exc.extend(m+int(i) for i in np.flatnonzero((block&5)==1))
assert all({x for op,x in roots(n) if op=="+"}=={6} for n in exc)
print(exc,[n for n in exc if roots(n)=={("+",6)}])
pow3 = [3**i for i in range(81)]
weights = bytearray(1000001)
weights[1] = 1
better = exact = 0
for n in range(2,1000001):
    weights[n] = weights[n//3]+n%3
    r = (weights[n]**32).bit_length()-1
    assert r >= 0
    k = bisect_left(pow3,n**3)
    v = price(n)
    assert 3**(32*v)*8**r >= n**96*9**r
    if 3**(32*k)*8**r < n**96*9**r:
        better += 1
        exact += 3**(32*(v-1))*8**r < n**96*9**r
print(better,exact)
count,misses = 0,[]
for a in range(5,107):
    if any(a%i==0 for i in range(2,isqrt(a)+1)): continue
    R = [0]
    for b in range(1,641):
        v = min(price(i)+R[b-i] for i in range(1,b+1))
        if b%3==0: v = min(v,R[b//3])
        if b%a==0: v = min(v,weights[b//a])
        R.append(v)
    for t in range(2,a):
        for h in range(1,5):
            b,r = divmod(a+t,3**h)
            if r or b%3==0: continue
            count += 1
            for j in range(6):
                if b*3**j>640: break
                expected = weights[b] if j<h else min(weights[b],1+price(t))
                if expected != R[b*3**j]: misses.append((a,t,h,j,expected,R[b*3**j]))
print(count,misses)
```

</details>

Výstup uvádí rozsah a shody v hlavním i zúženém panelu, výjimky s jediným optimálním sčítancem 6 a mezi nimi ty bez součinové alternativy, počty zlepšení a nových přesných zásahů, nakonec počet testovaných trojic a neshody ve tvaru $(a,t,h,j,\text{předpověď},\text{skutečný posun nad } C(a))$.

```text
[640, 495, 370, 64, 62]
[126483083, 212400458, 229762259, 353942783, 373603732, 379448999] [353942783]
372301 344
407 [(79, 53, 1, 2, 6, 4)]
```
