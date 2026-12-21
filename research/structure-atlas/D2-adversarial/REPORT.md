# Atlas D2 · Adversariální oponentura věty E

**Verdikt pro [revizi 48f5a47](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns)**

Důkaz věty E v této revizi považuji za matematicky správný. Znovu jsem odvodil potřebnou část věty A, dolní mez ve vzorci (4), jednotnost v celé posloupnosti i indukci včetně volby parametrů. Nenašel jsem chybu ani mezeru vyžadující změnu tvrzení. Závěr stojí na těchto argumentech. Žádné konečné hledání samo o sobě takový verdikt neumožňuje.

Pro každou posloupnost nezáporných celých úspor s konečným nosičem dává konstrukce nekonečně mnoho kladných $n$ s $3\nmid n$ a se všemi předepsanými rozdíly $C(3^{j-1}n)+3-C(3^j n)$, včetně celého nulového konce. Výsledek neudává praktickou velikost svědka, hustotu ani záruku prvočíselnosti. Toto je písemná matematická recenze. Formální verifikaci ani posouzení prvenství nezahrnuje.

## Výsledky útoků

| Druh nálezu | Závěr |
|---|---|
| Skutečný protipříklad k E | Žádný nalezen. Žádnou posloupnost jsem nevyloučil pro všechna přípustná n. |
| Chyba v důkazu | Nezjistil jsem nesprávnou implikaci v řetězci A → (1)–(4) → plánování → E. |
| Opravitelná mezera | Nenašel jsem chybějící matematický krok nutný k platnosti závěru. |
| Chybějící zdůvodnění nebo zkratka | U odhadu pro $w$ a při volbě velikosti a jsou v C stručné přechody. Níže je rozepisuji včetně explicitní postačující meze. |
| Vyvrácená zesílení | Neplatí společný práh k pro proměnný koeficient ani práh pro a nezávislý na t. Selhává vypuštění stabilnosti t, vypuštění podmínky na vlastní rozklady i záměna vnitřních cen za normalizované. |
| Neúspěšné pokusy o vyvrácení | Prověřil jsem alternativní součty a součiny včetně shodných cen, společné dělitele, pozdní dodatečný pokles, posun nul i kumulaci přenosů. |
| Nezávisle odvozeno | Oddělení součinů přes šířku menšího činitele, jednotná mez prvního minima, přesná cena při vložení poklesu a indukce. Pro konkrétní dvojice navíc konečný test konkurenčních podílů. |

## Proč je nejnebezpečnější záměna kvantifikátorů skutečně neplatná

Položme $h=1$, $t=8$, $a=3^k+4$, $b=3^{k-1}+4$. Pro velká k mají obě čísla ciferný součet 3. Platí $3^h b=a+t$ a $b<3^k$. Koeficient $a$ je stabilní a všechny jeho vlastní rozklady mají dostatečnou rezervu. Vzorec (4) s jedním prahem pro k nezávislým na a by při $j=0$ předpověděl cenu $6k+5$. Přitom

$$
a3^k+b=(3^{k-1}+1)(3^{k+1}+4)
$$

má pro všechna dost velká k cenu nejvýše $6k+3$. Stačí existence levnějšího výrazu. Tento příklad přetrvává pro libovolně velké k, i když se bloky číslic nepřekrývají.

V [původním důkazu](https://github.com/Polik9000/integer-complexity-lab/blob/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns/PATTERNS.md) má každý krok jiné pořadí voleb. Nejprve se určí seznam a společné m. Tím se zafixují zbytky $t_i$, jejich váhy i potřebné rezervy. Poté se zvolí $\ell$ a postupně $k_i$. Při volbě $k_i$ již existuje konkrétní dvojice $a_{i-1},b_i$. Lze tedy použít práh závisející na celé této dvojici. Dostatečnou velikost pro další krok lze splnit zvětšením $k_i$, aniž by se změnil předchozí vstup. Diagonální příklad výše tuto závislost porušuje.

## Tři rozhodující matematické kontroly

1. **Všechny optimální kořeny.** Při pevné mezi na součin ternárních vah je omezen i celkový počet přenosů. V součinu $df=N$ s $d\le f$ má každý blok $d3^r$ šířku nejvýše $\tfrac12\log_3 N$. U $N=a3^k+b$ s pevnými a,b je mezera mezi nízkými a vysokými exponenty po započtení přenosů nakonec širší. Nízká část je tedy součtem celých bloků a $d\mid b$. Funguje to pro každý stejně levný rozklad a také pro rozklady s omezeným příplatkem ke stabilní ceně. Pro součet s menším sčítancem nad b by si výpůjčka vyžádala neomezenou ternární váhu. Tím se získá úplný seznam kandidátů. Indukce na b dává jejich skutečné ceny.
2. **Proč se ve vzorci (4) platí běžná cena.** Před prvním násobitelem $a3^v$ mohou na levné cestě nastat jen odčítání a dělení mocninami tří. Se značením C platí $1\le w\le\sum x_i\le3^{(S-s(y))/3}$, protože samotný součet všech $x_i$ lze sestavit za $\sum C(x_i)$ jedniček. Pro $B=\lceil S/3\rceil$ stačí $a>3^B$ a $a\ge t\,3^{B+\lfloor WS/2\rfloor}$ k vynucení $y=3^u$. Hornerovo vyhodnocení zbytku pak vyžaduje $\sum C(x_i)\ge C(t)+3(u+v)$. Příspěvek $3v$ přesně vyrovná odečet na násobiteli. Uvnitř minima proto zůstává $C(3^v a)$. Na příkladu $a=683,t=4,h=1$ by normalizace dala při $j=2$ posun 25 místo 27.
3. **Proč se nemůže objevit další pokles.** U čísel s omezeným defektem je jednotně omezen první index stabilního minima. V prvním minimu nelze mít v optimálním součinu volnou trojku, která by umožnila dosáhnout téže hodnoty o krok dříve. Koncové činitele mají omezený počet i omezené 3-adické valuace. Pro pevnou dvojici a,b stačí tedy větu A použít jen pro konečně mnoho j. Pravá strana (4) se ustálí nejpozději od $h+K(a)$. Pro starý pokles f po q krocích je změna běžné ceny $3q-f$. Při $f>3q$ vznikne nový rekord právě na tomto místě. Předepsané navýšení o $3q$ za každé budoucí vložení zachová rozestupy i všechny nuly. Poslední exponent může nabývat všech dostatečně velkých hodnot. Prázdný vzor pokrývá $3^\ell+1$ pro velká $\ell$.

### Nezávislá záloha pro slabší výsledky

I kdyby selhalo obecné vkládání, pro jediný pokles velikosti G v kroku h stačí A a oddělení vlastních faktorů. Vezmeme $a=3^\ell+3^h(1+3+\cdots+3^G)-1$ a $b=(a+1)/3^h$. Před h je plný násobitel nemožný. Od h musí cesta s ním zaplatit alespoň jednu jednotku před ním a jednu za ním. Přesné ceny dosáhne $a(3^{k+h}+1)+1$ v kroku h a následná násobení třemi. Podrobnosti jsou v [ATTACKS.md](ATTACKS.md). Tento argument nepotřebuje stabilitu jedničky, která by byla nepravdivá. Dává každou kladnou dvojici $(K,\Delta)=(h,G)$ nekonečně často, tedy i současnou neomezenost. Na větě A ovšem stále závisí.

## Co ověřily programy

| Rozsah | Výsledek a mez interpretace |
|---|---|
| Nezávislé skládání stromů podle počtu listů | Všechny ceny a 12 942 optimálních kořenů do 4 096 souhlasí s A. |
| Všechny vlastní součiny do milionu | Z 61 863 682 voleb součinu a řezu splnilo 4 887 970 test oddělení. U žádné z nich neselhala dělitelnost. Slabší neostrá verze selhala již na $84=4\cdot21=3^4+3$. |
| Cena a příznaky do 400 milionů | 133 333 333 přechodů, 5 489 673 přísných poklesů, 7 019 sousedních dvojic. Pozorovaný prefix nezaručuje nulový ocas. |
| Obrácená rekurence | 442 476 stavů. U 3 513 porovnání s dostatečnou rezervou i vyloučením konkurenčního podílu souhlasil vzorec (4). Jen u 12 byl druhý výraz ostře lepší. Žádné z těchto 3 513 porovnání nepokrývalo společného dělitele nad 1. |
| Plánování a přenosy | 16 384 vzorů pro průběžná minima a 11 667 kroků výpočtu číslic. Ve 2 990 krocích byly a i t sudé. Jde o kontrolu aritmetiky modelu, bez certifikace asymptotických prahů. |

Znovu sestavené vstupy prošly kontrolou B proti původnímu manifestu A před i po analýze. Všech pět výstupů se při čistém opakování shodlo po bajtech. U malých příkladů stabilních cen jsem použil [Altmanovu větu 8.2 a její důkaz](https://arxiv.org/pdf/1606.03635#page=30). Historický výpočet pokrytí jsem neopakoval. Obecný argument pro E tento vstup nepoužívá.

## Podklady a hranice oponentury

* [Slepý zápis](BLIND.md) v [prvním samostatném commitu](https://github.com/Polik9000/integer-complexity-lab/commit/a5d5dc89626db7781a7347c4ebe187b9bbb12e80) před otevřením důkazů.
* [RIGIDITY-CHECK.md](RIGIDITY-CHECK.md) obsahuje samostatné odvození věty A. [ATTACKS.md](ATTACKS.md) rozebírá E, zdůvodnění prahů a vztah k vedlejším větám B–D.
* [COUNTEREXAMPLES.md](COUNTEREXAMPLES.md) uvádí konkrétní i nekonečné protipříklady k zesílením. [TESTS.md](TESTS.md) obsahuje úplné rozsahy, závislosti a reprodukci pomocí [replay.sh](replay.sh).
* Použité revize jsou [A 70d0c62](https://github.com/Polik9000/integer-complexity-lab/tree/70d0c6226ec4da40e581334ff473f6e300f90d73/research/structure-atlas/A-data), [B c847aec](https://github.com/Polik9000/integer-complexity-lab/tree/c847aec7416d14e6d1ba49b5699003cedb3f62a4/research/structure-atlas/B-audit) a [C 48f5a47](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns). Výstupy D1 ani D3 jsem nečetl. Původní větve i centrální evidenci ponechávám beze změny.
