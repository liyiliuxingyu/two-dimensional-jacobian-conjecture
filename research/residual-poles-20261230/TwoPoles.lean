import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace TwoPoles

theorem pole (k m d R t : ℤ) (hk : 1 ≤ k) (hm : 1 ≤ m) (hd : 1 ≤ d)
    (hR : 1 ≤ R) (h : m*d*R - t*d ≤ -k*R) : 2 ≤ t := by
  by_contra! h0
  have hm' := mul_le_mul_of_nonneg_right hm (show 0 ≤ d*R by nlinarith)
  have ht' := mul_le_mul_of_nonneg_right (show t ≤ 1 by omega) (show 0 ≤ d by omega)
  have hd' := mul_le_mul_of_nonneg_left hR (show 0 ≤ d by omega)
  nlinarith

theorem row (a b e f : ℤ) (he : 0 < e) (hf : 0 < f)
    (h : b*e=(a-1)*f) (hp : 2 ≤ a ∨ 2 ≤ b) : 2 ≤ a ∧ 1 ≤ b := by
  constructor
  · rcases hp with ha|hb
    · exact ha
    · by_contra! hx
      have := mul_nonpos_of_nonpos_of_nonneg (show a-1≤0 by omega) hf.le
      nlinarith
  · rcases hp with ha|hb
    · by_contra! hx
      have := mul_nonpos_of_nonpos_of_nonneg (show b≤0 by omega) he.le
      nlinarith
    · omega

theorem paired (a p m n q : ℤ) (ha : a ≠ 0)
    (hlen : a*n=a*(p-m)) : p=m+n ∧ p+q-m-n=q := by
  have := mul_left_cancel₀ ha hlen
  omega

theorem powers (p r i j t : ℤ) (hr : 0 < r)
    (hi : 0 ≤ i) (ht : t ≤ j) (hp : r*j ≤ p)
    (hh : p=r*t-i) : p=r*j := by nlinarith

theorem bounded (p r i j t : ℤ) (hp : p=r*j)
    (hh : r*t-i≤p) : 0≤i-r*(t-j) := by nlinarith

variable {K : Type*} [Field K]

theorem derivativeNumerator (x p q R U E D : K)
    (hd : x*(x-1)*D=(p*(x-1)+q*x)*E) :
    x*(x-1)*(U*E-R*D)=(x*(x-1)*U-(p*(x-1)+q*x)*R)*E := by
  linear_combination -R*hd

theorem criticalLimit (x p q h : K) :
    x*(x-1)*0-(p*(x-1)+q*x)*h= -h*((p+q)*x-p) := by ring

theorem uniqueRoot (x p q h : K) (hc : h≠0) (hp : p≠0) (hq : q≠0)
    (hd : p+q≠0) (hx : -h*((p+q)*x-p)=0) :
    x=p/(p+q) ∧ x≠0 ∧ x≠1 := by
  have he := (mul_eq_zero.mp hx).resolve_left (neg_ne_zero.mpr hc)
  refine ⟨(eq_div_iff hd).2 ?_,?_,?_⟩
  · linear_combination he
  · intro h0
    apply hp
    rw [h0] at he
    linear_combination -he
  · intro h1
    apply hq
    rw [h1] at he
    linear_combination he

theorem degrees (p q r s k : ℤ) (hk : 0≤k) (h : k≤q+1) :
    let d:=p+q
    let w:=r+s-2
    let j:=d-(d-(q+1)-w+k)
    w≤j ∧ j≤w+q+1 := by
  dsimp only
  omega

theorem spread (r s t u j k H : ℤ)
    (ht : t+j=H) (hu : u+k=H) :
    (r+s-2+1)*H-((r-1)*t+(s-1)*u)=(r-1)*j+(s-1)*k+H := by
  linear_combination -(r-1)*ht-(s-1)*hu

theorem gap (r s j k H : ℤ) (hr : 1≤r) (hj : 0≤j)
    (hh : k≤H) : s*k≤(r-1)*j+(s-1)*k+H := by nlinarith

theorem impossible (b a w u v q C : ℤ) (hb : 1≤b) (ha : 2≤a)
    (hq : 0≤q) (hu : q≤v-u)
    (ht : C-b*u-a*w≤w+q+1) (hl : w≤C-b*v-a*(w+1)) : False := by
  have := mul_le_mul_of_nonneg_right hb (show 0≤v-u by omega)
  nlinarith

theorem twoPoles (a b C r s j k t u H : ℤ)
    (ha : 2≤a) (hb : 1≤b) (hr : 1≤r) (hs : 1≤s) (hj : 1≤j)
    (hk : 1≤k) (hu : 0≤u) (h0 : t+j=H) (h1 : u+k=H)
    (ht : C-b*((r-1)*t+(s-1)*u)-a*(r+s-2)≤r+s-2+s*k+1)
    (hl : r+s-2≤C-b*((r+s-2+1)*H)-a*(r+s-2+1)) : False := by
  apply impossible b a (r+s-2) ((r-1)*t+(s-1)*u) ((r+s-2+1)*H) (s*k) C hb ha
      (by nlinarith) _ ht hl
  rw [spread r s t u j k H h0 h1]
  exact gap r s j k H hr (by omega) (by omega)

#print axioms pole
#print axioms row
#print axioms paired
#print axioms powers
#print axioms bounded
#print axioms derivativeNumerator
#print axioms criticalLimit
#print axioms uniqueRoot
#print axioms degrees
#print axioms spread
#print axioms gap
#print axioms impossible
#print axioms twoPoles

end TwoPoles
