# F1 — doporučení

Doporučení jsou seřazená podle priority. Žádné z nich nevyžaduje změnu matematického obsahu věty E.
Odkazy F1-xx vedou do [`ISSUES.md`](ISSUES.md).

## 1. Před odesláním externímu lidskému recenzentovi (nutné)

1. **Formalizovat cestu v rekurenci** (F1-01). Přidat definici cesty, ceny cesty a rovnosti
   $F=\min$ cen cest. Do §6 přidat indukční důkaz identity
   $3^{j-h}(a+t)=a3^ry+\sum_i3^{r_i}x_i$ s $r_i\le r-v$. Odhad: 15–20 řádků.
2. **Rozepsat argument přenosů v separaci** (F1-02). Pět kroků podle BLIND §4.1: model slévání,
   počet slití, linie, oddělení nízké a vysoké oblasti, bloky $d3^r$. Odhad: 10–15 řádků. Jako
   alternativu lze uvést argument z C.
3. **Vložit poziční invariant $(\mathrm I_i)$ do §8.2** (F1-06) jako lemma s indukčním důkazem.
4. **Sjednotit značení** (F1-03) a přidat tabulku symbolů.
5. **Upravit evidenční status** (F1-04). Dokud důkaz nezkontroluje člověk, uvádět „PROVEN
   (AI-checked, human check pending)“, nebo dle rozhodnutí vedoucího status slabší.

## 2. Drobné úpravy textu (doporučené)

6. F1-07: jednoznačně formulovat rozklad v lemmatu o uniformitě.
7. F1-08: výslovně napsat $a\ge3t$ a $t<2a$ v §6.
8. F1-10: v §5 nahradit „$a\nmid3^{j-h}(a+1)$“ odkazem na $\gcd(a,b)=1$ a $3\nmid a$.
9. F1-09: tvrzení o remízách přesunout mimo hlavní linii.
10. F1-05: do úvodu jednu větu o tom, že prahy jsou explicitní, ale astronomické, a že realizace
    nelze ověřit výpočtem. Připojit příklad $(1,17)$.

## 3. Pro lidského recenzenta (na co se zaměřit)

Podle F1-11 prošly části nové v E jen jedním nezávislým auditem. Doporučené pořadí čtení:

1. §6, vkládací lemma (4), zejména krok „vynucení $y=3^u$“ a Hornerovo účtování. Je to
   matematické jádro.
2. §8.2, číslice ve verzi $U_{Q_0}+1$, $\{0,2,8\}$. Je nová v E.
3. §3, separace (verze D2) a „one onset“ (nové v E).
4. §2, lemma o uniformitě.

Současná délka PROOF (335 řádků) je pro lidského čtenáře příliš hutná. Po doplnění bodů 1–4 odhaduji
plnou verzi na 15–20 stran. To je přiměřený rozsah pro časopisecký článek nebo samostatný preprint.

## 4. Priorita a literatura

11. **Nárokovat si původnost jen u věty E** (inverzní konstrukce celé posloupnosti v pevné rodině),
    ne u věty A. Ta pravděpodobně spadá do ohlášené práce Altmana a Ariase de Reyny *The Complexity
    of $q3^k+r$* (F1-12). Formulace v PRIORITY E („Suggested priority language“) je v tomto ohledu
    přiměřená a doporučuji ji převzít.
12. **Odpověď na Altmanovu otázku formulovat přesně** (F1-13). Věta E odpovídá na třetí část
    otázky (neomezenost $K$ a $\Delta$, i současnou). Druhou část řeší jen v doslovném smyslu.
    Hustotu neřeší.
13. **Před podáním článku** vedoucí projektu rozhodne, zda a jak ověřit obsah ohlášené práce [8]. Kontakt
    s autory je podle CLAUDE.md §3.10 rozhodnutím vedoucího projektu. Tento audit nikoho
    nekontaktoval.

## 5. Pro správu projektu

14. Do `RESULTS.md` zatím nic nepřidávat jako `PROVEN` bez kvalifikace (bod 5). Návrh řádku:
    „Věta E (realizace všech konečných posloupností poklesů v rodině $a3^k+b$): PROVEN (AI-checked:
    D1, D2, F1; human check pending), důkaz `research/structure-atlas/E-synthesis/PROOF.md`.“
    Rozhodnutí je na vedoucím projektu.
15. Formalizace v Lean je možná, ale náročná. Nejlepším prvním kandidátem je §8.2 (čistá aritmetika
    číslic) a lemma o číslicích ze §2. Formalizace (4) by vyžadovala celou teorii věty A.
16. Až budou E a F1 sloučeny, je vhodné doplnit záznam do `RESEARCH_LOG.md`. Tento PR soubory mimo
    svůj adresář nemění (stejně jako PR #23–#27).
