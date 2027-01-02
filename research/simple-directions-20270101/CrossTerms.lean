import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace CrossTerms

theorem tangentSum (a b D m M S t z : ℚ)
    (hd : D=S*b+t)
    (hi : m*(D-S*a)≤z-a) (hj : z-b≤M*t) :
    (S*m-1)*(b-a)≤(M-m)*t := by
  rw [hd] at hi
  linarith

theorem firstTest (a b m M S t : ℚ)
    (h0 : 0<S*m-1) (ht : 0<t)
    (hm : M≤(S+1)*m-1)
    (h : (S*m-1)*(b-a)≤(M-m)*t) :
    b-a≤t := by
  apply le_of_mul_le_mul_left _ h0
  nlinarith [mul_le_mul_of_nonneg_right hm ht.le]

theorem secondTest (b D M S t z : ℚ)
    (hd : D=S*b+t) (hs : 0<S+1) (hp : 0<S*M-1)
    (hj : z-b≤M*t) (h : (M+1)*D≤(S+1)*z) :
    b≤t := by
  rw [hd] at h
  apply le_of_mul_le_mul_left _ hp
  linarith [mul_le_mul_of_nonneg_left hj hs.le]

theorem onlyCase (B S m M : ℤ)
    (hs : 1≤S) (hm : 1≤m) (hb : B≤S+2)
    (hi : M+m≤B) (h : (S+1)*m≤M) :
    B=S+2 ∧ m=1 ∧ M=B-1 := by
  have ha : S+1≤M := by nlinarith
  omega

theorem firstFace (l B S M D z : ℚ)
    (hz : 0<z) (hb : B=S+2) (hm : M=B-1)
    (h : l*z=B*D) (hl : l≤B-1) :
    (M+1)*D≤(S+1)*z := by
  rw [hm,hb] at *
  nlinarith

theorem excess (a b M S t : ℚ)
    (ht : 0<t) (he : t<b-a)
    (h : (S-1)*(b-a)≤(M-1)*t) (hs : 1<S) :
    S<M := by
  nlinarith [mul_lt_mul_of_pos_left he (show 0<S-1 by linarith)]

theorem relaxed (a b m M S t : ℚ)
    (ht : 0<t) (he : t<b-a) (hm : 1≤m) (hs : 1<S)
    (h : (S*m-1)*(b-a)≤(M-m)*t) :
    (S-1)*(b-a)≤(M-1)*t := by
  have h1 : S-1≤S*m-1 := by nlinarith
  linarith [mul_le_mul_of_nonneg_right h1 (show 0≤b-a by linarith),
    mul_le_mul_of_nonneg_right (show M-m≤M-1 by linarith) ht.le]

theorem loss (a b B M S t : ℚ)
    (ha : 0≤a) (ht : 0<t) (hm : S<M) (hb : M≤B-1)
    (h : (S-1)*(b-a)≤(M-1)*t) :
    (B-2)*(b-a-t)≤(B-S-1)*b := by
  have h1 : 0≤B-S-1 := by linarith
  linarith [mul_nonneg h1 ha, mul_le_mul_of_nonneg_right hb ht.le]

theorem mass (B H u v d m a X : ℚ)
    (h0 : 0<v) (h1 : 1≤u*B)
    (hd : v*d≤X*m) (ha : a≤m)
    (h : u*(H+2*B)≤2*(u*B-1)*d+m+a) :
    u*v*(H+2*B)≤2*((u*B-1)*X+v)*m := by
  linarith [mul_le_mul_of_nonneg_left h h0.le,
    mul_le_mul_of_nonneg_left hd (show 0≤u*B-1 by linarith),
    mul_le_mul_of_nonneg_left ha h0.le]

theorem numerator (B S : ℚ) :
    (B-2)+(B-S-1)^2=B^2-(2*S+1)*B+S^2+2*S-1 := by ring

#print axioms tangentSum
#print axioms firstTest
#print axioms secondTest
#print axioms onlyCase
#print axioms firstFace
#print axioms excess
#print axioms relaxed
#print axioms loss
#print axioms mass
#print axioms numerator

end CrossTerms
