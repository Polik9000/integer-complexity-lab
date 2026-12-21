/-! Negative test: a fact proved by `native_decide`, i.e. by trusting compiled code
instead of the kernel. The harness must reject it (`Lean.ofReduceBool`). -/

theorem F5Neg.bad : 2 ^ 61 - 1 = 2305843009213693951 := by native_decide
