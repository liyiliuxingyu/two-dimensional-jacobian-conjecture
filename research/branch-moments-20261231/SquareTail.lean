import Mathlib.RingTheory.PowerSeries.Trunc
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

open PowerSeries
namespace SquareTail
variable {K : Type*} [Field K]

theorem gap (u : K⟦X⟧) (j : ℕ) (hz : ∀ k, j<k → k≤2*j → coeff k u=0) :
    trunc (2*j+1) u=trunc (j+1) u := by
  ext i
  rw [coeff_trunc,coeff_trunc]
  split_ifs with h₁ h₂ h₃
  · rfl
  · exact hz i (by omega) (by omega)
  · omega
  · rfl

theorem squarePart (u : K⟦X⟧) (j : ℕ)
    (hz : ∀ k, j<k → k≤2*j → coeff k u=0) :
    trunc (2*j+1) (u^2)=(trunc (j+1) u)^2 := by
  let n := 2*j+1
  have ht : (trunc n u).natDegree≤j := by
    dsimp [n]
    rw [gap u j hz]
    exact Nat.le_of_lt_succ (natDegree_trunc_lt u j)
  have hs : ((trunc n u)^2).natDegree<n := by
    rw [Polynomial.natDegree_pow]
    dsimp [n] at *
    omega
  calc
    trunc (2*j+1) (u^2)=trunc n ((↑((trunc n u)^2)):K⟦X⟧) := by
      rw [Polynomial.coe_pow,pow_two,pow_two,trunc_trunc_mul,trunc_mul_trunc]
    _ = (trunc n u)^2 := trunc_coe_eq_self hs
    _ = (trunc (j+1) u)^2 := by rw [show trunc n u=trunc (j+1) u from gap u j hz]

theorem nonzeroTail (u : K⟦X⟧) (f : Polynomial K) (j : ℕ)
    (hf : f.natDegree+1=2*j) (hs : u^2=↑f) :
    ∃ k : ℕ, j<k ∧ k≤2*j ∧ coeff k u≠0 := by
  by_contra! h
  have e := squarePart u j h
  rw [hs,trunc_coe_eq_self (by omega : f.natDegree<2*j+1)] at e
  have he := congrArg Polynomial.natDegree e
  rw [Polynomial.natDegree_pow] at he
  omega

theorem ordinary (j z d : ℤ) (hj : j≥4) (hl : z-j≤d)
    (hu : d≤2*z) (ht : 2*z<j+z) :
    4*(j+z-(5*j-2)/2)-8*z-2 < -4*(j+z)-2 ∧
    -4*(j+z)-2≤4*d-8*z-2 ∧ 4*d-8*z-2<0 ∧ d<j+z := by omega

theorem linearTerm (j z theta d : ℤ)
    (ht : 2*theta=5*j-2) (hj : j≥4) (hd : d<z-j) :
    4*(j-theta)-1 < -4*j-1 ∧ 4*(d-z)-1 < -4*j-1 := by omega

theorem errorRange (j z k : ℤ) (hk : k+j≤4*z) :
    4*(z+k)-20*z-5 < -4*j-1 ∧
    4*(z+k)-24*z-6 < -4*(j+z)-2 := by omega

theorem third (j z d : ℤ) (hs : j>z) (hd : 2*z<d) (he : d≤3*z) :
    -4*j-1<4*d-12*z-3 ∧ 4*d-12*z-3<0 := by omega

theorem parityCost (j z : ℤ) (hz : z>0) (hs : j>z) :
    3-20*(j+z)< -4*(j+z)-2 ∧ 3-16*(j+z)< -4*(j+z)-2 ∧
    (-20*z-5)*2 ≤ -24*z-6 := by omega

theorem halfIndex (j z p : ℤ) (hz : z%2=1)
    (hb : 5*j≤12*z+10) (hs : j≥6) (hp : 2*p=j) :
    (p+j≤4*z ∨ (j=14 ∧ z=5)) ∧ j<3*z := by
  have e : z=3 ∨ z=5 ∨ z=7 ∨ 8≤z := by omega
  rcases e with rfl|rfl|rfl|e <;> omega

theorem phaseTwo (j z l : ℤ) (hj : z+3≤j) (hz : z≥3)
    (hc : j<3*z) (hl : 4*l=4*z+2-j) :
    l<z ∧ 4*l-20*z-5 < -4*(j+z)-2 ∧
    4*(j+z-(5*j-2)) < -4*(j+z)-2 := by omega

theorem phaseFour (j z l s d : ℤ) (hj : z+3≤j) (hz : z≥3) (hs : s=j+z)
    (hc : j<3*z) (hl : 8*l=4*z+2-j) (hd : 2*d=s-4*z-1) :
    l<z ∧ d<0 ∧ -2*s<4*d ∧ -2*s-4*z<4*d-4*z ∧
    4*l-20*z-4<4*d-4*z ∧ 2*s-4*(5*j-2)+1<4*d-4*z ∧
    s+2*d≠0 := by omega

theorem binomTwo [CharZero K] (d s : ℤ) (ha : d≠0) (hb : d<s) :
    (d:K)*((d:K)-(s:K))≠0 := by
  have h1 : (d:K)≠0 := by exact_mod_cast ha
  have h2 : (d:K)≠(s:K) := by exact_mod_cast hb.ne
  exact mul_ne_zero h1 (sub_ne_zero.mpr h2)

theorem bothParts [CharZero K] (q r : K) (s d : ℤ) (hx : s+2*d≠0)
    (hn : r≠0) (he : q+r=0) (ho : (s:K)*r-2*(d:K)*q=0) : False := by
  have h0 : (s:K)+2*(d:K)≠0 := by exact_mod_cast hx
  apply mul_ne_zero h0 hn
  linear_combination ho+2*(d:K)*he

#print axioms gap
#print axioms squarePart
#print axioms nonzeroTail
#print axioms ordinary
#print axioms linearTerm
#print axioms errorRange
#print axioms third
#print axioms parityCost
#print axioms halfIndex
#print axioms phaseTwo
#print axioms phaseFour
#print axioms binomTwo
#print axioms bothParts

end SquareTail
