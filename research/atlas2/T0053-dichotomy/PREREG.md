# T0053 · Předregistrace testu na nových členech (zapsáno před spuštěním)

Zadání `…/loop/tasks/T0053.md`, bod 3: „Předregistrovaný test na nových členech dřív, než se dokazuje.“

**Co je známo předem (poctivě).** Při čtení podkladů jsme si před touto předregistrací všimli jednoduché dichotomie. Člen
s $\Delta(a)\ge1$ je sám nestabilní číslo, takže pro počet nestabilních čísel se omezené $\Delta$ nemusí vynucovat (rozpracujeme
v README). Test níže se týká původní otázky zadání (je $\Delta$ malé pro většinu členů?) a aritmetického podílu, který potřebuje
verze pro blokovou rodinu ($\mu(a)\ge2$). Žádná z předpovědí není potřeba pro důkaz. Test je cvičení v poctivosti a sonda do dat.

## Data

Rodina `fama` z T0039 (`stab_data.py`): $a=3^\ell+\sum_{e\in S}3^e+11$, $S\subseteq\{3,\dots,\ell-1\}$.
- **Nové členy:** $\ell=18$ (všech $2^{15}=32\,768$) a $\ell=19$ (všech $2^{16}=65\,536$). T0039 počítal jen $\ell\le17$.
- **Tabulka:** EXP-0011, $C(n)$ pro $n\le4\cdot10^9$.
- **Certifikovaný pokles:** $D(a)=C(a)-\min_jL_j(a)$ přes $j$ s $3^ja\le4\cdot10^9$, kde $L_j(a)=C(3^ja)-3j$. Platí $D(a)\le\Delta(a)$
  a $D(a)\ge1$ certifikuje nestabilitu. Pro $\ell=18$ jsou dostupná $j\le2$ (u části členů jen $j\le1$), pro $\ell=19$ jen $j\le1$.
- **$\mu(a)\ge2$** právě když $\gcd(a,\prod_{m\le\ell}(3^m-1))=1$ (T0039 Lemma 2b).

## Předpovědi (pro každé z $\ell=18,19$ zvlášť)

- **P1.** Podíl členů s $D(a)\ge1$ leží v $[1\,\%,\ 12\,\%]$. T0039 má pro $\ell=12..17$ 3,9–6,8 %, s více dostupnými $j$.
- **P2.** Žádný člen nemá $D(a)\ge3$ (T0039: maximum 2).
- **P3.** Podíl členů s $\mu(a)\ge2$ leží v $[21\,\%,\ 25\,\%]$ (T0039: 24,4 % a 24,3 % pro $\ell=16,17$, pomalý pokles).
- **P4.** Podíl certifikovaně nestabilních je mezi členy s $\mu\ge2$ větší než mezi ostatními (T0039: asi dvojnásobný).
- **P5.** Podíl členů s „$\mu(a)\ge2$ nebo $D(a)\ge1$“ leží v $[25\,\%,\ 33\,\%]$.

Selhání P2 by vyvrátilo „$\Delta\le2$ pro všechny členy“. Splnění žádnou horní mez $\Delta$ nedokazuje, protože $D$ je jen dolní mez.

**Bez předpovědi (průzkum):** prvočísla $a\equiv2\pmod3$ v $[3^{18},3^{18}+2\cdot10^7)$. Spočteme podíl s $D(a)\ge1$ a maximum $D$.

## Skript a cena

Skript `newmembers.py` (napsaný po této předregistraci) projde všechny členy pro $\ell=18,19$ a prvočíselný úsek. Odhad je pod
5 CPU-min.
