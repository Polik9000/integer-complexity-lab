# Vypořádání interních oponentur rukopisu H (revize 2 a 3)

**Oponentura 1:** „Závěrečná oponentura rukopisu H v PR #20“, interní posudek pomocí ChatGPT ze
20. 12. 2026, ke commitu `84f51d136e502f2efa60099ff1bc3a503fc63273`. Vypořádána v revizi 2
(oddíly 1–6).

**Oponentura 2:** „PR #20, revize 2 — kontrola vypořádání oponentury“, interní posudek pomocí
ChatGPT ze 20. 12. 2026, ke commitu `0f276e0eabd538b04821437118bcf3e26bb43d51`. Vypořádána
v revizi 3 (oddíl 7).

Samotné posudky ani jejich přílohy nejsou v repozitáři. Čísla oddílů v tabulkách odkazují na
příslušný posudek. Otevřené body jsou v oddílu 8.

**Souhrn.** Ani jeden oponent nenašel mezeru, která by vyžadovala oslabit hlavní výrok nebo
změnit důkazovou cestu. Věta 1.1, důsledky 1.2–1.3 i koeficient 166/125 zůstávají beze změny.
Všechny odůvodněné připomínky k formulacím, citacím, historii AI, skriptům a dokumentaci jsou
zapracované.

## 1 · Historie výzkumu a využití AI (posudek §1)

| Připomínka | Řešení |
|---|---|
| AI-USE připisoval hlavní výzkum Claudovi; článek a dossier omezovaly ChatGPT na kontrolu/plánování | Přepsáno: A, B, D, E, F, G proběhly v ChatGPT s Astrou (podle vedoucího projektu), H v Claude Code s Claude Opus 5.5. Článek §1.6, `AI-USE.md`, dossier §4, README, průvodce. |
| V tabulce chyběla B; splývaly výzkum, kontrola a psaní | Tabulka v `AI-USE.md` má všechny etapy včetně B a sloupec „druh práce“. |
| D1 a D2 jsou dvě fáze jedné konverzace | Uvedeno v článku §1.6, AI-USE a dossieru. |
| Nadsazený počet kontrol D1 (D2 a E neauditovaly D1 při 166/125) | Všude opraveno: cestu s cykly přímo auditovala jen F, H ji přepsala; D2 a E kontrolovaly společné části s A. |
| Hranici 883 připsat D2 se zpětnou kontrolou E | Opraveno v AI-USE a dossieru. |
| Nevymýšlet verze modelů; neuvádět předčasné potvrzení kontroly autorem ani zástupné DOI | Verze modelů ChatGPT výslovně „nezaznamenány“. Návrh prohlášení v AI-USE neobsahuje větu o kontrole autorem ani DOI; je u něj podmínka, kdy ji lze doplnit. |
| Evidovat novou oponenturu jako další kontrolu v ChatGPT | Řádek „Internal review of rev. 1“ v AI-USE a dossieru; zmínka v článku §1.6. |

## 2 · Matematika (posudek §2, §5)

| Místo | Připomínka | Řešení |
|---|---|---|
| Abstrakt, úvod | Balodisova konstrukce pro $k\ge2$; vzácnost rovnosti omezit na $h/n\ge41/125$ už při prvním výskytu | Opraveno; abstrakt i úvod mluví o $\max(\eta,41/125)\le h/n\le1-\eta$. |
| Úvod | Rekurze pro $N\ge2$, prázdné minimum $=+\infty$; logaritmická horní mez jen pro $N>1$ | Opraveno. |
| Úvod | Pro $h/n<41/125$ věta o rovnosti nic neříká (příklad $h/n=1/4$) | Přidána poznámka s tímto příkladem. |
| Novost (i) | „$c\log_2$“ bez argumentu; Lemma 4.1 je o kroku po započtení potenciálu | Přeformulováno: „nejvýš $c\log_2p-1/2000$ pro dělené $p$ po započtení změny potenciálu“; $w_D/\log_2D<c$ až pro pevný blok. |
| Novost (ii) | Netvrdit obecnou větu o převodu | Doplněno „do not formulate a general transfer theorem“ a poznámka, že by stačil i dřívější blok pod 4/3. |
| Lemma 4.1 | Vypsat celočíselný test; stačí jedno přípustné $p$ | Vypsán test i pravé strany 2656000, 6314490, 15417602, 26097171; počty 15 290 / 4 639 / 231; příklad $s=1590$ ($-538/10^6$). Vše přepočítává `verify_drift.py` a hlídá test. |
| Teleskopie | Jde o průměr, ne záruku pro každý exponent | Doplněno. |
| §5, ř. 375–380 | Nejednoznačný záznam: stavy $X_i$ jen pro $0\le i\le T_0$; protipříklad pro stavy během spláchnutí | Opraveno: záznam $(X_0;J_1,\dots,J_{T_0})$, zbytky spláchnutí určuje $X_{T_0}$, stavy během spláchnutí se nepoužívají. |
| §5 | Počty $C_{\nu,p}$ místo $X_{\nu,p}$; součin spláchnutí výslovně | Opraveno. |
| §5 | Délka intervalu závisí na historii, zákon dalšího záznamu ne; počty uvnitř cyklu závislé; Čebyšev na pět součtů zvlášť | Doplněno do textu. |
| §5 | Pořadí $\psi(Z_0)$ fixovat pro každé $Z_0$ bez podmiňování; $1/600066$ | Doplněno. |
| Poznámka 5.3 | Definovat $\pi_p$, $u$ nebo odkázat na F | Definováno ($\xi=7^{-15}$, $\pi_p$, $u$, $t$, kvóty) a odkázáno na F §3. |
| §6 | $Z=0$; rampa na nižší straně skoku; okna disjunktní, vyšší bity sdílené; součin od nejmenšího indexu; $w$ i záporné | Vše doplněno. |
| Konstanty | „Neefektivní“ je nepřesné | Všude „konstanty nevyčíslujeme, práh je prakticky nepoužitelný“; „$10^{29}$ prvočinitelů počítáno s násobností“. |
| Dossier Q3 | Není důvod oslabovat kvantifikátor „pro všechna $n$“ | Otázka vypuštěna; výrok pro všechna $n$ ponechán. |

## 3 · Literatura a originalita (posudek §4)

| Položka | Řešení |
|---|---|
| Iraids a kol.: tištěná Věta 8 a Důsledek 2, pro $k>1$ | Citováno takto; kroky pro 2 a 3 formulovány jako přímé důsledky. |
| Steinerberger: vlastní rozklad, přirozená hustota jen jako očekávané zesílení | Opraveno. |
| Shriver, Amano Thm 9: logaritmická hustota; Shriver v2 z 11. 1. 2017, první verze 2015 | Opraveno v textu i `refs.bib`. |
| Amano: Thm 3 omezená funkce, Thm 4 obecná; přecenění 1,47149… a 1,45848…; strany 29:1–29:16 | Opraveno; uvedeno, že obří součty nebyly znovu generovány. |
| Arias de Reyna–van de Lune jako `@misc` | Opraveno. |
| GMR jen rovnoměrné cifry; Hochman v Israel J. Math. 251 (2022) | Opraveno (ročník, strany a DOI ověřeny v Crossref). |
| de la Bretèche–Stoll–Tenenbaum: sv. 69, č. 6, s. 2507–2518, DOI; jen produktový zákon | Opraveno (ověřeno v Crossref); poznámka omezena na produktový zákon s vysvětlením, proč přesná váha potřebuje víc. |
| Mauduit–Sárközy: liché moduly $m<\exp(c_6\sqrt{\min(h,\nu-h)})$ | Opraveno. |
| Zelinsky $(41/\ln55296)\ln N$ pro $N>1$; Konyagin–Oganesyan ≈ 3,236 | Opraveno, Konyagin–Oganesyan doplněn (arXiv:2603.20876v2; autoři a název ověřeny v arXiv API). |
| Mahler–Popken: nizozemský název | Opraveno. |
| Tvrzení o tenkých vrstvách | Opraveno: tenké jsou vrstvy s hustotou oddělenou od 1/2; i největší má podíl $\sim\sqrt{2/(\pi n)}\to0$; příklad lichosti $(h-1)/(n-1)$. |
| Poznámka o váze 1 | Odkaz na Iraids Tab. 3 ($j\le5$), R-0203 ($j=6$), H-0003. |
| Tři necitované položky | Čerņenoks 2014 a Altman 2018 odstraněny; Altman–Zelinsky 2012 je teď citován (Selfridge), doplněno DOI. |
| Hyperref varování, přetečení řádku u odkazu | Odstraněno (`\texorpdfstring`, `xurl`, `\path`). Sestavení je bez varování LaTeXu. |

## 4 · Výpočty a reprodukce (posudek §3)

| Připomínka | Řešení |
|---|---|
| `trees.py`: `assert` mizí pod `-O`; posledních 20 kontrol triviálních | Všechny kontroly explicitní (`CheckFailed`), běží i pod `python3 -O`. Triviální kontrola nahrazena přímým porovnáním běhů dělení na $u$ a $Dq+u$ pro všechna pořadí činitelů $D\in\{12,30,84,630\}$ a všechna $u<D$ (195 120 porovnání). Test ověřuje, že skript neobsahuje `assert`. |
| `budget()` neověřoval $6(b+1)<10^6$ a $c>10^{-6}$; komentář „Lemma 5.3“ | Doplněno ($1/(6(b+1))=1/600066$), komentář opraven na Lemma 5.2. |
| Referenční počty a rezervu kontrolovat zvlášť | `verify_drift.py` vypisuje pravé strany, počty přípustných prvočísel a příklad $s=1590$; test je porovnává s textem. |
| Návod špatně vysvětloval rozdíl počtů F a H | Opraveno v `code/README.md`, příloze článku a průvodci: H hlásí nejmenší přípustné prvočíslo, F minimalizuje zaokrouhlené skóre a kontroluje silnější podmínku; liší se ve 400 stavech (např. $s=10$: H 2, F 5); shoda otisku se týká jen $v$. Přepočteno skriptem. |
| Návod vedl na `main` bez rukopisu | Příkazy s `git fetch origin refs/pull/20/head` a konkrétní revizí (README „Revision“; finální SHA v popisu PR). |
| Odlišit skripty se standardní knihovnou od pytestu a TeXu; F je mimo `code/` | Odlišeno v `code/README.md`. |

Oponentův vlastní přepočet (stejné počty, otisk, pravé strany, rezerva 38 ve stavu 1590) souhlasí
s výstupem `verify_drift.py`. Oponentovu přílohu (`check_h.py` aj.) jsme nespouštěli, není
v repozitáři.

## 5 · Průvodce a dossier (posudek §6)

| Připomínka | Řešení |
|---|---|
| §0/§10: chybí $\lfloor\log_2k\rfloor$; konstantní je mez přebytku; příklad 5 a 6; podmínka $41/125\le h/n\le1-\eta$ | Opraveno; minutový výklad převzal kontrolní formulaci oponenta (vrstva $S(3r,r)$). |
| §§1–3: optimalita $(1+1)^k$ otevřená; $a_p+r$ je přírůstek přebytku; příklad 7 vs. 3 | Opraveno (2/log₂3 ≈ 1,262 vs. 4/log₂7 ≈ 1,425). |
| „rozptyl“ → „rozpětí“; závěr o vadném ověřovači omezit na chybějící podmínku; skrytý podíl na intervalu závislém na historii | Opraveno. |
| §6: sdílené vyšší bity; malý je průměr podmíněných mezí; proč od nejmenšího indexu | Doplněno. |
| §9: nestejnoměrnost, optimalizace nevyřešena, rezerva $\tau<c$ | Doplněno. |
| Soukromé poznámky o korespondenci (ř. 8–11, §12, CHECKLIST Stage 2) | Odstraněny z průvodce, CHECKLISTu i dossieru. Jména možných recenzentů nejsou ve veřejných souborech. |
| Dossier: odsunout otázku na časopis; přidat dvě konkrétní otázky; ponechat otázku priority | Hotovo (DOSSIER §3, otázky 1–4). |

## 6 · Integrace (posudek §7) a časopisy (§8)

| Připomínka | Řešení |
|---|---|
| Opravu A neodkládat na poslední PR | `INTEGRATION-PLAN.md`: krok 0 = `git cherry-pick -x c7d64ecf…` na větev #14 před jejím sloučením. Nanečisto vyzkoušeno v dočasném pracovním stromu: aplikuje se čistě, 4/4 testy projdou. **Nic nebylo pushnuto ani sloučeno.** |
| Retarget #14–18 na `main` po #13, #19 po E; znovu nepatchovat; slučovací commity | Uvedeno. |
| Varianta B: nejisté, jak GitHub označí PR | Uvedeno jako netestované a nedoporučené. |
| CDM nepřijímá příspěvky | Ověřeno 20. 12. 2026 a opraveno v `JOURNALS.md`. |
| JIS: 2027 je jen naděje | Ověřeno a opraveno. |
| BLMS: metodika v úvodu nebo hned za ním, už při podání | Článek má §1.6 „Methodology and use of AI“ v úvodu; JOURNALS.md to uvádí. |

## 7 · Revize 3: kontrola vypořádání (oponentura 2)

| Místo | Připomínka | Řešení |
|---|---|---|
| Úvod §1.4 (i) | Záporný drift je **podmíněný průměr** přes následníky, ne mez pro každý přechod (protipříklad $s=1590$: přechody $-0{,}184786$ a $+0{,}183710$) | Přeformulováno na „conditional expected cost … given the current state; a single transition may cost more“. V důkazu Lemmatu 4.1 a v průvodci doplněny oba přechody. |
| Úvod §1.4 (iii) | Mluvit o vzácnosti **rovnosti**; mez sama platí pro všechna $k\ge2$ | Opraveno, včetně rozsahu vrstev. |
| Úvod §1.1 | „density one“ znovu slučuje Steinerbergera, Shrivera a Amana | Rozděleno: Zelinsky a Konyagin–Oganesyan pro všechna $N>1$; Steinerberger jako předchůdce algoritmu; Shriver a Amano Thm 9 s logaritmickou hustotou. |
| §7 | Největší vrstva pro obě parity $\binom{n-1}{\lfloor(n-1)/2\rfloor}/2^{n-1}$ | Opraveno, s příkladem $6/16$ pro $n=5$. |
| Novost | Dřívější blok by dal kvalitativní důsledek, ne automaticky výsledek s 166/125 | Doplněno v textu i dossieru (§5 označen „candidate contribution“). |
| Poznámka 5.3 | Definovat $Q$ před $Q^{15}$; faktor $m$ v $D$ | Doplněno. |
| Poznámka 6.2 | Neexistenci publikovaného odvození změkčit na výsledek rešerše; k jedné míří pravděpodobnost dobré události | Opraveno. |
| §7 Amano | Výslovně Thm 3 (omezená funkce $f$) vs. Thm 4 (složitost) | Doplněno. |
| §7 Zelinsky, K–O | Po odečtení $2k$ zbývá mez řádu $k$, Balodisova je řádu $\log k$ | Přeformulováno. |
| Bibliografie | Altman–Zelinsky 2012: Integers 12(6), 1093–1125 | Doplněno (strany ověřeny v OpenAlex, DOI v Crossref). BibTeX je nyní bez varování. |
| Dodatek | „Oba programy kontrolují všechny konstanty §5“ je nepřesné | Zúženo: oba kontrolují konstanty cyklů, kvóty poznámky 5.3 jen F; uvedeno, kde leží F a testy. |
| `code/README.md`, `verify_drift.py` | Obrácená nerovnost $1/600066<10^{-6}$ v textu | Opraveno na $>10^{-6}$ (test $6(b+1)<10^6$ byl správně). |
| Test článku | Neověřoval počty nejmenšího přípustného prvočísla ani globální minimum rezervy; stromy pod `-O` jen nepřímo | Test nově porovnává `{2: 15841, 3: 2659, 5: 1217, 7: 443}`, `["38", 1590, 2]`, min/max $v$ a spouští `trees.py` jako samostatný proces pod `python3 -I -O`. |
| Návod, dossier | Zástupný text `<recorded revision>` nejde zkopírovat | Nahrazeno `git checkout --detach FETCH_HEAD` + `git rev-parse HEAD`; konkrétní zmrazené SHA je v README a v popisu PR. |
| Odkazy na metodiku | Metodika je §1.6, ne §1.7 | Opraveno v JOURNALS, této odpovědi, komentáři v `main.tex` a popisu PR. |
| AI-USE | Neurčitý odkaz „item B“; role vedoucího připsat jeho sdělení | Opraveno („podle vedoucího projektu; Git to nezaznamenává“). Doplněny řádky pro oponenturu 2 a revizi 3. |
| Dossier Q3 | Vyšší bity sdílejí proměnné $W_i$, ne okna | Opraveno. |
| Dossier, plán integrace | Hranice 883 patří D2, B dokládá $r\ge1000$ | Opraveno. |
| Průvodce §0, §9, §10 | Lineární úsporu omezit na vrstvy; mez $(c-\tau)n-(2D+4)$; 1,328 je horní mez; stejnoměrnost u krajních hustot | Opraveno. |
| CHECKLIST Stage 2 | Výslovně požadovat kontrolu celého §6 včetně stejnoměrnosti v parametru a návaznosti na §3 | Doplněno. |
| Plán integrace | Dostupnost commitu opravy, spustit 4 regrese před pushem, bezkonfliktnost nezaručena, kontrola rozsahu po retargetu, PDF v závěrečné kontrole, štítek `PROVEN` sladit s README | Vše doplněno; doporučení štítku nyní odpovídá README (ne `PROVEN` před lidskou kontrolou). |

Kontrolní čísla oponentury 2 (pravé strany, počty 0/15 290/4 639/231/0, volby H i F, rezerva
38 při $(1590,2)$, 400 odlišných voleb, otisk, meze §5, 197 956 kontrol stromů) souhlasí s našimi
běhy.

## 8 · Co zůstává otevřené

1. **Žádná lidská matematická recenze.** Všechny kontroly (včetně obou oponentur) provedla AI.
   Nejdůležitější k lidské kontrole jsou §5 (nezávislost cyklů) a §6 (sdílené vyšší bity).
2. **Priorita** je `UNVERIFIED`: rešerše nebyla systematická (MathSciNet, zbMATH).
3. **Bibliografie:** čísla vět uvnitř citovaných prací musí ověřit člověk; přímá pasáž u Guye
   o Selfridgeovi neověřena;
   Konyagin–Oganesyan je zatím jen preprint (jména a název ověřeny v arXiv API); přecenění
   Amanových bází 1,47149… a 1,45848… spočítali oba oponenti z publikovaných čitatelů, obří
   součty nikdo znovu negeneroval.
4. **Verze modelů** pro etapy v ChatGPT nejsou zaznamenány; BLMS chce název a číslo modelu.
5. **Autorský text:** pro INTEGERS musí text napsat autor sám; pro jakékoli podání musí lidský
   autor ověřit důkazy, odkazy a výpočty.
6. **Archivace kódu** s trvalým identifikátorem (vydání + Zenodo) až po rozhodnutí vedoucího.
7. Konstanty $C_\eta,\gamma_\eta$ nejsou vyčísleny; žádná formalizace v Leanu.
