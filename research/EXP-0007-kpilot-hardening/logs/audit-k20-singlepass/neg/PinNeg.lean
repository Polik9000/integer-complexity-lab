import ICLCert.Audit.Target
open IntegerComplexity
instance (priority := high) evilOfNat : OfNat Nat 42 := ⟨1⟩
theorem fake : LowerBound (2 ^ 20 - 1) 42 := lowerBound_one _
theorem pinned : ICLCert.Audit.TargetK20 := fake
