import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Finset
namespace FibreContact
variable {g d D n m a A k P q w x y E H L Z C F : ℤ}

theorem branchComparison (s t ℓ η : ℤ)
    (hr : s-t=2*(d-D)-(d+Z+η-D))
    (hz : s=d-Z+q) (hl : t=ℓ+L) :
    ℓ=D+η+q-L := by linarith

theorem diagonal (h : A=a-m) :
    (a-1)*(m^2-A^2)=a*(m*(m-1)-A*(A-1)) := by
  rw [h]
  ring

theorem translate (δ : ℤ) (h : A=a-m) :
    a*(2*δ+a-1)-((a-1)*m^2+A^2)=a*(2*δ-(m-1)^2) := by
  rw [h]
  ring

theorem shiftConstant (h : P+k=n+2*g-2+H) :
    -n+2*P+C+k=P+2*g-2+H+C := by omega

theorem polynomialCase (r : ℤ) (h : P=n-r-k) :
    n*(n-1)-2*(n-1)*P=(n-1)*(2*k+2*r-n) := by
  rw [h]
  ring

theorem joint (P' : ℤ) :
    (n+m)*(n+m-1)-2*(n+m-1)*(P+P') =
    n*(n-1)-2*(n-1)*P+(m*(m-1)-2*(m-1)*P')+
    2*(n*m-m*P-n*P') := by ring

theorem monomial (b : ℤ) :
    a*a-2*a*(a-m)+(a-m)^2+(a-m)-1+
    (a-1)*(b-1)-m*(m-1)=(a-1)*b := by ring

theorem pairedLoss {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (loss : ι → ℤ) (c e : ι)
    (hc : c ∈ s) (he : e ∈ s) (hne : c ≠ e)
    (hp : ∀ i ∈ s, 0 ≤ loss i) (hs : loss c = loss e)
    (ht : ∑ i ∈ s, loss i = 2*(q-C)) : loss c ≤ q-C := by
  have hsub : ({c,e} : Finset ι) ⊆ s := by
    intro i hi
    simp at hi
    rcases hi with rfl | rfl
    · exact hc
    · exact he
  have hh := sum_le_sum_of_subset_of_nonneg hsub
    (fun i hi _ => hp i hi)
  rw [sum_pair hne,ht] at hh
  omega

theorem uniform (δ R : ℤ) (hl : L=2*δ+R+Z)
    (h : m+d=L) (he : d≤q-C) (hu : q≤δ) :
    δ+R+Z+C≤m := by omega

theorem supportBound {ι : Type*} (s : Finset ι) (loss : ι → ℤ)
    (t : ℤ) (h : ∀ i ∈ s, t≤loss i)
    (hu : ∑ i ∈ s, loss i ≤ 2*(q-C)) : (s.card:ℤ)*t≤2*(q-C) := by
  have hh := sum_le_sum h
  rw [sum_const,nsmul_eq_mul] at hh
  exact hh.trans hu

#print axioms branchComparison
#print axioms diagonal
#print axioms translate
#print axioms shiftConstant
#print axioms polynomialCase
#print axioms joint
#print axioms monomial
#print axioms pairedLoss
#print axioms uniform
#print axioms supportBound

end FibreContact
