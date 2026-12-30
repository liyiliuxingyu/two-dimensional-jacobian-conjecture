import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace AxisOrders

theorem poleIndex (v u m a b : ℤ) (hm : 0≤m) (he : v-u=m*(a-b)) :
    v=m*max 0 (a-b)+min v u := by
  by_cases hh : 0≤a-b
  · have hv : u≤v := by nlinarith
    rw [max_eq_right hh,min_eq_right hv]
    omega
  · have hv : v≤u := by nlinarith
    rw [max_eq_left (by omega : a-b≤0),min_eq_left hv]
    omega

theorem smallLength (v u m a b : ℤ) (hu : 0≤u) (hv : v<m) (hm : 0<m)
    (he : v-u=m*(a-b)) : a≤b := by
  by_contra hs
  have gt : 1≤a-b := by omega
  nlinarith

theorem diagonal (m k r : ℤ) (he : m=k*r) :
    (m-r)*k=m*(k-1) ∧ m-(m-r)=r := by
  subst m
  constructor <;> ring

theorem resonanceConverse (m k j : ℤ) (he : j*k=m*(k-1)) : k ∣ m := by
  use m-j
  linear_combination he

theorem returnToAxis (m r : ℤ) (hm : 2≤m) (hr : 2≤r) :
    m*(m*r-1)=m^2*r-m ∧ r<m*r-1 ∧ 0<(m-1)*r-1 := by
  exact ⟨by ring,by nlinarith,by nlinarith⟩

theorem gcdRestriction (m r : ℤ) : (m*r-1)%r=(-1)%r := by
  rw [sub_eq_add_neg,add_comm]
  exact Int.add_mul_emod_self_right (-1) m r

theorem degreeAccount (a q l n s : ℤ) (hn : n=q*(a*l-1)) :
    a*(q*l-1)-q-1-s=n-a-1-s := by rw [hn]; ring

variable {K : Type*} [Field K]

theorem firstChange (A r p t : K) :
    A*r^2+A*(2*p*(r*t)+p^2*t^2)=A*(r+p*t)^2 ∧
    r*t+p*t^2=(r+p*t)*t := by constructor <;> ring

theorem secondChange (A r p t : K) :
    t^2+A*(2*p*(r*t)+p^2*(A*r^2))=(t+A*p*r)^2 ∧
    r*t+p*(A*r^2)=r*(t+A*p*r) := by constructor <;> ring

theorem finalChange (A r t c e : K) :
    r*t-c*e*(A*r^2)=r*(t-c*e*A*r) := by ring

theorem oneChange (A p D c : K) (hp : p≠0)
    (he : p*(1-c*(-D*p)*A*p)=0) : 1+c*D*A*p^2=0 := by
  have ha := (mul_eq_zero.mp he).resolve_left hp
  linear_combination ha

#print axioms poleIndex
#print axioms smallLength
#print axioms diagonal
#print axioms resonanceConverse
#print axioms returnToAxis
#print axioms gcdRestriction
#print axioms degreeAccount
#print axioms firstChange
#print axioms secondChange
#print axioms finalChange
#print axioms oneChange

end AxisOrders
