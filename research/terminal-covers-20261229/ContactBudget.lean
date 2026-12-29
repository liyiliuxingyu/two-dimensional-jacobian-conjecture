import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ContactBudget

-- h = H - R, a = C - l, t = (B-D)q, G = delta + beta*p.
-- z is the degree m (before the normalization by p).
theorem gain (m t a p h G : ℤ) (ap : 0≤a*p) (tm : t≤m)
    (contact : min m (a*p+t) ≤ (h+2)*G) : t ≤ (h+2)*G := by
  exact le_trans (le_min tm (by omega)) contact

theorem first_comparison (L a R h : ℤ) (hl : 1≤L) (ha : 1≤a)
    (hr : 2≤R) (hh : 1≤h) :
    2*(L*R+a) ≤ (2*L+a-1)*(R+h) := by
  nlinarith [mul_nonneg (show 0≤a-1 by omega) (show 0≤R+h-2 by omega)]

theorem small_ratio (R h L p m t : ℤ) (hr : 2≤R) (hh : 1≤h)
    (hp : 0<p) (hl : 1≤L) (reg : R≤3*h)
    (zm : h*p≤(R+h)*(m-L*p)) (ht : (R+h)*t≤L*R*p) :
    p+2*t≤2*m := by
  have v := mul_le_mul_of_nonneg_right
    (show R+h ≤ 2*h*(L+1) by nlinarith) hp.le
  apply le_of_mul_le_mul_left _ (show 0<R+h by omega)
  nlinarith

theorem large_coefficient (R h L : ℤ) (hh : 1≤h) (reg : 3*h≤R) (hl : 1≤L) :
    (h+1)*(h+2)*(R+h) ≤ (2*h^2+5*h+1)*L*R := by
  have k : 4*((h+1)*(h+2)) ≤ 3*(2*h^2+5*h+1) := by nlinarith
  have s : 3*(R+h) ≤ 4*(L*R) := by nlinarith
  have u := mul_le_mul_of_nonneg_right k (show 0≤L*R by nlinarith)
  have v := mul_le_mul_of_nonneg_left s (show 0≤(h+1)*(h+2) by nlinarith)
  nlinarith

theorem large_ratio (R h L p m t G : ℤ) (hh : 1≤h) (hp : 0<p)
    (hl : 1≤L) (reg : 3*h≤R)
    (zm : L*R*(2*h+1)*p ≤ (h+1)*(R+h)*m)
    (ht : (R+h)*t≤L*R*p) (hg : t≤(h+2)*G) :
    p+2*t≤2*m+G := by
  have c := mul_le_mul_of_nonneg_right (large_coefficient R h L hh reg hl) hp.le
  have t1 := mul_le_mul_of_nonneg_left ht
    (show 0 ≤ (h+1)*(2*h+3) by nlinarith)
  have t2 := mul_le_mul_of_nonneg_left zm (show 0 ≤ 2*(h+2) by omega)
  have rh : 0<R+h := by omega
  have v : 0<(h+1)*(R+h) := mul_pos (by omega) rh
  have t3 := mul_le_mul_of_nonneg_left hg v.le
  apply le_of_mul_le_mul_left _ (mul_pos v (show 0<h+2 by omega))
  linarith only [t1,t2,t3,c]

theorem narrow (R L p q m : ℤ) (hr : 2≤R) (hp : 0<p) (hl : 1≤L)
    (hq : (R+1)*q ≤ L*R*p)
    (hm : L*R*p-(R-1)*q ≤ m) : p+2*q ≤ 2*m := by
  have h := mul_le_mul_of_nonneg_left hq (show 0 ≤ 2*R by omega)
  have k := mul_le_mul_of_nonneg_left hm (show 0 ≤ 2*(R+1) by omega)
  have z := mul_le_mul_of_nonneg_right (show R+1 ≤ 2*L*R by nlinarith) hp.le
  apply le_of_mul_le_mul_left _ (show 0<R+1 by omega)
  linarith only [h,k,z]

theorem full_budget (p q m G R h L a t : ℤ) (hp : 0<p) (hq : 0<q)
    (hr : 2≤R) (hh : 0≤h) (hl : 1≤L) (ha : 0≤a)
    (hG : 0≤G) (hm : (a+L)*p ≤ m)
    (sizeq : (R+h)*q≤(L*R+a)*p)
    (sizet : (R+h)*t≤(L*R+a)*p)
    (integral : t≤0 ∨ t=q ∨ 2*q≤t)
    (contact : min m (a*p+t) ≤ (h+2)*G)
    (other : a=0 → 0<h → h<R →
      h*p≤(R+h)*(m-L*p) ∧ L*R*(2*h+1)*p≤(h+1)*(R+h)*m)
    (last : a=0 → h=0 → t=q →
      2*q≤L*p ∨ ((R+1)*q≤L*R*p ∧ L*R*p-(R-1)*q≤m)) :
    p+q+t≤2*m-a*p+G := by
  have pl : p ≤ L*p := by nlinarith
  have ap : 0≤a*p := by nlinarith
  have rp : 0<R+h := by omega
  have cmp : L*R+a ≤ (R+h)*(L+a) := by nlinarith
  have bnd := mul_le_mul_of_nonneg_right cmp hp.le
  have ub : t≤(L+a)*p := by
    apply le_of_mul_le_mul_left _ rp
    linarith only [sizet,bnd]
  have uq : q≤(L+a)*p := by
    apply le_of_mul_le_mul_left _ rp
    linarith only [sizeq,bnd]
  by_cases tn : t≤0
  · nlinarith
  have tq : q≤t := by omega
  have g := gain m t a p h G ap (by nlinarith) contact
  by_cases hz : h=0
  · subst h
    by_cases far : 2*q≤t
    · nlinarith
    have eq : t=q := by omega
    subst t
    by_cases az : a=0
    · rcases last az rfl rfl with k|⟨k,v⟩
      · nlinarith
      · nlinarith [narrow R L p q m hr hp hl k v]
    have extra : p≤a*p := by nlinarith [show 1≤a by omega]
    by_cases low : q≤L*p
    · nlinarith
    have ge : 2*p ≤ min m (a*p+q) := le_min (by nlinarith) (by nlinarith)
    have v : 2*q≤(2*L+a)*p := by
      apply le_of_mul_le_mul_left _ (show 0<R by omega)
      linarith only [sizeq, mul_le_mul_of_nonneg_right
        (show 2*a≤R*a by nlinarith) hp.le]
    nlinarith
  have pos : 1≤h := by omega
  by_cases nz : a=0
  · subst a
    simp only [add_zero] at sizet
    by_cases le : R≤h
    · have eq : 2*t ≤ L*p := by
        apply le_of_mul_le_mul_left _ rp
        nlinarith [mul_le_mul_of_nonneg_right le
          (show 0≤L*p by omega)]
      nlinarith
    have z := other rfl (by omega) (by omega)
    by_cases lo : R≤3*h
    · nlinarith [small_ratio R h L p m t hr pos hp hl lo z.1 sizet]
    · nlinarith [large_ratio R h L p m t G pos hp hl (by omega) z.2 sizet g]
  have c := mul_le_mul_of_nonneg_right
    (first_comparison L a R h hl (by omega) hr pos) hp.le
  have v : 2*t ≤ (2*L+a-1)*p := by
    apply le_of_mul_le_mul_left _ rp
    linarith only [c,sizet]
  nlinarith

#print axioms gain
#print axioms first_comparison
#print axioms small_ratio
#print axioms large_coefficient
#print axioms large_ratio
#print axioms narrow
#print axioms full_budget

end ContactBudget
