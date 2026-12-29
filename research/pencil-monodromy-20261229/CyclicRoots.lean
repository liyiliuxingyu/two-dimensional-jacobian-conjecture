import Mathlib.Algebra.Group.Basic
import Mathlib.GroupTheory.Perm.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CyclicRoots

variable {Ω B Z : Type*}

-- A subgroup of the cyclic root permutation preserves the chosen root subset.
-- The generator itself need not do so.
theorem restricted (f : Ω → B) (j : B → Z) (inj : Function.Injective j)
    (g k : Ω → Ω) (u v : Z → Z)
    (liftg : ∀ x, j (f (g x))=u (j (f x)))
    (liftk : ∀ x, j (f (k x))=v (j (f x)))
    (comm : ∀ z, u (v z)=v (u z)) : ∀ x, f (g (k x))=f (k (g x)) := by
  intro x
  apply inj
  rw [liftg,liftk,liftk,liftg,comm]

theorem cyclic (τ : Equiv.Perm Z) (m n : ℤ) (z : Z) :
    (τ^m) ((τ^n) z)=(τ^n) ((τ^m) z) := by
  change ((τ^m)*(τ^n)) z=((τ^n)*(τ^m)) z
  rw [← zpow_add, ← zpow_add, add_comm m n]

theorem central (f : Ω → B) (j : B → Z) (inj : Function.Injective j)
    (δ : Equiv.Perm Ω) (d : Equiv.Perm B)
    (lift : ∀ x, f (δ x)=d (f x))
    (τ : Equiv.Perm Z) (H : Set (Equiv.Perm Ω)) (hd : δ ∈ H)
    (exp : ∀ h ∈ H, ∃ m : ℤ, ∀ x, j (f (h x))=(τ^m) (j (f x))) :
    ∀ h ∈ H, ∀ x, f (h (δ x))=d (f (h x)) := by
  intro h hh x
  obtain ⟨m,a⟩ := exp h hh
  obtain ⟨n,b⟩ := exp δ hd
  rw [← lift]
  exact restricted f j inj h δ (τ^m : Equiv.Perm Z) (τ^n : Equiv.Perm Z) a b (cyclic τ m n) x

theorem homogeneous_exponents (p q a b i j u v : ℤ)
    (bezout : q*a-p*b=1) (wt : p*i+q*j=p*u+q*v)
    (order : a*i+b*j=a*u+b*v) : i=u ∧ j=v := by
  have e1 := congrArg (fun z : ℤ => z*(i-u)) bezout
  have e2 := congrArg (fun z : ℤ => z*(j-v)) bezout
  change (q*a-p*b)*(i-u)=1*(i-u) at e1
  change (q*a-p*b)*(j-v)=1*(j-v) at e2
  have h : p*(i-u)+q*(j-v)=0 := by linarith
  have k : a*(i-u)+b*(j-v)=0 := by linarith
  constructor
  · linarith only [e1,congrArg (fun z : ℤ => b*z) h,congrArg (fun z : ℤ => q*z) k]
  · linarith only [e2,congrArg (fun z : ℤ => a*z) h,congrArg (fun z : ℤ => p*z) k]

theorem finite_roots (p q m : ℤ) (hp : 3≤p) (hq : 2≤q) (hm : 1≤m) :
    0 < p*q*m-((p+q)*m-1) := by
  have t : 0<p*q-p-q := by nlinarith
  nlinarith [mul_pos t (show 0<m by omega)]

#print axioms restricted
#print axioms cyclic
#print axioms central
#print axioms homogeneous_exponents
#print axioms finite_roots

end CyclicRoots
