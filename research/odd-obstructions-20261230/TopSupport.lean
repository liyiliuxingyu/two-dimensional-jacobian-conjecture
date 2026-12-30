import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace TopSupport

variable {K : Type*} [CommRing K]

theorem quadratic (h N j : K) :
    let L:=N+j-1
    L^2*((1-2*N)*h^2+6*h+3)-((1-2*N)*(L*h+3)+6*L)*(L*h-3)
       =3*(L^2+6*j-3) := by dsimp only; ring

theorem firstFail (h N j : K) (h0 : (1-2*N)*h^2+6*h+3=0)
    (hz : (1-N-j)*h+3=0) (hn : 3*((N+j-1)^2+6*j-3)≠0) : False := by
  apply hn
  have h1 : (N+j-1)*h-3=0 := by linear_combination -hz
  simpa only [h0,h1,mul_zero,sub_zero] using (quadratic h N j).symm

theorem secondFail (h N : K) (h0 : (1-2*N)*h^2+6*h+3=0)
    (hz : (1-2*N)*h+3=0) (hn : 6*(N+1)≠0) : False := by
  apply hn
  linear_combination (2*N-1)*h0+((1-2*N)*h+3)*hz

theorem positive (N j : ℤ) (hj : 1≤j) :
    3*((N+j-1)^2+6*j-3)≠0 := by nlinarith [sq_nonneg (N+j-1)]

theorem lastPositive (N : ℤ) (hN : 3≤N) : 6*(N+1)≠0 := by omega

theorem deficit (N i j r : ℤ) (hi : i≤N) (hj : j≤N)
    (he : i+j=N+r) : r≤i ∧ r≤j ∧ (N-i)+(N-j)=N-r := by omega

theorem support (G : ℕ → Prop)
    (hadd : ∀ i j, G i → G j → G (i+j))
    (N i j r : ℕ) (hi : i≤N) (hj : j≤N)
    (he : i+j=N+r) (ha : G (N-i)) (hb : G (N-j)) : G (N-r) := by
  rw [show N-r=N-i+(N-j) by omega]
  exact hadd _ _ ha hb

theorem descent (N : ℕ) (G : ℕ → Prop) (P : ℕ → Prop)
    (ht : G 0)
    (step : ∀ j, 0<j → j<N → (∀ i, j<i → i≤N → P i → G (N-i)) → P j → G (N-j))
    (j : ℕ) (lj : 0<j) (uj : j≤N) (hp : P j) : G (N-j) := by
  by_cases eq : j=N
  · simpa only [eq,Nat.sub_self] using ht
  apply step j lj (by omega) _ hp
  intro i hi ui pi
  exact descent N G P ht step i (by omega) ui pi
termination_by N-j

theorem adjacent (d a b m : ℤ) (hd : 1≤d) (ha : m=d*a)
    (hb : m+1=d*b) : d=1 := by
  have hh : d*(b-a)=1 := by nlinarith
  have h : b-a≥1 := by
    by_contra! hn
    nlinarith
  nlinarith

#print axioms quadratic
#print axioms firstFail
#print axioms secondFail
#print axioms positive
#print axioms lastPositive
#print axioms deficit
#print axioms support
#print axioms descent
#print axioms adjacent

end TopSupport
