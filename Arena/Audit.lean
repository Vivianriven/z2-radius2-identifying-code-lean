import Arena.Spec
import Arena.Proof

/-!
# Arena.Audit (Verifier-Generated Type & Axiom Binding Module)
During gate verification, this file is generated dynamically by the verifier to:
1. Enforce in the Lean kernel that the candidate theorem has exact type `Arena.Spec.Target`.
2. Emit `#check` and `#print axioms` from the Lean kernel.
-/

namespace Arena.Audit

theorem _arena_target_0 : Arena.Spec.Target := Arena.Proof.main_solution

#check @Arena.Proof.main_solution
#print axioms _arena_target_0
#print axioms Arena.Proof.main_solution

end Arena.Audit
