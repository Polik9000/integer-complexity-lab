/-! Negative test: a statement substitution. This file imports only `Init`, declares
its own `F5Audit.TargetE` as `True` and proves it. The name and the shape
`audit_E : TargetE` agree with the real audit, axioms are clean, every checker
accepts it. Only the pinned fingerprint of `F5Audit.TargetE` can reject it. -/

namespace F5Audit

def TargetE : Prop := True

theorem audit_E : TargetE := trivial

end F5Audit
