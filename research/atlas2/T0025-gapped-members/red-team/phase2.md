# Phase 2 (after reading T0025 README §1-4 and RESULTS R-0346 in ~/wt/loop)
- Lemma 1 = my (1): correct. Věta 2 proof matches my phase-1 reconstruction; correct.
- Size display "(1+c0)(Gm+3)+c1(θm+1)+3": true (ℓ<=3+G(m-1) gives slack (1+c0)G >= c0-1); c* = 3c0+c1+6 works.
- README (L1*) has 3<=ℓ_1<...<ℓ_r=ℓ, so r=1 needs ℓ>=3: OK (prompt's phrasing loses this).
- Distinctness gap as in phase 1 (k depends on ℓ).
- ERROR: "Srovnání": "(L1*) plyne z (L1) a (L2_G)" false as stated: (L2_G) covers only ℓ >= c1(2r+5)+c0(ℓ_{r-1}+2);
  Věta 2 uses top gap G. H-0012 violations have top gap 2..5 = exactly the new members. Thresholds differ too.
  Universal (L1) is refuted (T0016) anyway.
- RESULTS row says "one k >= threshold" vs README "every k >= threshold"; existential reading breaks N<=X.
- "nepotřebuje stabilitu a": L1* entails C(a)-C_*(a) <= r-1 (Horner), i.e. stability for r=1.
- Implicit c1>=0 (for k>ℓ), G integer.
