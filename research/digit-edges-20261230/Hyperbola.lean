import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace Hyperbola

theorem escape (a b c t : ℤ) (ha : 0<a) (hb : 0<b) (hc : 0<c)
    (ht : 0<t) (h : -c-a*t=t*(a+b*t)) : False := by
  have hp : 0<a+b*t := by nlinarith
  nlinarith [mul_pos ht hp]

theorem lengthArgument (a k q v : ℤ) (ha : 0<a)
    (hu : a*k=v) (hv : a*(q+k)=v) : q=0 := by
  have h : a*q=0 := by linear_combination hv-hu
  exact (mul_eq_zero.mp h).resolve_left (ne_of_gt ha)

theorem leading (a b c d i j e f : ℤ) :
    (a*i-c*(d-j)-d*(a-c-1-e), d-(b*i-a*(d-j)-d*(b-a-1-f))) =
      (a*i+c*j+d*(1+e-a),d*(b-f)-b*i-a*j) := by
  congr 1 <;> ring

theorem distinct (a b c i j : ℤ) (hm : a^2-b*c=1)
    (h : a*i+c*j=0) (k : -b*i-a*j=0) :
    i=0 ∧ j=0 := by
  constructor
  · linear_combination a*h+c*k-i*hm
  · linear_combination -b*h-a*k-j*hm

theorem strip (b d f : ℤ) (hd : 0<d)
    (h1 : 0≤d*(b-f)) (h2 : d*(b-f)≤d) :
    0≤b-f ∧ b-f≤1 := by
  constructor <;> by_contra! hh <;> nlinarith

theorem width (b d f t : ℤ) (hd : 0<d) (hf : 0<f)
    (ht : 0<t) (h : t≤d*(b-f)) : 2≤b := by
  by_contra! h1
  nlinarith

theorem coefficient (a b d h k l i j : ℤ) (hh : 0<h)
    (hi : h*i=k*l) (hj : h*j=d) (hb : b*i+a*j≤d) :
    b*(k*l)+a*d≤h*d := by
  rw [← hi]
  have he : h*(b*i+a*j)=b*(h*i)+a*d := by
    linear_combination a*hj
  rw [← he]
  exact mul_le_mul_of_nonneg_left hb (by omega)

theorem shortSide (h k l d : ℤ) (hh : 0<h) (hl : h≤l) (hk : h≤k)
    (hd : d<k+l) : h*d<2*(k*l) := by
  have hp : h*d<h*(k+l) := mul_lt_mul_of_pos_left hd hh
  nlinarith [mul_le_mul_of_nonneg_right hl (show 0≤k by omega),
             mul_le_mul_of_nonneg_right hk (show 0≤l by omega)]

theorem divides (h d l t b k : ℤ) (hd : h∣d) (hl : h∣l)
    (ht : d∣b*t) (hk : k=d-l+t) : h∣b*k := by
  obtain ⟨r,hr⟩ := hd
  obtain ⟨s,hs⟩ := hl
  obtain ⟨u,hu⟩ := ht
  refine ⟨b*(r-s)+r*u, ?_⟩
  rw [hk,mul_add,hu,hr,hs]
  ring

theorem longSide (h k l d b : ℤ) (hk : 0<k) (hb : 0<b)
    (hd : 0<d) (hl : d≤l) (he : h∣b*k) : h*d≤b*(k*l) := by
  obtain ⟨r,hr⟩ := he
  by_cases hh : h≤0
  · exact le_trans (mul_nonpos_of_nonpos_of_nonneg hh hd.le)
      (mul_pos hb (mul_pos hk (by omega))).le
  have hrp : 1≤r := by nlinarith
  have h1 : h≤b*k := by nlinarith
  rw [← mul_assoc]
  exact mul_le_mul h1 hl hd.le (mul_pos hb hk).le

theorem impossible (a b d h k l : ℤ) (ha : 0<a) (hb : 2≤b)
    (hd : 0<d) (hk : 0<k) (hl : 0<l)
    (hu : b*(k*l)+a*d≤h*d)
    (hc : h*d<2*(k*l) ∨ h*d≤b*(k*l)) : False := by
  rcases hc with hc|hc
  · nlinarith [mul_pos hk hl, mul_pos ha hd,
      mul_le_mul_of_nonneg_right hb (mul_pos hk hl).le]
  · nlinarith [mul_pos ha hd]

theorem derivative (q k d h y s : ℚ) (hh : h*d=k+q) :
    -q*(y-s)+h*d*y=k*y+q*s := by linear_combination y*hh

#print axioms escape
#print axioms lengthArgument
#print axioms leading
#print axioms distinct
#print axioms strip
#print axioms width
#print axioms coefficient
#print axioms shortSide
#print axioms divides
#print axioms longSide
#print axioms impossible
#print axioms derivative

end Hyperbola
