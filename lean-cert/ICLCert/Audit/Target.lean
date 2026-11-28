import IntegerComplexity.Basic

/-!
# Pinned target statements (EXP-0006 audit)

This module imports **only** `IntegerComplexity.Basic` (and `Init`), so no generated or untrusted module can change how
the numerals or names below elaborate (the adversarial review showed that a high-priority `OfNat Nat 127` instance in an
imported generated module turns the textually identical statement `LowerBound (2 ^ 61 - 1) 127` into `‖N‖ ≥ 1`).
Numbers are written in plain decimal. Audit modules state `theorem … : Target… := <pilot theorem>`; the kernel then
compares the two statements by meaning. Keep this file tiny and hash-pinned.
-/

namespace ICLCert.Audit

/-- `‖2^20 − 1‖ ≥ 42`. -/
def TargetK20 : Prop := IntegerComplexity.LowerBound 1048575 42
/-- `‖2^30 − 1‖ ≥ 63`. -/
def TargetK30 : Prop := IntegerComplexity.LowerBound 1073741823 63
/-- `‖2^40 − 1‖ ≥ 82`. -/
def TargetK40 : Prop := IntegerComplexity.LowerBound 1099511627775 82
/-- The headline: `‖2^61 − 1‖ ≥ 127`, i.e. `‖2^61 − 1‖ > 126`. -/
def TargetM61 : Prop := IntegerComplexity.LowerBound 2305843009213693951 127

end ICLCert.Audit
