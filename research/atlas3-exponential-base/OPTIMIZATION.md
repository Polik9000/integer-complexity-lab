# Optimalizace, skládání a dvě neúspěšné zkratky

**Status `PROVEN` pro uvedené identity, odhady a překážky.**
V celém textu jde o maximum při omezeném stabilním defektu.
Používáme [větu A](PROOF.md) a v `2–4 také [větu B](PROFILE.md)
a [odhad D2](DIGITS.md).

## 1. Přesná celočíselná optimalizace staré záruky

[PR #36, §8](https://github.com/Polik9000/integer-complexity-lab/blob/718428c2434abe4f57f63d9daf0858fa9b492b7d/papers/atlas2-exponential/main.tex)
již určuje optimální bázi záruky ve větě R. Zpřesníme ji při pevném
rozpočtu. Za $2q_1+\sum_{i>1}q_i+n+1\le D$ maximalizujeme
$n\prod q_i$, kde parametrů $q_i$ je alespoň dva. Jsou to kladná celá
čísla. Označme $m=\lfloor D\rfloor-3$. Pro $m\ge4$ je optimum

$$
P(m)=\begin{cases}
3^{m/3}&m\equiv0\pmod3,\\
4\cdot3^{(m-4)/3}&m\equiv1\pmod3,\\
2\cdot3^{(m-2)/3}&m\equiv2\pmod3 .
\end{cases}
$$

Je-li $q_1>1$, změňme jej na 1 a přidejme jeden další faktor velikosti
původního $q_1$. Produkt zůstane stejný a změna rozpočtu je $2-q_1\le0$.
Zbývá rozdělit $m$ na aspoň dvě kladné části s největším součinem.
V optimu se rozpočet vyčerpá. Jedničku lze sloučit s jinou částí,
případ dvou částí $1,m-1$ vylepší $2,m-2$. Část $t\ge5$ nahradíme
$3,t-3$ a získáme více. Čtyřku můžeme rozepsat na dvě dvojky.
Tři dvojky prohrávají se dvěma trojkami. Zbývají přesně výše uvedené
možnosti. Jde jen o optimalitu deklarovaného rozpočtu a garantované délky.
O skutečném maximu případných lepších cen starých svědků to nerozhoduje.

V novém bloku $B=4\prod_i(3^{2^i}+1)$ platíme za každý krok zdvojení
jednu jedničku nad cenu přidaných trojek. Rozklad celého součinu před
použitím [T0040](../atlas2/T0040-K-general/README.md) omezí jedna
jednotka v $B(3^\ell+1)+1$. Počet nezávisle posouvaných exponentů
$\ell,k$ tak zůstává dva i při rostoucím $r$.

## 2. Složení uvnitř rodiny

Pro $r,s\ge2$ použijme svědky $N_r,N_s,N_{r+s}$ z bodu 1 věty B.
Začít můžeme z hotového $B_r$ a pokračovat identitou

$$
 B_{r+s}=B_r\prod_{i=0}^{s-1}(3^{2^r2^i}+1).
$$

Následně zvolíme obě nové polohy pro délku $2^{r+s}$.
Dostáváme $K(N_{r+s})=K(N_r)K(N_s)$ a navíc

$$
\delta_{\rm st}(N_{r+s})<
\delta_{\rm st}(N_r)+\delta_{\rm st}(N_s)-3 .
$$

Opravdu $2(5-3\log_3 2)-63/20>3$ z $3\log_3 2<1.893$.
Jde o složení parametrů. Číslo $N_{r+s}$ obecně nevzniká
vynásobením hotových svědků.

## 3. Nerovnosti pro skutečné maximum

Pro $D,E\ge0$ platí

$$
K_{\max}(D+E+7)>K_{\max}(D)\,K_{\max}(E).
$$

Z věty A je levá strana větší než $2^{D+E+2}$, z D2 je pravá menší
než totéž. Tedy funkce $D\mapsto K_{\max}(D+7)$ je supermultiplikativní.
Tento důsledek dvoustranných mezí nedokazuje nerovnost bez posunu.
Pro $D,E\ge6$ máme dokonce

$$
\frac1{128}<\frac{K_{\max}(D+E)}{K_{\max}(D)K_{\max}(E)}<2048.
$$

Stačí v obou směrech použít $2^{D-5}<K_{\max}(D)<2^{D+1}$.
Tyto volné konstanty ukazují, že odchylka od aditivity logaritmu je
omezená nezávisle na obou argumentech. Žádná z těchto vlastností se
nepoužívá k odvození limity.

## 4. Proč nestačí malé rozestupy

**Vynechání přičtené jedničky.** Číslo $a'=B(3^\ell+1)$ má
$a'+1\equiv-1\bmod3^h$ pro $\ell\ge h$ a $B=2(3^h-1)$.
Přechod na $B'=3^h-1$ sice obnoví požadovanou
dělitelnost, ale pro $a'=B'(3^\ell+1)$ už (1) s libovolnou
předem zadanou mezerou neplatí pro všechna velká $\ell$.
Rozklad na $B'$ a $3^\ell+1$ má totiž nad $C_*(a')$ přebytek nejvýše
$\delta(B')+1$ ze Selfridgeovy meze. Tato překážka se týká právě
důkazu pomocí velké mezery.

**Příliš nízký vnější exponent.** V rodině z věty B ponechme $r\ge2$,
ale vezměme $1\le k<\ell-h$. Označme

$$
 T=3^{\ell-h-k}(3^{k+h}+1)+1 .
$$

Potom $N=B3^k T+3^k+2$ a $C(T)\le3\ell+2$.
Při exponentu nula uvnitř výrazu lze násobení jedničkou prostě vynechat,
takže stejný odhad platí i pro $k=\ell-h$.

- Je-li $k=2^i$ pro $0\le i<r$, faktor $f=3^k+1$ leží přímo v součinu
  pro $B$. Tudíž
  $N=f((B/f)3^kT+1)+1$ má cenu nejvýše
  $C(B)+3k+3\ell+4=P$. Při $C_*(N)=P$ by již $K(N)=0$.
  Ani s libovolně velkým $\ell$ tedy nelze pro tyto hodnoty $k$
  současně zachovat obě rovnosti bodu 1 věty B.
- Pro $k=1$ dokonce $N=5((B/5)3T+1)$. Zápis $B$ obsahuje činitel
  $3^2+1=10=2\cdot5$ za sedm jednotek. Rozdělení stojí stále sedm,
  tedy $C(N)\le P-1$. Pro $r=2,\ell=5,k=1$ vyjde $N=117605$,
  $C(N)=36$ proti $P=37$ (kontrola úplnou tabulkou v EXP-0025).
  Zde selže přímo předpověď stabilní ceny.

Tyto dva výpočty vysvětlují, proč musí být poloha vnější mocniny
součástí konstrukce. První překážka platí i pro rostoucí $k=h/2$.
Ze selhání profilu nelze automaticky usuzovat na selhání každé dolní meze pro $K$.

## 5. Optimální volba uvnitř nové třídy

Zafixujme $h=2^r$, $r\ge2$ a uvažujme obecněji

$$
 B_t=t(3^h-1),\quad a=B_t(3^\ell+c)+y,\quad
 1\le t\le3^h,\quad c,y\ge1,\quad tc\equiv y+1\pmod{3^h}.
$$

Zde $c,y$ jsou pevné před volbou $\ell$. Kongruence zajišťuje dělení
$a+1$ číslem $3^h$. Při oddělené úhradě $C(B_t)$, $3\ell+s(c)$,
$C(y)$ a dvou vnějších jednotek je limitní rozpočet při růstu poloh

$$
 Q(t,c,y)=\delta(B_t)+s(c)+C(y)+2 .
$$

Cena $3\ell+s(c)$ pro $3^\ell+c$ stačí pro dost velké $\ell$ podle
afinní věty s hlavou 1. Výraz $Q$ je limitou takto spočtené horní
meze na defekt. **Jediným minimem tohoto rozpočtu je $(2,1,1)$.**
Platí to i při dovolení všech trojic bez dodatečných omezení na rozklady.

Vskutku $B_t=(t-1)3^h+(3^h-1)-(t-1)$ má $s(B_t)=2h$
díky komplementu spodních $h$ číslic. Z D1 tedy
$\delta(B_t)>r+1-\log_2 7$. Pro $s(c)+C(y)\ge3$ máme
$Q>r+6-\log_2 7>r+63/20$, kdežto §1 věty B dává
$Q(2,1,1)=r+5-3\log_3(2(1-3^{-h}))<r+63/20$.
Zbývá $s(c)=C(y)=1$. Pak $y=1$ a $c$ je mocnina tří. Z kongruence
modulo 3 je $c=1$ a z kongruence modulo $3^h$ je $t=2$.

Toto tvrzení nevylučuje lepší konstrukci s jiným blokem, sdílením ceny
mezi operacemi, jiným pozdním výrazem nebo s posuny závislými na $\ell$.
