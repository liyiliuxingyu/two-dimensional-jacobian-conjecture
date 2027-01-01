import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace OrbitBounds

theorem face (c t a s z w j b d : ℚ) (ht : t=1+s*a+z)
    (h1 : c*t ≤ w) (h2 : b*t-b-d ≤ w) (h3 : w ≤ a+j*z) :
    c+(s*c-1)*a ≤ (j-c)*z ∧ (s*b-1)*a+(b-j)*z ≤ d := by
  rw [ht] at h1 h2
  constructor <;> linarith

theorem central (e c j b a z s : ℚ) (hc : 0<c) (ha : 0<a)
    (hz : 0<z) (hs : 1≤s*c) (hj : j+e*c ≤ b)
    (hl : c+(s*c-1)*a ≤ (j-c)*z) :
    c<j ∧ (e+1)*c<b := by
  have hp : 0<(j-c)*z := by
    linarith [mul_nonneg (sub_nonneg.mpr hs) ha.le]
  have h : c<j := by
    by_contra! hn
    exact (not_le.mpr hp) (mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr hn) hz.le)
  exact ⟨h,by linarith⟩

theorem outer (e c b m : ℚ) (he : 1<e) (hb : (e+1)*c<b)
    (hm : e*m+c ≤ b) : m<b-e*c := by
  have hh := mul_pos (sub_pos.mpr he) (sub_pos.mpr hb)
  by_contra! hn
  linarith [mul_le_mul_of_nonneg_left hn (show 0 ≤ e by linarith)]

theorem eliminate (a b c d z s l : ℚ)
    (hl : c ≤ l) (hb : l ≤ b)
    (h1 : c+(s*c-1)*a ≤ (l-c)*z) (h2 : (s*b-1)*a+(b-l)*z ≤ d) :
    (b-c)*(s*l-1)*a ≤ d*(l-c)-(b-l)*c := by
  linarith only [mul_le_mul_of_nonneg_left h1 (sub_nonneg.mpr hb),
    mul_le_mul_of_nonneg_left h2 (sub_nonneg.mpr hl)]

theorem difference (b c s l r d : ℚ) :
    (d*(r-c)-(b-r)*c)*(s*l-1) - (d*(l-c)-(b-l)*c)*(s*r-1)
    = (r-l)*(d*(s*c-1)+c*(s*b-1)) := by ring

theorem minimal (e c b j m : ℤ) (he : 2 ≤ e) (hc : 1 ≤ c)
    (hb : b=e+2) (hm : c ≤ m) (hl : c<j) (hd : j+e*m ≤ b) :
    c=1 ∧ m=1 ∧ j=2 := by
  have h : m ≤ 1 := by
    by_contra! hn
    nlinarith
  have h1 : m=1 := by omega
  rw [h1,mul_one] at hd
  omega

theorem slope (e t : ℤ) (h : (e+1)*t=(e+2)*(t-1)) :
    t=e+2 := by linarith

theorem centralWidth (e a s t z : ℚ)
    (ht : t=e+2) (hz : z=t-1-s*a) (he : t=a+2*z) :
    (2*s-1)*a=e := by linarith


theorem codeFirst (e i b j c : ℕ) (hi : i < e) (hj : j < e)
    (h : i+e*b = j+e*c) : i=j ∧ b=c := by
  have he : 0 < e := by omega
  have a := congrArg (fun n => n % e) h
  rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hi,Nat.mod_eq_of_lt hj] at a
  rw [a] at h
  exact ⟨a, Nat.eq_of_mul_eq_mul_left he (Nat.add_left_cancel h)⟩

theorem boundAtZero (e i j b d u l : ℚ)
    (hz : i+j=d*b+e*u) :
    i+(i+j)*l+b*(e-d*l)=i+b*e+e*u*l := by rw [hz];ring

theorem constantOnly (e i b : ℚ) (he : 0<e) (hi : 0≤i) (hb : 1≤b)
    (h : i+b*e < e) : False := by nlinarith

theorem rowDegree (i j b d : ℕ)
    (h : i+j≤d*b) (hb : b=0) : i=0 ∧ j=0 := by
  rw [hb, mul_zero] at h
  omega

theorem diskProduct (e d m : ℤ) :
    m*(1-e-d)+m*(e+d-1)=0 := by ring

theorem momentError (e d : ℤ) :
    (e-1)+(1-e-d) = -d := by ring

theorem strictWidth (e k l a : ℚ) (hk : 2*k+1≤e)
    (ha : a<1) (hl : 2*l=e-a) : k<l := by linarith

#print axioms face
#print axioms central
#print axioms outer
#print axioms eliminate
#print axioms difference
#print axioms minimal
#print axioms slope
#print axioms centralWidth
#print axioms codeFirst
#print axioms boundAtZero
#print axioms constantOnly
#print axioms rowDegree
#print axioms diskProduct
#print axioms momentError
#print axioms strictWidth

end OrbitBounds
