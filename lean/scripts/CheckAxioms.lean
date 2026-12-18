import IntegerComplexity
-- Run: lake env lean scripts/CheckAxioms.lean
-- Expected: no `sorryAx`, and no axioms beyond Lean's standard ones (or none at all).
#print axioms IntegerComplexity.Certificates.M61.upperBound_c_m61_ub127_icl_peel
#print axioms IntegerComplexity.Certificates.M61.upperBound_c_m61_ub127_board_pr4
#print axioms IntegerComplexity.upperBound_self
-- EXP-0004 proof of concept (expected: at most [propext, Quot.sound])
#print axioms IntegerComplexity.Expr.selfridge
#print axioms IntegerComplexity.lowerBound_of_cube
#print axioms IntegerComplexity.theoremC
#print axioms IntegerComplexity.checkAll_sound
#print axioms IntegerComplexity.lowerBound_of_check
#print axioms IntegerComplexity.PoC.M10.exact
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m67_ub140
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m68_ub141
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_m69_ub144
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_p_ub58
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_q_ub84
example : IntegerComplexity.LowerBound (2^67 - 1) 130 := IntegerComplexity.M67Short.lower
example : IntegerComplexity.LowerBound (2^67 - 2) 129 := IntegerComplexity.M67Short.predecessor
#print axioms IntegerComplexity.M67Short.lower
#print axioms IntegerComplexity.M67Short.predecessor
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f64_ub129
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f65_ub132
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f66_ub134
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f67_ub137
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f68_ub138
#print axioms IntegerComplexity.Certificates.Exp0009.upperBound_c_exp0009_f69_ub141
