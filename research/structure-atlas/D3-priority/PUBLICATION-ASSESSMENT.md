# Vědecký význam a návrh samostatného článku

**Doporučení k [revizi 48f5a47](https://github.com/Polik9000/integer-complexity-lab/tree/48f5a47259b9461bbab543cc8df6df4474949af7/research/structure-atlas/C-patterns), 21. 12. 2026.** Za předpokladu správnosti důkazu má věta E dostatečný matematický obsah pro samostatný odborný článek. Doporučuji připravit rukopis soustředěný na realizaci celých drah a před odesláním vyřešit co nejvíce z otázky překryvu. Tento dokument je rešerší priority. Nepředstavuje externí matematickou recenzi, formální verifikaci ani doporučení okamžitě zveřejnit výsledek.

## 1. V čem spočívá přínos

[Altmanova otázka v disertaci z roku 2014](https://hjaltman.github.io/thesis-FIXED.pdf#page=133) a její [časopisecká formulace z roku 2018](https://math.colgate.edu/~integers/s45/s45.pdf#page=10) se výslovně ptají na neomezenost $K$ a $\Delta$. Už věta B by ji dala současně, s dolním odhadem velikosti obou veličin podél vhodné nekonečné posloupnosti. Dále je k dispozici explicitní, byť hrubá horní mez na $K$. Pro $\Delta$ existoval jednoduchý horní odhad již dříve. Přirozená hustota nestabilních čísel zůstává mimo dosah těchto výsledků. Přesné rozlišení je v [OPEN-QUESTIONS.md](OPEN-QUESTIONS.md).

Věta E by změnila popis možného chování z nutných podmínek na **úplnou charakterizaci**. Rozdíly po sobě jdoucích hodnot $C(3^j n)-3j$ tvoří právě všechny posloupnosti nezáporných celých čísel s konečným nosičem. Ani nesoudělnost vstupu se třemi a libovolná předem stanovená dolní mez na počet různých prvočíselných dělitelů nepřidávají další omezení. Neurčuje se výchozí cena, nejmenší svědek ani četnost.

Význam hodnotím jako výrazný uvnitř výzkumu stability celočíselné složitosti. Je tu přesná odpověď na publikovanou otázku, silnější klasifikace i přenositelná metoda pro sestavování optimálních výrazů. Zatím chybí podklad pro hodnocení jako průlom v obecné teorii čísel nebo ve výpočetní složitosti. Neřeší se rovnost u všech mocnin dvou, asymptotika obecného $C(n)$, přirozená hustota nestabilních čísel ani existence prvočíselných realizací všech vzorů. Není známo, zda kontrolovatelné svědky pro složité seznamy lze konstruovat prakticky.

### Pořadí tvrzení podle samostatné hodnoty

1. **Věta E a její důkaz.** Největší obsah má skládání libovolného počtu přesně zadaných poklesů. Klíčem je formule pro minimum běžných cen v PATTERNS (4), kontrola všech konkurenčních rozkladů a skutečná dosažitelnost předem spočítaných parametrů. Jediný pokles má užitečný vlastní krátký důkaz.
2. **Kvantitativní část B.** Podél jedné posloupnosti $K,\Delta=\Omega(\log\log n)$ ve smyslu dvou souběžných dolních mezí. Z čistě existenční E neplyne. Doporučuji ji ponechat, pokud projde samostatnou kontrolou závislosti všech prahů na parametrech.
3. **Věta D o stabilních gramatikách.** Neomezenost $I_*-C_*$ je významnější než jednotlivý příklad. Zvažoval bych ji v navazujícím textu spolu s otázkou aritmetických kompaktů. Je zapotřebí samostatně rozlišit cenový a topologický důkaz.
4. **C a C18.** Obrácení podmínky aditivní nerozložitelnosti a nekonečnost všech přesných sousedních rozdílů mají čisté formulace. Zejména sousední výsledek se dá podat velmi krátce podle [reportu §7.1](REPORT.md). Jeho slabší verze již plyne z [W]. U kratšího argumentu výslovně uvést, že vznikl během tohoto rozboru po přečtení cílové věty.
5. **Pomocná věta A, C1, příklady a data.** A je důležitý nástroj s vysokým rizikem překryvu. Přímý kvantitativní důkaz je užitečný i v případě starší existence kvalitativní verze. Údaje z Atlasu mají hodnotu jako motivace, kontrola hranic a zdroj příkladů.

Položky A–H z rešeršního zadání mají společné logické jádro a měly by být uvedeny jako jedna hlavní věta s důsledky. Samotnému faktu, že žádný jiný text nehlásí pozorovaných 27 případů v konkrétním intervalu, nepřikládám prioritu obecné věty.

## 2. Doporučený tvar rukopisu

Pracovní název **Realizing arbitrary drop patterns in integer complexity**. Pro úvod je obhajitelná následující formulace, pokud se důkaz potvrdí.

> We show that every finitely supported sequence of nonnegative integers occurs as the successive drops of the normalized integer complexity along the powers of three multiplying a fixed input. Each pattern is realized by infinitely many inputs coprime to three. In particular the stabilization index and the total drop can be prescribed simultaneously as any two positive integers, answering the unboundedness part of Altman’s Question 2.

Při samotném nároku na novost doporučuji omezenou větu „We have not found a previous realization theorem with these quantifiers.“ Zvlášť uvést, že připravovaná práce o $q3^k+r$ byla ohlášena a její plný obsah nebyl k dispozici. Důkaz o ceně $73\cdot3^k+79$ výslovně připsat předchůdcům prostřednictvím [AR23, §5.2 a odkazu 12](https://arxiv.org/pdf/2302.06224#page=11). Nedávat vlastnímu výsledku status prvního důkazu na základě nedostupnosti jejich rukopisu.

| Část článku | Co je potřeba skutečně doložit |
|---|---|
| Úvod | Definice ceny, normalizace, konvence $C_*(1)=0$, všechna $j$ včetně ocasu, přesné znění otázky z [A18], starší příklady [D14] a zvláštní rodiny [SS]. |
| Strukturní příprava | Pro hlavní větu stačí běžné $C$. Dát jednu uzavřenou cestu k rovnoměrné stabilizaci a k oddělení všech součinů s rezervou. U každého pomocného tvrzení uvést známou verzi. |
| Jeden pokles | Krátká konstrukce $a=3^\ell+c$, velká cena vlastních rozkladů a výběr $b=(a+1)/3^h$. Tato část musí zůstat čitelná i samostatně. |
| Vložení dalšího poklesu | Samostatné lemma s přesným pořadím kvantifikátorů. Do důkazu uvést $a=79,t=53$ jako varování před vypuštěním předpokladu. |
| Libovolný seznam | Plánování odzadu, pomocné stabilní zbytky, kontrola číslic, nezávislost dostatečně velkých parametrů, poslední volný exponent a složení všech kroků. |
| Důsledky | Každá dvojice, mnoho prvočíselných dělitelů, hranice pro prvočísla. Případně samostatná kvantitativní část B a krátká poznámka k sousedům. |
| Dodatky | Konečné kontroly a jejich reprodukce pouze tam, kde je článek používá. Čistě analytické jádro by mělo jít číst bez tabulek Atlasu. |

### Co by měl nezávislý recenzent zkusit vyvrátit

* Záměnu „pro každý pevný $j$ od nějakého $k$“ s „od jednoho $k$ pro všechna $j$“. Doložit uniformní mez na první minimum a konstantnost obou stran po konečném prahu.
* Opomenutí stejně levných součinů, zejména s mocninou tří v děliteli, se společným dělitelem $a,t$ nebo s kladným přebytkem stabilní ceny. Doložit, jak se rezerva zachová při přechodu na nový koeficient.
* Neoprávněný předpoklad $w=1$ či $y=3^u$. Prověřit kladnost, celočíselnost a omezenost $w$, velikost $a$ vzhledem k $t,W,S$ a důkaz sporem přes trojkové číslice.
* Ztrátu členu $3v$ při účtování druhého sčítance. Právě zde by nahrazení běžných minim normalizovanými změnilo budoucí velikosti poklesů.
* Kruhovost volby délek a exponentů. Odlišit formálně spočtené váhy od skutečných, zkontrolovat všechny tři počty dodatečných přenosů a indukčně oddělit bloky. U B ověřit, že $k$ nepřeroste $\exp(O(m))$.
* Uvažují-li se kompakty, ověřit [AR24] i pro druhou gramatiku se všemi axiomy. Pouhá shoda konkrétních konečných výpočtů vnějších exponentů nestačí.

Jde o kontrolní body pro posouzení, nikoli zprávu o výsledku jiných oponentur. Při přípravě rukopisu doporučuji vést záznam o způsobu vzniku důkazů a přínosu výpočetních i AI nástrojů. Osoba přebírající autorství by měla být schopna sama rekonstruovat všechny důkazy a popsat, co prošlo lidskou kontrolou.

## 3. Kdo je věcně vhodný k posouzení

Podkladem jsou konkrétní práce v [bibliografii](SOURCES.md). Seznam nevyjadřuje souhlas odborníků ani dostupnost k recenzi. Nebyl osloven nikdo.

| Odborník | Důvod a nejpřínosnější úloha |
|---|---|
| Harry J. Altman | Autor otázky, pokrytí i stabilizačního algoritmu [D14, W, A18]. Nejdůležitější zdroj pro rozsah [Q], předchozí znalost vzorů a hypotézy [SS]. |
| Juan Arias de Reyna | Spoluautor [Q, SS] a autor [AR23, AR24]. Konkrétní cena u 73, dosah výsledků o inkrementu, souvislost s kompakty a historie sousedních rozdílů. |
| Joshua Zelinsky | Spoluautor [AZ] a autor [Z22]. Vhodný pro nezávislé posouzení optimálních součinů, struktury nízkého defektu a správnosti předávání rezervy. |
| Qizheng He | Autor [HE]. Algoritmická kontrola malých příkladů, efektivity prahů, nezávislých výpočtů jedné ceny a hranic experimentů. |
| Jānis Iraids | Spoluautor [LV1, LV2]. Historie vynucených součtů, experimentální tvrzení a význam dat pro výběr hypotéz. |
| John M. Campbell | Autor [CAM] a A380464. Přesné odlišení levnějších násobků bez normalizace a porovnání s výsledky o pevném násobiteli. |
| Sergei Konyagin nebo Kristina Oganesyan | [KO]. Kvantitativní počítání výjimek, rovnoměrnost a dosah asymptotických dolních odhadů. |

Pro vyjasnění priority jsou první dva jmenovaní přirozenými zdroji informací. Vzhledem k jejich účasti na [Q] by zároveň bylo užitečné nezávislé posouzení někým mimo tuto autorskou dvojici. Věcně nejdůležitější informace z [Q] by byly datovaná verze, přesné hypotézy, výrok o všech kořenech, případné řízení vnějších mocnin a jakýkoli výsledek o opačném problému předepisování drah. Rozhodovací tabulku pro možná překrytí obsahuje [PRIORITY-MATRIX.md](PRIORITY-MATRIX.md).

**Závěr.** Připravit samostatný článek dává smysl. Nejsilnější tvrzení o původnosti se zatím týká přesných kvantifikátorů věty E a mechanismu jejich realizace. Nárok na definitivní světové prvenství by z dostupných podkladů nebyl podložen.
