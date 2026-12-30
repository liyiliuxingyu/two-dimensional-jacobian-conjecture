import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace GraphWidth

theorem constantLevel (r j e : ℤ) (hr : 2≤r) (hj : 1≤j)
    (he : 1≤e) (h : 2*r-2= -j*e) : False := by nlinarith

theorem order (r q j : ℤ) (h1 : r*j≤q) (h2 : q≤r*j) : q=r*j := by omega

theorem exponent (a b c d e f i j n : ℤ) :
    (a*i+c*(n-j)-n*(a+c-1-e),n-(b*i+d*(n-j)-n*(b+d-1-f)))=
    (a*i-c*j+n*(1+e-a),n*(b-f)-b*i+d*j) := by
  congr 1 <;> ring

theorem obstruction (a b c l : ℤ) (ha : 0<a) (hb : 0<b) (hc : 0<c)
    (hl : 0≤l) (h : -c-a*l=l*(a+b*l)) : False := by
  nlinarith [mul_nonneg hl (show 0≤a+b*l by nlinarith)]

theorem positiveWidth (b r j : ℤ) (hb : 2≤b) (hr : 2≤r) (hj : 0≤j) :
    r*j≤b*(r-1)*j := by
  exact mul_le_mul_of_nonneg_right (show r≤b*(r-1) by nlinarith) hj

theorem negativeTop (b a i r d e : ℤ) (hb : 0<b) (ha : 0<a) (hi : 0≤i)
    (hr : 2≤r) (hd : 0<d) (he : 0<e)
    (hu : r-1≤d*(b-e)-b*i-a*(r-1)) : 2≤b := by
  by_contra! hh
  nlinarith [mul_nonneg hb.le hi, mul_pos ha (show 0<r-1 by omega)]

theorem fullWidth (j d : ℤ) (hd : 0<d)
    (hj : 0<j) (hu : j≤d) (hv : d∣j) : j=d := by
  obtain ⟨k,rfl⟩ := hv
  have hk : 1≤k := by nlinarith
  nlinarith

theorem shift (k d h b a i j : ℤ) (hd : 0<d) (ha : 0<a) (hh : 0<h)
    (hk : h*i=k) (hj : h*j=d)
    (hu : b*i+a*j≤d) : b*k<h*d := by
  rw [← hk]
  have hp := mul_le_mul_of_nonneg_left hu hh.le
  nlinarith [mul_pos ha hd, show h*(a*j)=a*d by linear_combination a*hj]

theorem remainder (b d s j h : ℤ) (he : h∣j-s) (hh : h∣d)
    (hu : d∣b*s) : h∣b*j := by
  obtain ⟨l,hl⟩ := he
  obtain ⟨x,hx⟩ := hh
  obtain ⟨y,hy⟩ := hu
  refine ⟨b*l+x*y,?_⟩
  linear_combination b*hl+hy+y*hx

theorem plus (b p l h : ℤ) (hb : 1≤b) (hp : 0<p) (hh : 0<h)
    (hl : h≤l) : h*p≤b*(p*l) := by
  have h1 : h*p≤p*l := by nlinarith
  nlinarith [mul_pos hp (show 0<l by omega)]

theorem minus (b p r s j h : ℤ) (hb : 0<b) (hp : 0<p)
    (hr : 0<r) (hs : 0<s) (hj : 0<j) (hh : 0<h)
    (he : h∣b*j) : h*p≤b*j*(p+r*s) := by
  obtain ⟨x,hx⟩ := he
  have hx1 : 1≤x := by nlinarith
  have h1 : h≤b*j := by nlinarith
  exact mul_le_mul h1 (by nlinarith) hp.le (mul_pos hb hj).le

theorem unitCase (p r s j h d : ℤ) (hp : 0<p) (hr : 1≤r)
    (hj : 0<j) (hd : 0<d) (he : h≤j) (hs : d≤s) :
    h*d<j*(p+r*s) := by
  have h1 : d<p+r*s := by nlinarith
  nlinarith [mul_lt_mul_of_pos_left h1 hj, mul_le_mul_of_nonneg_right he hd.le]

#print axioms constantLevel
#print axioms order
#print axioms exponent
#print axioms obstruction
#print axioms positiveWidth
#print axioms negativeTop
#print axioms fullWidth
#print axioms shift
#print axioms remainder
#print axioms plus
#print axioms minus
#print axioms unitCase

end GraphWidth
