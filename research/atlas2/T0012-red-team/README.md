# T0012 · Zápisy oponentů (červený tým)

Doplněno po recenzi T0012 (O1): podle CLAUDE.md §3.1 musí být zápisy oponentů v repozitáři. Oponenti jsou tři instance
téhož modelu jako autor, spuštěné v tomto sezení **v novém kontextu**. Jejich nezávislost je tedy jen nezávislost
kontextu, ne nezávislost modelu („independent-context AI check, same model“). Absolutní cesty jsou v souborech nahrazeny
relativními (`scratch/`, `f2-manuscript/`, `research-loop/`).

| oponent | úkol | soubory |
|---|---|---|
| A | odvodit Větu A a Důsledek B z rukopisu PR #30, teprve pak číst T0003 §0–2; hledat protipříklady k zeslabeným prahům | `A/phase1.md`, `A/phase2.md`, `A/fsearch.c` (hledání protipříkladů), `A/cdp.c` a `A/full.c` (tabulka C do 10⁷ a naivní kontrola), `A/analyze*.py`, `A/timeline.txt` |
| B | odvodit T0007 Lemma 1–3, počítání a T0008 Větu 1 s černou skříňkou, teprve pak číst T0007/T0008 | `B/phase1.md`, `B/phase2.md`, `B/table.py`, `B/fcheck*.py`, `B/timeline.txt` |
| C | projít Větu E′ krok za krokem proti §5–§7 rukopisu (bez slepé fáze) a vyčíslit prahy | `C/notes.txt`, `C/check.py`, `C/check2.py`, `C/digits.py`, `C/timeline.txt` |

**Doklad pořadí (z protokolu volání nástrojů, `*/timeline.txt`, časy UTC).** Protokol je výpis z transkriptu sezení,
jeden řádek na volání nástroje.
- A: zadání 22:45:34, `phase1.md` zapsán 22:51:27 po třech voláních (čtení rukopisu, výpočet konstant), README T0003
  poprvé otevřen 22:58:31, `phase2.md` 23:00:45.
- B: `phase1.md` zapsán 22:55:41 po 17 voláních (rukopis, vlastní tabulka C do 3·10⁷). Texty T0007/T0008 poprvé čteny
  22:55:44 a 22:57:00, `phase2.md` 23:01:57.
- Před zápisem fáze 1 nečetl A ani B nic z `research-loop/` ani z řídicího repozitáře. Žádný z oponentů nečetl recenze
  (`reviews/`) ani řídicí repozitář. U fáze 2 nelze z protokolu doložit, že oponent přeskočil sekci „Oponentura“, protože
  README četl jako celý soubor.
- C neměl slepou fázi. Jeho úkol byl kontrola explicitních konstant a README T0003 četl hned na začátku.

**Velké výstupy (necommitují se):**

| soubor | velikost | SHA-256 | regenerace |
|---|---:|---|---|
| A: `C1e7.bin` (tabulka C do 10⁷) | 10 000 001 B | `72e619f8606a3ed14aecf6a6bbfaee36dcbcbc19760bde2745217ecf0ce081b3` | `A/cdp.c` |
| A: `mis.txt` (neshody vzorce) | 473 136 682 B | `3335f7342c9c922038e7af3332a94b7664545a466193b2158642a5361b8e8441` | `A/fsearch.c` |
| B: `C3e7.npy` (tabulka C do 3·10⁷) | 60 000 130 B | `52dbf30f334feea80b793e1e3fb6f685b75a25c59a457e30ecb98749876032b8` | `B/table.py` |

Verdikty a opravy: `…/loop/results/T0012.md` a sekce „Nezávislá kontrola v T0012“ v
`research/atlas2/T0003-witness-size/README.md`.
