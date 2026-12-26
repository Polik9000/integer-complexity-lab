# T0058 red team — fáze 2 (nálezy)

Recenzent: nezávislý red team (Claude, oddělený kontext), 2026-12-25.
Předmět: `research/atlas2/T0058-U-upper/README.md`, `hypotheses/H-0016-U-positive-density.md`, `experiments/EXP-0021-T0058-tightness-hazard/` (pracovní strom větve `research/loop`, výsledky zatím necommitnuté).

## Verdikt: **správně s opravami**

- Důkazy Tvrzení 1 (a)–(d) a Tvrzení 2 jsou správné a úplné. Konstanty v Tvrzení 3 sedí.
- Všechna čísla EXP-0021 jsem reprodukoval bajt po bajtu. Nezávislá kontrola v numpy dala na pěti blocích stejné výsledky.
- Předregistrace je v pořádku, s výhradami (viz #6 a #10).
- Fatální chyba není.
- Vadí ale čtyři věci:
  - heuristika je na několika místech podaná jako fakt;
  - „hazard závisí jen na z“ neplatí pro z ≤ 0 (můj test na jemné mřížce, #2);
  - popis přesnosti modelu je zavádějící;
  - formulace překážky tvrdí víc, než je dokázáno.
- Outcome C je obhajitelný, jen se musí zúžit na jmenované metody (#5).

## Nálezy

| # | závažnost | místo | popis | oprava |
|---|---|---|---|---|
| 1 | needs fix | README: jednovětý výsledek, Verdikt bod 5 (tučně), oddíl „Pro středoškoláka“ | Heuristika je podaná jako fakt. Tučná věta „V obou případech #U(X)=o(X) neplatí“ nemá kvalifikaci. Dál „Z toho pravidla plyne odhad: … stálý kladný podíl, asi desetina. Nejsou tedy vzácná, ale ani většina.“ Podle CLAUDE.md §4 je výrok bez štítku „not a claim“, tady se ale jako tvrzení čte. | Psát „v modelu / heuristicky (H-0016, `CONJECTURE`)“. „Plyne“ nahradit „model naznačuje“. „Asi desetina“ a „ani většina“ opravit podle #3 a #4. |
| 2 | needs fix | README („závisí **jen** na relativním defektu“), H-0016 (b) („independent of the size of n“) | Kolaps platí jen ve zkoumaném pásmu z ∈ [0,34; 2,72] (středy binů). Pro z ≤ 0 hazard při pevném z s velikostí **roste**. Jemná mřížka se z počítaným pro každé číslo (`indep_check.txt`): z ∈ [−0,4; −0,2) dává 0,87 % (b=25), 1,18 (28), 1,28 (29), 1,33 (30); z ∈ [−1,0; −0,8) dává 0,24 → 0,39 / 0,37 / 0,44 %. Blok 21 je při z ≤ 0,4 výrazně níž (z ∈ [0,2; 0,4): 3,07 % proti 4,3–4,5 %). Rozšířené φ ze všech binů 20/24/28 není ani monotónní (`check_jsonl.txt`). Pásmo [0,3; 2,8] autor zvolil až po pohledu na bloky 20/24/28. Do pásma z ≤ 0 přitom spadá asi polovina čísel (b=29: 181 M z 358 M). | V (b) uvést platnost jen pro z ≳ 0,3 a b ≳ 23, „jen“ nahradit „přibližně“. Nesoulad při z ≤ 0 zapsat jako protidoklad. Ve středním pásmu z ∈ [0,4; 2,2] je kolaps na jemné mřížce dobrý: ±7 % pro b = 28–30, b = 25 je při z < 1 o 10–17 % níž. |
| 3 | needs fix | README Verdikt 5, H-0016 Evidence (poslední odrážka) | Horní polovina heuristiky („hustota ostře pod 1“, „ani většina“, „≈ 1/2 při rostoucím rozptylu“) potřebuje, aby hazard při záporném z zůstal malý stejnoměrně ve velikosti. Data ukazují opak: drift nahoru při z ≤ 0 (#2) a rostoucí hazardy pozdějších kroků (T0001: h₂/h₁ z 0,13 na 0,26). „≈ 1/2“ navíc předpokládá symetrické limitní rozdělení z. Hrubá šikmost z binů je −0,15 až −0,18. Dolní polovina („hustota > 0“) potřebuje jen první krok a jako heuristika je v pořádku. | Ponechat jen „> 0“. „< 1“ a „≈ 1/2“ buď vypustit, nebo označit za další, daty nepodložený předpoklad. |
| 4 | needs fix | README (Model, tabulka), EXP-0021 Post-hoc, H-0016 Evidence | „Model pozdější kroky nadhodnocuje o 10–15 %“ je zavádějící. O 8–20 % se liší kumulativní podíly (b=26: +8,5 % a +15 % pro H=2, 3; b=22: +14 % a +20 %). Hazardy v jednotlivých krocích j = 2, 3 model nadhodnocuje **1,8–2,1×** (b=26: 2,74 proti 1,51 %, 1,29 proti 0,66 %; b=22: 2,48 proti 1,19 %, 1,01 proti 0,51 %). H=1 naopak podhodnocuje o 6–10 % (extrapolace pod z = 0,34). Předpoklad „markovský jen v z“ tedy vlastní data vyvracejí, protože čísla, která v kroku 1 neklesla, mají nižší hazard. „9–10 %“ ani „asi desetina“ podložené nejsou. Pozorovaná dolní mez je 7,87 % mezi 3 ∤ n (b=26, H=3). Mezi všemi n je podíl menší, protože násobků 3 je nestabilních asi 1,2 % (T0001). | Uvádět poměry hazardů po krocích. Odhad psát jako „≥ 7,9 % mezi 3 ∤ n pozorováno, model nadhodnocuje“, ne jako „desetina“. |
| 5 | needs fix | README: první odstavec („Nebudeme ho ale umět vyvrátit, dokud nebude metoda … s chybou menší než 1“), „Proč nové“ („proč ji **nelze** získat“), oddíl Překážka | Meta-tvrzení o nemožnosti nejsou dokázaná a oddíl Překážka nemá štítek. Dokázané jsou jen dvě věci: certifikáty typu R-0306/R-0307 a počítání KO s omezeným k (Tvrzení 2) rozhodnou nanejvýš množinu hustoty 0. Věty „netriviální mez potřebuje C(n)=C_*(n) pro kladný podíl“ jsou jen přeformulování (tautologie), ne překážka. Nevylučuje se agregátní počítání bez certifikace jednotlivých n: z #{n∈[X,2X]: C(3n) ≤ v+2} ≥ #{n∈[X,2X]: C(n) ≤ v} + εX plyne d̄(F₁) > 0. Takový argument by potřeboval znát rozdělení C s přesností O(1), ne „chybu < 1“ pro každé číslo. A i pro jednotlivé n stačí chyba menší než velikost poklesu, nemusí to být 1. | Napsat „známé metody (R-0306, R-0307, Tvrzení 2) to nedávají, jinou neznáme“. Doplnit štítky (`PROVEN` pro jmenované části, zbytek jako komentář). Zmínit agregátní cestu a co by vyžadovala. |
| 6 | cosmetic | EXP-0021 Q1, README „ověřili na číslech, na která jsme se předtím nedívali“ | Q1 je **interpolační** test. Liché bloky leží mezi viděnými 20/24/28/30. Agregátní podíly F₁ všech bloků (i lichých) byly známé z R-0305 a střední δ lichých bloků z výstupu P4. Ve prospěch testu: je ostrý v rychlosti posunu. Projde jen pro posun c ∈ [0,18; 0,20] na blok, skutečné přírůstky jsou 0,196–0,209 (c = 0,15 i c = 0,22 selžou; `check_jsonl.txt`). | Napsat „interpolační test mezi viděnými bloky, ostrý v rychlosti posunu“. |
| 7 | needs fix (malé) | README / EXP-0021, blok 30 | Blok 30 (částečný) autor viděl před registrací Q1. Na úrovni binů má v pásmu buňku d=7, z=0,41 s poměrem **1,52**, a ta není nikde uvedená. Uvedené jsou jen poměry bloku 29. Na jemné mřížce jde z velké části o artefakt středů binů v částečném bloku (z ≈ 0,4: 7,64 % proti 7,00 % v b=29, tj. +9 %). | Buňku uvést, i s vysvětlením. |
| 8 | cosmetic | stats.c / q1.py / model.py | z = d + ½ − δ̄ podle středu binu se od skutečného průměru z v binu liší o 0–0,3 (b=28, d=9: 2,72 proti 2,45; b=25, d=7: 1,32 proti 1,13). Osa z u φ je tedy posunutá. Model pak kombinuje takové z se skutečným posunem s·j. Je to přesně riziko z fáze 1 (d): diskrétnost C proti spojitému 3 log₃ n. | Pro kolaps i model počítat z pro každé číslo zvlášť (jemná mřížka). |
| 9 | cosmetic | EXP-0021 README (Q1, commit 91881a1) | Text říká „nine points“, `q1.py` jich bere 8. Bin b=20, d=7 má jen 4 010 < 10⁴ čísel. Závazný je kód. | Opravit na „eight“. |
| 10 | cosmetic | EXP-0021 README Results | Stojí tam „`stats.jsonl` … committed“, soubor je ale zatím netrackovaný. Netrackované jsou i score/q1/model výstupy, H-0016 a README T0058. Git dokládá jen to, že P1–P5 (d894ec6, 15:31:13) a Q1 (91881a1, 15:32:57) byly commitnuté dřív než výsledky. Pořadí „běh po d894ec6“ z gitu doložit nejde: mtime souborů stats.jsonl, score.txt a q1.py je 15:32:57.88–.90, tedy přepsaný v okamžiku commitu. Kód je deterministický. | Výstupy commitnout. Pořadí popsat poctivě („výsledky nebyly commitnuté před predikcemi“). |
| 11 | cosmetic | README Verdikt 1 | „3,1 % → 6,3 %“ jde od b=12 po **částečný** blok 30, což není řečeno. R-0305 uvádí 3,81 (b=14) → 6,20 (b=29). U T₁₀₇ „8,1 → 5,8 %“ začíná na b=12, ale b=13 má 8,70 %. | Uvést bloky a „částečný“. |
| 12 | cosmetic | README / H-0016, předpovědi | Plný blok 33 potřebuje N ≥ 3(2³⁴−1) ≈ 5,15·10¹⁰, ne „≥ 5·10¹⁰“. | Opravit. |
| 13 | cosmetic | README | „Nové pozorování“ bez rešerše literatury. Věta „průměrné δ ≈ 0,31 log₃n + 1,1“ v oddílu Tvrzení 3 nemá štítek. H-0016 „blocks 20, 24, 28 collapse“: těch 8 bodů nemá žádné společné z, takže samy o sobě ukazují jen monotonii. Skutečným dokladem je Q1. | „Nové v repozitáři“; `OBSERVATION`; v H-0016 opřít (b) o Q1. |

## Kontrola bodů zadání

1. **Tvrzení 1, 2.**
   - (a): n ∈ U ⇔ ∃k ≥ 0: 3^k n ∈ F₁, protože posloupnost C(3^k n) − 3k je nerostoucí. Z F₁ ⊂ U plynou meze d̄ i d̲. OK.
   - (b) plyne z C(3^k) = 3k. OK.
   - (c): #(xT_x ∩ [1,X]) = #T_x(X/x), takže d̲(U) ≥ d̲(T_x)/x. Liminf přes reálná X/x je totéž co přes celá čísla. OK.
   - (d) OK.
   - Tvrzení 2: obraz n ↦ 3^k n je prostý, #{n ≤ X: 3^k n ∈ E} ≤ #E(3^k X) = o(X) pro pevné k, sjednocení je konečné. OK.
   - Ověřil jsem 107 ∈ F₁: C(107) = 16, C(321) = 18, tj. C(107·3^k) − 3k = 16, 15, 15, …
2. **Tvrzení 3.**
   - KO Thm 2: ‖n‖ > 3,06 log₃ n ⇔ δ > 0,06 log₃ n, pro skoro všechna n.
   - Cor. 1: limsup ‖n‖/ln n ≤ 3,237 ⇒ ‖n‖ ≤ (3,237+o(1))·ln 3·log₃ n = (3,556+o(1)) log₃ n pro všechna velká n ⇒ δ ≤ (0,556+o(1)) log₃ n.
   - 3,237·1,098612 = 3,5562. Okno [0,06; 0,556]·log₃ n má šířku ≈ 0,5 log₃ n. Správně, štítek `LITERATURE` odpovídá BIBLIOGRAPHY ◐.
3. **Předregistrace.**
   - `git show --stat d894ec6`: README s P1–P5, stats.c, score.py.
   - `git show 91881a1`: text Q1 a q1.py.
   - `git diff d894ec6 -- score.py stats.c` a `git diff 91881a1 -- q1.py` jsou prázdné, skripty se po běhu neměnily.
   - `git diff` README EXP-0021 mění jen zástupný text pod „Results“, plán zůstal netknutý.
   - Výhrady: #6, #9, #10.
4. **Přepočet.**
   - `cc -O2 -Wall -o stats stats.c -lm; ./stats cost.bin` (20,2 s user) dal výstup **bajtově shodný** se `stats.jsonl` (SHA-256 `d23e7893…a8e2ca`).
   - `score.py`, `q1.py` a `model.py` (`python3 -I`) daly výstupy shodné se `score.txt`, `q1.txt` a `model.txt`.
   - `sha256sum cost.bin` = `3e0f0db5…c37284`, souhlasí.
   - Nezávislý `indep_check.py` (numpy, strided view, jiný kód) na blocích 21, 25, 28, 29 a 30p ověřil počty, střední δ, podíl F₁, t₂ a **všechny** jednotkové biny (0 rozdílů).
   - Vlastní DP pro C(n), n ≤ 20 000, dalo 0 neshod s tabulkou.
   - Sanity: C(299) = 19, C(897) = 21 (a C(1, 2, 6, 107) = 1, 2, 5, 16).
   - Svědci: w1 = wsum ve všech blocích, takže tvrzení „vždy j = 1“ platí.
5. **Přeceňování a štítky:** #1, #2, #4, #5, #13. H-0016 je jinak poctivé: (a) uvádí jako heuristický důsledek, ne jako důsledek (b). Outcome C je přiměřený, pokud se překážka zúží na jmenované metody (#5).
6. **Heuristika.**
   - Krok „bez poklesu δ(3^j n) = δ(n), tedy z klesá o s ≈ 0,32 za krok“ je správný. KO navíc zaručuje, že dlouhodobý drift je kladný (medián δ ≥ 0,06 log₃ n).
   - Závěr „hustota > 0“ plyne, pokud se φ a rozdělení z ustálí, a je jasně označený jako heuristika (README bod 5, H-0016).
   - Části „< 1“ a „≈ 1/2“ podložené nejsou (#3).
   - Model sám se s daty T0001 rozchází (#4).

## Co jsem spustil (CPU celkem ≈ 65 s)

```
cd <checkout of research/loop>
git show --stat d894ec6; git show --stat 91881a1; git show 91881a1 -- experiments/EXP-0021-*/README.md
git diff d894ec6 -- experiments/EXP-0021-*/score.py experiments/EXP-0021-*/stats.c   # prázdné
git diff 91881a1 -- experiments/EXP-0021-*/q1.py                                     # prázdné
cc -O2 -Wall -o $SCRATCH/stats experiments/EXP-0021-*/stats.c -lm
./stats <path>/cost.bin > stats_rerun.jsonl                           # 20,2 s user; cmp: IDENTICAL
python3 -I {score,q1,model}.py stats_rerun.jsonl                                       # cmp: IDENTICAL
sha256sum <path>/cost.bin                                             # 2,2 s
python3 -I red-team/check_jsonl.py stats.jsonl > red-team/check_jsonl.txt              # < 0,1 s
python3 -I red-team/indep_check.py cost.bin stats.jsonl > red-team/indep_check.txt     # 27,7 s user + 13,9 s sys
```

Srovnání s fází 1:
- Redukce autora odpovídají mým (b). Navíc mám d̄(U) ≤ (3/2)·d̄(U ∩ {3 ∤ n}), což autor nepotřebuje.
- Překážka je u autora typu (iii), tedy věta o metodách. Typ (ii), konzistentní modely, chybí.
- Z rizik (d) se potvrdila tři: artefakt diskrétnosti (středy binů, částečný blok 30), held-out jen interpolační a volba pásma z až po pohledu na data.
