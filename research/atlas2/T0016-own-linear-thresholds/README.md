# T0016 · Konstrukce s vlastními lineárními prahy (rozpracováno)

Zadání `…/loop/tasks/T0016.md`. Stav k 2026-12-24, průběžný zápis.

## Bod 0: platí (L1) pro a ≥ 2?

**Zobecnění identity z T0014 (PROVEN, elementární).** Pro $m=2^p$, $j\ge0$, $a\ge2$ s $a3^j<3^m$ a
$b=3^m-1-a3^j$ platí $(3^m-1)(a3^jR+1)=a3^k+b$ s $R=\sum_{i<2^q}3^{mi}$ a $k=j+m2^q$. Proto
$C(a3^k+b)\le C(3^m-1)+C(a3^j)+C(R)+1\le3k+C(a3^j)-3j+p+q+1$, tedy pro $j\ge K(a)$:
$C(a3^k+b)\le3k+C_*(a)+p+q+1$. Přitom $s(b)=2m-s(a)$.
**Pokles pod vzorec** nastane, jakmile $F(a,b)>C_*(a)+p+q+1$. Pro $F$ máme zatím jen tuto dolní mez: jsou-li všechny
prvočinitele $a$ větší než $b$ (např. $a$ prvočíslo $>b$), nemůže v žádné cestě nastat násobitel $u>1$, takže
$F(a,b)=C_*(a)+F(1,b)=C_*(a)+s(b)$ (náčrt: offsety v cestě jen klesají; cesta pro $(a,b)$ odpovídá cestě pro $(1,b)$
s posunem ceny $C_*(a)$). Podmínky $b<a$ a $a3^j<3^m$ ale vynutí $a\approx3^{m-j}$ těsně pod mocninou 3.
Nekonečně mnoho takových prvočísel s malým defektem dnes dokázat neumím. **(L1) pro $a\ge2$ tedy zůstává otevřené.** Pro
jednotlivé explicitní instance (ověřitelné prvočíslo $a$, známé $K(a)$) by konstrukce vyvrátila (L1) pro konstanty až do
velikosti $\approx2^{2m-s(a)}/m$, ne pro všechny konstanty.

## Bod 3: data pro rodinu z T0007 (OBSERVATION)

`famonset.py` (rodina $a=3^\ell+c_r$, $b=(a+1)/3$, $\ell\le12$, $r=1,2,3$, 175 čísel; výstupy `famonset-r*-l3to12.txt`).
Hodnota $C(N_k)-3k$ se v rozsahu tabulky ($\ell+k\le20$) k očekávané hodnotě $C_*(a)+2+r$ blíží pomalu a s poklesy:
- $r=1$, $\ell=9$: pokles při $k=8$ (31 proti 33);
- $r=2$, $\ell=6$: očekávané 26 až při $k=14$;
- $r=3$, $\ell=9$: pokles při $k=11$ (33 proti 35).
Většina poklesů **není** těsný součin (často je $N$ prvočíslo). Jde o těsné součty s malým sčítancem $x\le b$, tedy o potomky
$(a,b-x)$, kteří jsou sami v poklesu; nejhlouběji leží křížící součiny (např. $7\cdot684601$). Data jsou konzistentní
s nástupem výrazně nad lineárním, ale rozsah nestačí rozlišit lineární od exponenciálního. Předregistrovaný test v tomto
rozsahu nemá smysl (cenzura u $r\ge2$).

## Další postup

- Dolní mez pro $F(a,b)$ při prvočíselném $a$ i bez podmínky $b<a$ (cesty s plným násobitelem $a$): odhadem
  $F(a,b)\ge C_*(a)+m-O(\log a)$, což by stačilo na exponenciální poklesy a vyvrácení (L1) pro $a\ge2$ pro explicitní instance.
- Hledat identitu poklesů přímo pro rodinu z T0007 (lichá $N$, takže dělitel musí být lichý, např. $R_m=(3^m-1)/2$).
