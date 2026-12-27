import Std

/- Arithmetic checks for the prefix chain. The analytic comparison lemma and
   the existence of the integer data below are inputs, not formalized here. -/
namespace JCAudit

-- At a root of multiplicity j, beta = p/q and beta*j != 1.
theorem poleSign (p q j : Nat) (hj : 0 < j) (hbeta : q ≤ p)
    (hne : p * j ≠ q) : q < p * j := by
  have h : p ≤ p * j := by
    simpa using Nat.mul_le_mul_left p hj
  omega

-- d and D are successive distinct prefix denominators, a = D*(1+gamma).
theorem doubleStep (d D a : Nat) (hd : d ∣ D) (ha : 0 < a)
    (hs : d * a < D) : 2 * d ≤ D := by
  have h : d ≤ d * a := by
    simpa using Nat.mul_le_mul_left d ha
  obtain ⟨r, hr⟩ := hd
  have h2 : 2 ≤ r := by
    apply Nat.le_of_not_gt
    intro hlt
    have h1 : r ≤ 1 := by omega
    have hD : D ≤ d := by
      rw [hr]
      simpa using Nat.mul_le_mul_left d h1
    omega
  rw [hr, Nat.mul_comm 2]
  exact Nat.mul_le_mul_left d h2

theorem chainGrowth (D : Nat → Nat) (k : Nat)
    (step : ∀ i, i < k → D i ∣ D (i+1) ∧ ∃ a : Nat, 0 < a ∧ D i * a < D (i+1)) :
    2 ^ k * D 0 ≤ D k := by
  induction k with
  | zero => simp
  | succ k ih =>
    have prev := ih (fun i hi => step i (by omega))
    obtain ⟨hd,a,ha,hs⟩ := step k (by omega)
    rw [Nat.pow_succ, Nat.mul_comm _ 2, Nat.mul_assoc]
    exact Nat.le_trans (Nat.mul_le_mul_left 2 prev) (doubleStep _ _ _ hd ha hs)

theorem chainDegree (D : Nat → Nat) (k n : Nat)
    (step : ∀ i, i < k → D i ∣ D (i+1) ∧ ∃ a : Nat, 0 < a ∧ D i * a < D (i+1))
    (h : 3 * D k ≤ n) : 3 * (2 ^ k * D 0) ≤ n :=
  Nat.le_trans (Nat.mul_le_mul_left 3 (chainGrowth D k step)) h

#print axioms poleSign
#print axioms doubleStep
#print axioms chainGrowth
#print axioms chainDegree
end JCAudit
