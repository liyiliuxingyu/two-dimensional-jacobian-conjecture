import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace LastScale

theorem twoNonnegative (A B x y : ℚ) (hx : 0≤x) (hy : 0≤y) :
    0≤B^2*x+A^2*y := by
  exact add_nonneg (mul_nonneg (sq_nonneg _) hx) (mul_nonneg (sq_nonneg _) hy)

theorem chainCost (p b a d L w k : ℚ) (hp : 0<p) (hb : 0<b)
    (ha : 0<a) (hk : 0<k) :
    (p*b)*(L*w/p)*(d/b)^2/(k*a)=L*d^2/k * (w/(b*a)) := by
  field_simp

theorem wholeBound (Q R k H : ℚ) (hk : 0<k) (hH : 0<H)
    (h : -H<H^2/k*(R-Q)) : Q<R+k/H := by
  field_simp at h ⊢
  nlinarith

theorem residualFormula (b a s M P F v C E n u Q : ℚ)
    (hb : 0<b) (ha : 0<a) (hs : 0<s) (hM : 0<M) (hu : 0<u)
    (hF : F=P*M-v*s)
    (hQ : s*Q=P-C+E+(n/b^2)*(s/a-1))
    (h : Q<v/M+1/(b^2*a*u)) :
    b^2*(C-F/M)+n>b^2*E+(s/a)*(n-1/u) := by
  have h₁ := mul_lt_mul_of_pos_left h hs
  rw [hQ] at h₁
  rw [hF]
  field_simp at h₁ ⊢
  nlinarith

theorem discardHistory (b C R n y E U : ℚ) (hb : 0<b) (hy : 1≤y)
    (hE : 0≤E) (hU : U≤n)
    (h : b^2*(C-R)+n>b^2*E+y*(n-U)) :
    R<C+U/b^2-E := by
  have h₁ := mul_le_mul_of_nonneg_right hy (sub_nonneg.mpr hU)
  have h₂ := mul_nonneg (sq_nonneg b) hE
  field_simp
  nlinarith

theorem periodCost (D P m b n h r : ℚ) (hr : 0<r)
    (hn : 0<n) (hp : n<P*b) (hm : b<n*m)
    (h₀ : r*(P*m-1)≤h*D*(n*m-b)) : r*P<h*n*D := by
  apply lt_of_mul_lt_mul_right _ (sub_nonneg.mpr hm.le)
  have h₁ := mul_le_mul_of_nonneg_left h₀ hn.le
  have h₂ := mul_lt_mul_of_pos_left hp hr
  nlinarith

theorem commonOrder (D P h r : ℚ)
    (hh : 0<h) (hr : 1≤r) (hp : h<P) (hd : r*P<h*1*D) : 1<D := by
  have h₀ := mul_le_mul_of_nonneg_right hr (show 0≤P by linarith)
  by_contra! hn
  nlinarith

#print axioms twoNonnegative
#print axioms chainCost
#print axioms wholeBound
#print axioms residualFormula
#print axioms discardHistory
#print axioms periodCost
#print axioms commonOrder

end LastScale
