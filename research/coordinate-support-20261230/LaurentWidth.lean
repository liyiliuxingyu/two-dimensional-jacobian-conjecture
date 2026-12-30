import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace LaurentWidth

theorem column (e h g w u t : ℤ) (h1 : e = w+g-1-u)
    (h2 : g = u+t) (h3 : t=h) : w=e+1-h := by omega

theorem vertical (b h j k : ℤ) (hb : b≥2-h) (hh : h≤1)
    (he : j*b-k*b ≤ 1-h) : j≤k := by
  by_contra hn
  have ha : 1 ≤ j-k := by omega
  have := mul_le_mul_of_nonneg_right ha (show 0≤b by omega)
  linarith

theorem sign (a b d x y z : ℤ) (hx : 1≤x) (hy : 1≤y) (hz : 1≤z)
    (hb : b≥1) (hd : d≥ -1) (he : x*a+y*b+z*d= -z) : a<0 := by
  by_contra hn
  have h1 := mul_nonneg (show 0≤x by omega) (show 0≤a by omega)
  have h2 := mul_pos (show 0<y by omega) (show 0<b by omega)
  have h3 := mul_nonneg (show 0≤z by omega) (show 0≤d+1 by omega)
  linarith

theorem atOrigin (a b k t : ℤ) (ha : a<0) (hb : 0<b)
    (hk : 0<k) (ht : 0<t) (he : t*b-k*a ≤ 1) : False := by
  have h1 := mul_pos ht hb
  have h2 := mul_neg_of_pos_of_neg hk ha
  omega

theorem gap (a b i j r s : ℤ) (ha : a<0) (hb : 0<b)
    (h : i+2*j=r+2*s) (he : i*a+j*b-(r*a+s*b)≤1) : j≤s := by
  have hw : i*a+j*b-(r*a+s*b)=(j-s)*(b-2*a) := by
    linear_combination a*h
  by_contra hn
  have hu := mul_le_mul_of_nonneg_right (show 1≤j-s by omega)
    (show 0≤b-2*a by omega)
  linarith

theorem injectiveWeight (a b : ℤ) (P : ℤ → ℤ → Prop)
    (ha : a<0) (hb : 0<b)
    (width : ∀ i j r s, P i j → P r s → i*a+j*b-(r*a+s*b) ≤ 1)
    (i j r s : ℤ) (hu : P i j) (hv : P r s) (h : i+2*j=r+2*s) :
    i=r ∧ j=s := by
  have h1 := gap a b i j r s ha hb h (width i j r s hu hv)
  have h2 := gap a b r s i j ha hb h.symm (width r s i j hv hu)
  omega

theorem cubic (i j : ℤ) (hi : 1≤i) (hj : 1≤j) (hd : i+2*j≤3) :
    i=1 ∧ j=1 := by omega

theorem reflected (e f : ℤ) (h : f-e= -1-1) : e=f+2 := by omega

theorem ordinary (b m e : ℤ) (hb : b≥1) (hm : m≥1) (he : e≥0)
    (h : b=m*b+e) : m=1 ∧ e=0 := by
  have ht : m≤1 := by
    by_contra hn
    nlinarith
  have h1 : m=1 := by omega
  rw [h1] at h
  exact ⟨h1,by linarith⟩

theorem productOrders (v s t : ℤ) (hs : s=t) (hp : s+t=2*v) :
    s=v ∧ t=v := by omega

theorem fourSigns (a : ℤ) (ha : 1≤a) : 1-a≤0 ∧ -(a+1)<0 := by omega

theorem twoOrdinary (h m : ℤ) (hm : 1≤m) (hk : h≤3)
    (hp : 2+m*(4-h)≤h-1) : False := by nlinarith

#print axioms column
#print axioms vertical
#print axioms sign
#print axioms atOrigin
#print axioms gap
#print axioms injectiveWeight
#print axioms cubic
#print axioms reflected
#print axioms ordinary
#print axioms productOrders
#print axioms fourSigns
#print axioms twoOrdinary

end LaurentWidth
