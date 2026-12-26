# Závislosti a dopad poruch

Vstup `ec0eee3bde8c74fedc80d0083dd1f6bcdc47b1b4`. Přesná umístění výroků jsou v [CLAIMS](CLAIMS.md). Šipka označuje vstup důkazu ve směru k závěru. Čárkované hrany vyžadují nedokázaný předpoklad.

## Délka stabilizace

```mermaid
flowchart TD
  A["Kvalitativní afinní věta a separace"] --> B["Stabilní semínka a mez rozkladů"]
  B --> C["T0049 Lemma P pro všechny podsoučiny"]
  C --> D["Lemma F pro všechny cesty"]
  E["Rozestup a součtová identita"] --> F["Věta Z o zarovnání"]
  F --> G["Cifry po skupinách a poslední krok"]
  G --> H["Opravená N*"]
  H --> I["Věta R o sloupcích"]
  D --> I
  A --> I
  I --> J["K alespoň 3 na r při D do 3r+3"]
  B --> K["Kvadratická a kubická rodina v Leanu"]
  L["Altmanovo pokrytí a velikost koeficientů"] --> M["Valuace vůdce nebo W a terminální faktory"]
  M --> N["Horní mez K v D"]
  N --> O["Oboustranné exponenciální meze"]
  J --> O
```

* R-0399 používá kvalitativní eventualitu pro konečně mnoho parametrů po jejich volbě. Nepotřebuje ostrý číselný práh R-0308, R-0358, KO, tabulku, hypotézu o prvočíslech ani H-0010. Ani R-0376 se v této logice nepoužívá jako indukční krok.
* Vynechání konečného kroku poruší doslovnou R-0398. V T0049 HLAVY.md 125–138 je tento krok zahrnut. **Při opravě definice se žádný parametr věty R nemění.** Selhání samotné věty Z by naopak v tomto důkazu odstranilo přechod k obecnému počtu faktorů i důsledek o vyloučení všech polynomů. R-0372–0377 a R-0393 by přežily. Vyvrácená kroková podmínka P z T0049 README 204–217 není Lemma P z HLAVY.
* R-0356 a R-0381 dávají horní odhad nezávislý na výběru semínek. Alternativa v PROOF-CHECK přes Altmanovo lemma 6.1 obchází rozklad na terminální faktory. R-0382 naopak vyžaduje jejich strukturu a T0047. Teprve složením R-0382 a R-0399 padá polynomiální horní odhad pro záporné sdílení.
* Kdyby odpadla horní mez, závěr o neexistenci žádného univerzálního polynomu by z rozpočtu R-0399 stále plynul. Ztratili bychom odtud odvozenou divergenci skutečného defektu. T0057 ji ověřuje samostatně pro dvě menší rodiny.

## Počty a hustoty

```mermaid
flowchart TD
  A["R-0308 afinní práh"] --> B["R-0317 a R-0350"]
  C["Kvalitativní stabilita a rezerva"] --> D["R-0352 dlouhé intervaly"]
  D --> E["R-0355 aritmetické posloupnosti"]
  F["R-0356 věta W"] --> G["R-0358 lepší práh"]
  G --> H["Doplnění auditu s 1/ln 2"]
  I["R-0394 cena přičítání"] --> H
  J["Dichotomie hlav"] --> H
  I --> K["R-0396 pro dvě pozice"]
  L["R-0395 stabilita pro dvě pozice"] --> K
  F --> K
  M["H-0015 nebo dost početná podrodina"] -.-> N["R-0346 mocninná mez"]
  O["Q_lin na prvočíslech"] -.-> P["R-0387 mocninná mez"]
  J --> P
```

* R-0331 a R-0351 používají vlastní celočíselné odhady. Nenásledují z vadné R-0359 a její vada je nezasahuje. R-0364 a R-0389 lze použít s filtrem správné domény. Opravená implikace nevytváří svědka svého předpokladu.
* T0036 chybně omezuje exponent mimo případ (i). R-0361 používá později delší mezeru. T0041 a T0047 dokazují vlastní strukturální věty. R-0369, R-0378, T0056 i dolní mez pro K nevyžadují vadné krátké okno.
* R-0329/0333 vyvracejí rovnoměrný lineární nástup na neomezené rodině. R-0339 vylučuje konkrétní konstanty ve speciální rodině. R-0347 a R-0397 vyvracejí dva jednotlivé prahy, nikoli libovolnou lineární volbu. Pro R-0346 stačí dolní cena v jediném bodě, důsledek o Δ není vstupem.
* R-0401 kontroluje sjednocení pro omezený počet posunů. R-0402 popisuje konečné četnosti. Ani R-0355, ani R-0401/0402 nerozhodují H-0016. Pro stabilní i nestabilní čísla platí horní Banachova hustota 1 a dolní 0. Takto mohou vypadat i množiny s nulovou přirozenou hustotou.

## Defekt a konečné výpočty

| Vstup | Závislé závěry | Co zůstane při selhání |
|---|---|---|
| AZ klasifikace a Altman 4.10 | W, obecná horní mez K v této síle, pokrytí vůdců pro stabilní ceny i ostré konstanty | Kvalitativní afinní věta v Leanu, dolní K a intervaly. Obě vlastní pokrytí sdílejí literární větu. |
| Stewart nebo Bugeaud–Kaneko a W | R-0357 s vedoucím koeficientem 1 | Kvalitativní R-0349 přes ESS a slabší efektivní koeficient přes původní digitální mez. |
| KO | Převod na exponent podle n, skoro všude v R-0343, výjimečné množiny v R-0401 | Odhady v defektu, všechny dolní konstrukce, konečná data. |
| Pravidla T0015/T0020 | Původní certifikáty R-0332 až R-0345, vstup T0056 | Nové pokrytí je nepoužívá. Přetrvávají nezávislé důkazy přes tails, valuation a extra. T0056 sdílí expsolve. |
| Symbolické vylučování řešení v T0056 | R-0395/0396 | R-0394, vlastní AllHeads, dlouhé úseky a počítání přes dichotomii používají jen cenu cesty. |
| Tabulka R-0303 | Prefixy a minimální výskyty, konkrétní malé ceny, testy EXP | Bez doložených konců z tabulky zůstávají jen prefixy a jednostranné nerovnosti. Pro c₄ a c₅ jsou z tabulky třeba jen malé konstanty. |
| Horní výraz pro N₄ a úplná horní mez R-0404 | R-0405 | Bez druhé části zůstane jen C(N₄)≤122. R-0406 používá jen horní výrazy a oddělené bloky. |
| Příznak stability T0052 | Slovní interpretace R-0386 | Počet kandidátů a absence pozorovaného porušení v omezeném režimu. Čísla do obecné věty o K nevstupují. |
