import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Data.Int.Basic

namespace ChartChains

theorem primitivePair (M N : ℤ) (hm : 2≤M) (hn : 2≤N) :
    M+N≤M*N := by nlinarith

theorem multiplePair (M N d : ℤ) (hm : 2≤M) (hn : 2≤N) (hd : 0<d) :
    d*M+d*N≤d*(M*N) := by
  rw [←mul_add]
  exact mul_le_mul_of_nonneg_left (primitivePair M N hm hn) hd.le

theorem derivativeCost (M N h D d : ℤ) (hpos : 1≤h)
    (hh : h*(M+N)≤D) (hb : D-h*(M+N-2)≤d) : 2≤d := by nlinarith

theorem strictStep (x d : ℤ) (hx : 0<x) (hd : 2≤d) : x<d*x := by
  nlinarith

theorem noPeak (x y z d : ℤ) (hy : 0<y) (hd : 2≤d) (hx : x≤y)
    (hz : z≤y) (hb : d*y≤max x z) : False := by
  exact (not_lt_of_ge (hb.trans (max_le hx hz))) (strictStep y d hy hd)

theorem onlyEquality (x m d : ℤ) (hx : 0<x) (hm : 1≤m)
    (hd : d=m*x) (hu : d≤x) : m=1 ∧ d=x := by
  have a : m=1 := by
    by_contra h
    exact (not_lt_of_ge (show m*x≤x by omega)) (strictStep x m hx (by omega))
  subst m
  simp_all

theorem contrast (s m r G p : ℤ) (hm : 1≤m) (hp : 3≤p)
    (hh : m*p≤G) (hs : s=r*m+G) (hg : G≤r-2) :
    3*m≤G ∧ 3*m+2≤r ∧ 3*m≤s-r*m := by
  constructor
  · nlinarith
  constructor <;> nlinarith

theorem unitInvolution (A B c i j : ℤ) (hc : B*c=A^2-1) :
    (-A*(-A*i-B*j)-B*(c*i+A*j)=i) ∧
    (c*(-A*i-B*j)+A*(c*i+A*j)=j) := by
  constructor
  · linear_combination -i*hc
  · linear_combination -j*hc

theorem antiDegree (A B c : ℤ) (hc : B*c=A^2-1) :
    c*(-A)+(A-1)*c = -c ∧ c*(-B)+(A-1)*A = -(A-1) := by
  constructor
  · ring
  · linear_combination -hc

#print axioms primitivePair
#print axioms multiplePair
#print axioms derivativeCost
#print axioms strictStep
#print axioms noPeak
#print axioms onlyEquality
#print axioms contrast
#print axioms unitInvolution
#print axioms antiDegree

end ChartChains
