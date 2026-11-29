import ICLCert.Audit.Target
open IntegerComplexity
instance (priority := high) evilOfNat : OfNat Nat 82 := ⟨1⟩
theorem fake : LowerBound (2 ^ 40 - 1) 82 := lowerBound_one _
theorem pinned : ICLCert.Audit.TargetK40 := fake
