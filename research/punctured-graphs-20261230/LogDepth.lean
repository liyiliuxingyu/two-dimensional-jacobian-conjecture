import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace LogDepth
open Polynomial
open Finset

variable {K : Type*} [CommRing K]

theorem fourth (B f z W L t J R G : K[X]) (hb : B^3 ∣ W)
    (h : 2*t*z*derivative W+J*W=R*(B*f)*G) :
    B^4 ∣ R*(B*f)^2*G-6*t*W*(z*derivative (B*f)-L*(B*f)) := by
  obtain ⟨w,rfl⟩ := hb
  refine ⟨2*t*z*(f*derivative w-3*w*derivative f)+(J+6*t*L)*w*f, ?_⟩
  rw [derivative_mul,derivative_pow] at h
  rw [derivative_mul]
  rw [map_natCast] at h
  norm_num at h
  linear_combination -B*f*h

theorem localWidth (u s h r b : ℚ) (hu : u=1-h*s)
    (hr : r≤b*h) : r*u ≤ h*(b-r*s) := by
  subst u
  nlinarith

theorem monotoneStep (p h k s : ℚ) (hp : 5≤p)
    (hh : 2*h≤p+1) (hk : p-1≤2*k) :
    h*(1-k*(p*s-1)) < p*k*(1-h*s) := by
  have h0 : p^2-4*p-1>0 := by nlinarith
  have h1 := mul_nonneg (sub_nonneg.mpr hh) (show 0≤1+k by linarith)
  have h2 := mul_nonneg (sub_nonneg.mpr hk) (show 0≤p-1 by linarith)
  nlinarith

theorem costSum (i : ℕ) (r u b m : ℕ → ℚ) (c : ℚ) (hc : 0<c)
    (h : ∀ j ∈ range i, r j ≤ u j * b j)
    (hk : ∀ j ∈ range i, (u j-c)*(b j-m j)≤0)
    (ht : ∑ j ∈ range i, b j < ∑ j ∈ range i, m j) :
    ∑ j ∈ range i, r j < ∑ j ∈ range i, u j*m j := by
  have h1 : ∑ j ∈ range i, r j ≤
      ∑ j ∈ range i, (u j*m j+c*(b j-m j)) := by
    apply sum_le_sum
    intro j hj
    nlinarith [h j hj,hk j hj]
  rw [sum_add_distrib,← mul_sum,sum_sub_distrib] at h1
  nlinarith

theorem upperSum (k : ℕ) (r E b m : ℕ → ℚ) (c M P : ℚ)
    (hc : 0<c) (h : ∀ j ∈ range k, r j ≤ -E j+c*(b j-m j))
    (hl : r k ≤ c*b k)
    (hb : ∑ j ∈ range (k+1), b j < (∑ j ∈ range k, m j)+M)
    (he : c*M≤P) :
    (∑ j ∈ range (k+1), r j) < -(∑ j ∈ range k, E j)+P := by
  have h1 := sum_le_sum h
  rw [sum_add_distrib,sum_neg_distrib,← mul_sum,sum_sub_distrib] at h1
  rw [sum_range_succ] at hb ⊢
  nlinarith

theorem geom (k : ℕ) (P D H : ℕ → ℚ) (p s : ℚ)
    (hp : ∀ j ∈ range k, P j=1+(p-1)*D j)
    (hd : D k=∑ j ∈ range k, P j) :
    (P k-(∑ j ∈ range k, H j*P j))*s -
      (∑ j ∈ range k, (1-H j*(P j*s-D j))) =
      P k*s-D k+∑ j ∈ range k, (p-1-H j)*D j := by
  rw [sub_mul, Finset.sum_mul, sub_sub, ← Finset.sum_add_distrib]
  have he : (∑ j ∈ range k, (H j*P j*s+(1-H j*(P j*s-D j)))) =
      ∑ j ∈ range k, (P j-(p-1-H j)*D j) := by
    apply sum_congr rfl
    intro j hj
    rw [hp j hj]
    ring
  rw [he,sum_sub_distrib,hd]
  ring

theorem digit (p d s : ℚ) :
    2*(1-((p-1)/2+d)*s) = 1+s-(p*s-1)-2*d*s := by ring

theorem depthSum (i : ℕ) (a s d : ℕ → ℚ)
    (h : ∀ j ∈ range i, 2*a j=1+(s j-s (j+1))-2*d j*s j) :
    2*(∑ j ∈ range i, a j) =
      (i:ℚ)+s 0-s i-∑ j ∈ range i, 2*d j*s j := by
  rw [mul_sum, Finset.sum_congr rfl h, sum_sub_distrib,sum_add_distrib,
    sum_range_sub', sum_const,card_range,nsmul_eq_mul]
  ring

theorem overrun (l s a b w : ℚ) (h : l<2*a)
    (h1 : s+a≤b) : l+s+w<b+w+a := by linarith

theorem signMismatch (r p q : ℤ) (hp : p=2*r) (hq : q=3) :
    (p+q)%2=1 := by omega

theorem five (x z : ℚ) (hx : 2≤x) (hz : z≤1/2)
    (h : x≤z+3*x/5) : False := by linarith

theorem shallow (t s z i : ℚ) (hi : i-z≤t+s) (hg : t+1≤i)
    (hs : s≤3/10) (hz : z≤1/2) : False := by linarith

theorem tailDigit (D x S : ℚ) (h : D≤2*x)
    (hs : S≤1/3) (hu : x≤S+D*(5/28)) (hx : 1≤x) : False := by linarith

theorem scaleDepth (p i s z d l : ℚ) (hp : 5≤p)
    (hd : (p-1)*d≤i+z-s) (hu : i-z-2*d≤l) :
    (p-3)*i≤(p-1)*l+(p+1)*z-2*s := by
  nlinarith [mul_le_mul_of_nonneg_left hu (show 0≤p-1 by linarith)]

theorem simple (p : ℚ) (hp : 11≤p) :
    (p-1)+2+(p-3)*(p+1)/(p*(p-1)) < 2*(p-3) := by
  have h : 0<p*(p-1) := by nlinarith
  rw [← lt_sub_iff_add_lt', div_lt_iff₀ h]
  nlinarith [mul_nonneg (show 0≤p-11 by linarith) (show 0≤p*p by nlinarith)]

#print axioms fourth
#print axioms localWidth
#print axioms monotoneStep
#print axioms costSum
#print axioms upperSum
#print axioms geom
#print axioms digit
#print axioms depthSum
#print axioms overrun
#print axioms signMismatch
#print axioms five
#print axioms shallow
#print axioms tailDigit
#print axioms scaleDepth
#print axioms simple

end LogDepth
