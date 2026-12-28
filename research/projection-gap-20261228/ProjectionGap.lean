import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.GroupWithZero.Units.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum

namespace ProjectionGap

theorem projection_comparison (p r m W H j a : ℤ)
    (hr : 0 < r) (hw : 0 < W) (rel : m * r + 1 = W * p)
    (small : W * j < H + r) (bound : p * H ≤ r * a + j) :
    m * H ≤ W * a := by
  by_contra! neg
  have bad : W * a + 1 ≤ m * H := by omega
  have hh := congrArg (fun s : ℤ => s * H) rel
  nlinarith only [hh, small, mul_le_mul_of_nonneg_left bound hw.le,
    mul_le_mul_of_nonneg_left bad hr.le]

theorem weight_cost (p r m W H j a u k : ℤ)
    (hr : 0 < r) (hw : 0 < W) (rel : m * r + 1 = W * p)
    (step : m * H = W * k + u) (ha : a ≤ k)
    (bound : p * H ≤ r * a + j) :
    H + r * u ≤ W * j := by
  nlinarith only [congrArg (fun s : ℤ => s * H) rel,
    congrArg (fun s : ℤ => r * s) step, mul_le_mul_of_nonneg_left bound hw.le,
    mul_le_mul_of_nonneg_left ha (mul_nonneg hr.le hw.le)]

theorem weight_converse (p r m W H j u k : ℤ)
    (hw : 0 < W) (rel : m * r + 1 = W * p)
    (step : m * H = W * k + u) (budget : H + r * u ≤ W * j) :
    p * H ≤ r * k + j := by
  apply le_of_mul_le_mul_left _ hw
  nlinarith only [congrArg (fun s : ℤ => s * H) rel,
    congrArg (fun s : ℤ => r * s) step, budget]

theorem sum_comparison (W H m t n z L a b c B D : ℤ)
    (w : 0 < W) (ht : 0 < t) (hn : 0 ≤ n) (hz : 0 ≤ z)
    (mass : B = m * t + L * n + z)
    (ha : m * H ≤ W * a) (hb : L * H ≤ W * b) (hc : H ≤ W * c)
    (deg : a * t + b * n + c * z ≤ D) :
    B * H ≤ W * D ∧ (B * H = W * D → m * H = W * a) := by
  rw [mass]
  have h : (m * t + L * n + z) * H + (W * a - m * H) * t ≤ W * D := by
    nlinarith only [mul_le_mul_of_nonneg_right hb hn, mul_le_mul_of_nonneg_right hc hz,
      mul_le_mul_of_nonneg_left deg w.le]
  constructor
  · linarith only [h, mul_nonneg (sub_nonneg.mpr ha) ht.le]
  · intro equal
    by_contra ne
    linarith only [h, equal, mul_pos (sub_pos.mpr (lt_of_le_of_ne ha ne)) ht]

theorem rounded_multiple (m W H a : ℤ) (eq : m * H = W * a)
    (g : IsCoprime m W) : W ∣ H := by
  obtain ⟨x,y,h⟩ := g
  refine ⟨x*a+y*H, ?_⟩
  linear_combination x * eq - H * h

theorem single_cost (q W r H : ℤ) (rel : W * q = r + 1)
    (big : 1 < H) : W * q < H + r := by omega

theorem tail_comparison (W a k q : ℤ) (hw : 3 ≤ W) (ha : 3 ≤ a)
    (hq : 2 ≤ q) (bound : k * q ≤ (W+1)*q - 1 + a) :
    k ≤ W * (a-1) := by
  by_contra! h
  have hh : W * (a-1) + 1 ≤ k := by omega
  have hp : 0 ≤ q := by omega
  have e : W * (a-1) + 1 ≥ W+1+(a-1) := by nlinarith
  have x := mul_le_mul_of_nonneg_right (le_trans e hh) hp
  nlinarith only [x,bound,ha,mul_nonneg (show 0 ≤ a-1 by omega) (show 0 ≤ q-2 by omega)]

theorem tail_degree (W a k B D : ℤ) (hD : 0 ≤ D)
    (ha : 2 ≤ a) (deg : W * D ≤ B) (hk : k ≤ W * (a-1)) :
    k * D - a * B ≤ -B := by
  nlinarith only [mul_le_mul_of_nonneg_right hk hD,
    mul_le_mul_of_nonneg_right deg (show 0 ≤ a-1 by omega)]

section Bracket

variable {R : Type*} [CommRing R] (B : R → R → R)

/-- The first slot obeys Leibniz. -/
theorem bracket_power (mul₁ : ∀ r s t, B (r*s) t = r*B s t + s*B r t)
    (g z : R) (n : ℕ) :
    B (g^(n+1)) z = (n+1 : R) * g^n * B g z := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ g (n+1), mul₁, ih, pow_succ g n]
    push_cast
    ring

/-- The right slot is unchanged by adding an element of the scalar field. -/
theorem power_divides_bracket
    (mul₁ : ∀ r s t, B (r*s) t = r*B s t + s*B r t)
    (mul₂ : ∀ r s t, B r (s*t) = s*B r t + t*B r s)
    (g b h a : R) (k : ℕ)
    (alt : B g g = 0)
    (shift : ∀ r s, B r (a+s) = B r s) :
    g^(k+1) ∣ B (g^(k+1)*b) (a+g*h) := by
  rw [shift, mul₁, bracket_power B mul₁, mul₂ g, alt]
  refine ⟨B b (g*h) + b * (k+1:R) * B g h, ?_⟩
  rw [pow_succ]
  ring

theorem bracket_product (z s j q f t psi : R)
    (sum : t*j + f = 1) (prod : z*f + s*j = -(q*psi)*j) :
    z = (z*t-q*psi-s)*j := by
  linear_combination prod - z * sum

theorem quotient_unit [IsDomain R] (z j h : R) (nz : z ≠ 0)
    (fact : z = h*j) (div : z ∣ j) :
    ∃ c : R, IsUnit c ∧ j = c*z := by
  obtain ⟨c, rfl⟩ := div
  have hh : z * (h*c) = z * 1 := by
    calc z * (h*c) = h*(z*c) := by ring
         _ = z * 1 := by rw [← fact, mul_one]
  have e := mul_left_cancel₀ nz hh
  exact ⟨c, ⟨⟨c,h,(mul_comm c h).trans e,e⟩, rfl⟩, mul_comm z c⟩

end Bracket

theorem terminal_degree_impossible (p q k : ℤ) (hp : 0 < p)
    (bound : k ≤ 1+q-1) (exactDegree : k = p+q-1+1) : False := by omega

theorem index_change (p r m W H a k : ℤ)
    (rel : W * p - m * r = 1) (wt : k = p*H-r*a) :
    m*k = p*(m*H-W*a)+a ∧ W*k = r*(m*H-W*a)+H := by
  rw [wt]
  constructor
  · linear_combination a * rel
  · linear_combination H * rel

theorem inverse_index (m W p r k e : ℤ)
    (rel : W*p-m*r=1) :
    p*(W*k-r*e)-r*(m*k-p*e)=k ∧ m*(W*k-r*e)-W*(m*k-p*e)=e := by
  constructor
  · linear_combination k * rel
  · linear_combination e * rel

theorem index_bounds (m p k e a : ℤ)
    (mp : 0 < m) (pp : 0 < p) (kp : 0 < k) (kp' : k ≤ p)
    (low : 0 ≤ a) (high : a < m) (eq : m*k = p*e+a) :
    1 ≤ e ∧ e ≤ m ∧ (k-1)*m < p*e ∧ p*e ≤ k*m := by
  constructor
  · by_contra! neg
    have h : e ≤ 0 := by omega
    nlinarith
  constructor
  · by_contra! neg
    nlinarith
  constructor <;> linarith

theorem height_bounds (m W H e a : ℤ)
    (mp : 0 < m) (wp : 0 < W) (hp : 1 ≤ e) (hm : e ≤ m)
    (low : 0 ≤ a) (high : a < m) (eq : m*H = e+W*a) :
    1 ≤ H ∧ H ≤ W := by
  have lo : a ≤ m-1 := by omega
  constructor
  · by_contra! neg
    have h : H ≤ 0 := by omega
    nlinarith
  · by_contra! neg
    nlinarith

theorem carry_digit (m p e f i j k a b c : ℤ)
    (ha : m*i=p*e+a) (hb : m*j=p*f+b) (hc : m*k=p*(e+f)+c) :
    a+b=m*(i+j-k)+c := by
  linear_combination -ha - hb + hc

theorem double_parameters (h : ℤ) :
    let p := 5*h-3
    let q := 2*h-1
    let r := 3*h-2
    5*q=2*p+1 ∧ 3*p-5*r=1 ∧ p+q=7*h-4 ∧ 2*p-q=2*r+q := by
  dsimp
  constructor <;> [ring; exact ⟨by ring, by ring, by ring⟩]

theorem count_gap (B t n D : ℤ)
    (mass : B = 5*t+n) (small : 3*D ≤ 2*B)
    (large : 3*t+n ≤ D) (div : 3 ∣ B) :
    n ≤ t ∧ 3 ∣ t-n := by omega

theorem equal_rank_count (B t D : ℤ)
    (mass : B = 6*t) (small : 3*D ≤ 2*B)
    (large : 4*t ≤ D) : D=4*t := by omega

theorem branch_degree (t n k : ℤ)
    (hn : 1 ≤ n) (hk : 0 ≤ k) (equal : t = n + 3*k)
    (ram : 2*n+4*k-1 ≤ t) :
    t = 1 ∧ n = 1 ∧ k = 0 := by omega

section Reduction
variable {R : Type*} [CommRing R]

theorem reduced_factor (Z lam U B C L : R)
    (prod : L*B = Z-lam + U*(L*C)) :
    Z-lam = L*(B-U*C) := by
  linear_combination -prod

theorem initial_cross (s n p ds dn dp : R) :
    2*(5*s^4*ds*n+s^5*dn)*(s^3*n*p)
    -3*(s^5*n)*(3*s^2*ds*n*p+s^3*dn*p+s^3*n*dp)
    = (s^5*n)*(s^2*(ds*n*p-s*dn*p-3*s*n*dp)) := by ring

theorem leading_interpolation (s n p : R) :
    (s^3*n*p)^7=(s^5*n)^4*(s*n^3*p^7) := by ring

theorem quadratic_weight (h i a b : ℤ) :
    i+h*(a+2)+(2*h-1)*b=i+1+h*a+(2*h-1)*(b+1) := by ring
end Reduction

section Fibres

theorem scale_identity (p r W m H a : ℤ) (rel : W*p=m*r+1) :
    m*(p*H-r*a) = p*(m*H-W*a)+a := by
  linear_combination a*rel

theorem positive_small_disk (m p e j k a : ℤ)
    (hm : 0 < m) (b : k ≤ j) (ha : 0 ≤ a)
    (rel : m*k=p*e+a) : p*e ≤ m*j := by
  linarith [mul_le_mul_of_nonneg_left b hm.le]

theorem pole_coefficient (m p e k a j b : ℤ)
    (hm : 0 < m) (he : m*k=p*e+a) (hb : m*j=p*e+b)
    (ha : 0 ≤ a) (h₁ : k ≤ j) (h₂ : b < m) : k=j ∧ a=b := by
  have h : j ≤ k := by
    by_contra! hlt
    have step : k+1 ≤ j := by omega
    linarith [mul_le_mul_of_nonneg_left step hm.le]
  have h' : k=j := by omega
  subst j
  exact ⟨rfl, by linarith⟩

theorem end_term_V (p m q d k a H W : ℤ)
    (hm : 0<m) (hs : 1<m)
    (rel : m*q=p*d+1) (eq : m*k=p*d+a)
    (shape : m*H-W*a=d) (ha : 0 ≤ a) (b : k ≤ q) (hd : 0<d) (hdm : d<m) :
    a=1 ∧ k=q := by
  have h : 0<a := by
    by_contra! h0
    have : a=0 := by omega
    subst a
    simp only [mul_zero, sub_zero] at shape
    by_cases hH : H ≤ 0
    · linarith [mul_le_mul_of_nonneg_left hH hm.le]
    · have hH' : 1 ≤ H := by omega
      linarith [mul_le_mul_of_nonneg_left hH' hm.le]
  have ⟨e₁,e₂⟩ := pole_coefficient m p d k a q 1 hm eq rel h.le b hs
  exact ⟨e₂,e₁⟩

theorem small_disk_rounding (p m e k j a : ℤ)
    (hm : 0<m) (h : m*k=p*e+a) (ha : 0 ≤ a)
    (b : m*j ≤ p*e+(m-1)) : j≤k := by
  by_contra! hlt
  have step : k+1 ≤ j := by omega
  linarith [mul_le_mul_of_nonneg_left step hm.le]

theorem genus_comparison (p q m d t R U V Z : ℤ)
    (deg : q*m=p*d+1)
    (u : U=p*R-t*q*m-m*t)
    (v : V=q*R-t*q*m-(d+1)*t)
    (z : Z=R-(m+d+1)*t) :
    U=p*Z+(p-1)*(m+1)*t ∧ V=q*Z+(q-1)*(d+1)*t := by
  constructor
  · linear_combination u-p*z-t*deg
  · linear_combination v-q*z

theorem carry_exponent (m p e f i j k a b c : ℤ)
    (e₁ : m*i=p*e+a) (e₂ : m*j=p*f+b) (e₃ : m*k=p*(e+f)+c) :
    a+b=c+m*(i+j-k) := by
  linear_combination -e₁-e₂+e₃

theorem prefix_equality (t n k b i : ℤ)
    (rel : t=n+3*k) (edge : 3*b=5*t+n)
    (low : 4*t ≤ i) (high : i ≤ 2*b) (hk : 0 ≤ k) :
    t=n ∧ k=0 := by omega

end Fibres

section Tangents

theorem tangent_jacobian (f w g u v x y : ℤ) :
    (u + f*x)*(w*v + (w*f + g)*y) -
    (v + f*y)*(w*u + (w*f + g)*x) = g*(u*y-v*x) := by ring

theorem right_inverse (a b c d i j s t : ℤ)
    (e : a*i+b*s=1) (h : a*j+b*t=0)
    (p : c*i+d*s=0) (q : c*j+d*t=1) :
    (a*d-b*c)*(i*t-j*s)=1 := by
  calc
    _ = (a*i+b*s)*(c*j+d*t)-(a*j+b*t)*(c*i+d*s) := by ring
    _ = 1 := by rw [e,h,p,q]; norm_num

theorem nonconstant_residue (a b c d n : ℤ)
    (det : a*d-b*c ≠ 0) (res : n*c=(n+1)*a) :
    n*d ≠ (n+1)*b := by
  intro bd
  have eq₁ : n*(a*d-b*c)=0 := by linear_combination a*bd-b*res
  have eq₂ : (n+1)*(a*d-b*c)=0 := by linear_combination d*(-res)+c*bd
  apply det
  linear_combination eq₂-eq₁

theorem edge_resonance (k a c s : ℤ) (hk : 0 < k)
    (limit : k*c ≤ (k+1)*a)
    (one : (k+1)*s=c ∨ (k+1)*s=a+s ∧ (k+1)*s ≤ c ∨
           a+s=c ∧ c ≤ (k+1)*s) :
    (k+1)*s=c ∧ k*s ≤ a := by
  rcases one with left | ⟨same,low⟩ | ⟨same,low⟩
  · refine ⟨left, ?_⟩
    apply le_of_mul_le_mul_left _ (by omega : 0 < k+1)
    nlinarith only [limit, congrArg (fun z : ℤ => k*z) left]
  · constructor
    · apply le_antisymm low
      apply le_of_mul_le_mul_left _ hk
      nlinarith only [limit, congrArg (fun z : ℤ => (k+1)*z) same]
    · linarith
  · have b : k*s ≤ a := by nlinarith only [limit,congrArg (fun z : ℤ => k*z) same]
    exact ⟨by nlinarith only [same,low,b], b⟩

theorem gradient_cost (n a B : ℤ) (hn : 0 < n)
    (ha : n+1 ≤ a) (hb : n ≤ B) :
    n*(a+B+1) ≤ 2*a*B := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr (show n ≤ a by omega)) (sub_nonneg.mpr hb),
    mul_le_mul ha hb hn.le (by omega : 0 ≤ a)]

theorem sweep_exclusion (n a B M H : ℤ) (hn : 0 < n) (hm : 0 < M)
    (ha : n+1 ≤ a) (hb : n ≤ B)
    (divisors : a*B*M ≤ n*H)
    (jac : 2*H+2 ≤ (a+B+1)*M) : False := by
  nlinarith only [mul_le_mul_of_nonneg_right (gradient_cost n a B hn ha hb) hm.le,
    divisors, mul_le_mul_of_nonneg_left jac hn.le, hn]

end Tangents

section AllIndices

theorem high_index_comparison (n a B D V N : ℤ)
    (hn : 0 < n) (ha : 0 < a) (hb : 0 < B)
    (hd : n*D ≤ B) (hv : 1 ≤ V) (low : 1 ≤ D)
    (rel : N=a*D-B*V) : n*(a+B+N) ≤ 2*a*B := by
  have h1 : n ≤ B := by nlinarith only [mul_le_mul_of_nonneg_left low hn.le,hd]
  have h2 : B+N ≤ a*D := by nlinarith only [rel,mul_le_mul_of_nonneg_left hv hb.le]
  nlinarith only [mul_le_mul_of_nonneg_left h1 ha.le, mul_le_mul_of_nonneg_left h2 hn.le,
    mul_le_mul_of_nonneg_left hd ha.le]

theorem critical_fibres (r m n : ℤ)
    (h : m+n ≤ r-1) (hm : r ≤ 2*m) (hn : r ≤ 2*n) : False := by omega

theorem final_endpoint (n K B L s D : ℤ)
    (hk : 2 ≤ K) (hkn : K ≤ n) (hs : 0 ≤ s)
    (hD : 1 ≤ D) (hL : D ≤ L)
    (hb : B=n*L+s)
    (hd : K*(2*(B-(K-1)*L)-1-D) < B) :
    K=n ∧ B=n*L ∧ D=L := by
  let T := (n-K)*L+s
  have hL1 : 1 ≤ L := by omega
  have hnk : 0 ≤ n-K := by omega
  have ht : 0 ≤ T := add_nonneg (mul_nonneg hnk (by omega : 0 ≤ L)) hs
  have he : K*(2*(B-(K-1)*L)-1-D)-B =
      (2*K-1)*T+K*(L-D-1) := by
    unfold T
    rw [hb]
    ring
  have hp : 0 ≤ (2*K-1)*T := mul_nonneg (by omega) ht
  have ee : D=L := by
    by_contra bad
    have hq : 0 ≤ K*(L-D-1) := mul_nonneg (by omega) (by omega)
    linarith only [he,hp,hq,hd]
  have hz : T=0 := by
    by_contra bad
    have hq := mul_le_mul_of_nonneg_left (show 1 ≤ T by omega) (show 0 ≤ 2*K-1 by omega)
    rw [ee] at he hd
    nlinarith only [he,hd,hq,hk]
  have ht2 : n-K ≤ (n-K)*L := by nlinarith only [mul_le_mul_of_nonneg_left hL1 hnk]
  unfold T at hz
  exact ⟨by omega,by omega,ee⟩

theorem final_divisibility (n a D L : ℤ)
    (hn : 2 ≤ n) (ha : 0 < a) (hl : 1 ≤ L)
    (rel : D=n*L+L) (ha₁ : n ∣ a)
    (ha₂ : a*L ∣ a) (ha₃ : a*L ∣ D) : False := by
  have le : a*L ≤ a := Int.le_of_dvd ha ha₂
  have eq : L=1 := by
    by_contra bad
    nlinarith only [mul_le_mul_of_nonneg_left (show 2 ≤ L by omega) ha.le, le,ha]
  rw [eq,mul_one] at ha₃
  rw [eq,mul_one] at rel
  have one : n ∣ 1 := by
    have d := dvd_sub (dvd_trans ha₁ ha₃) (dvd_refl n)
    rw [rel,add_sub_cancel_left] at d
    exact d
  have neg := Int.le_of_dvd (by decide : (0:ℤ)<1) one
  omega

end AllIndices

#print axioms projection_comparison
#print axioms weight_cost
#print axioms weight_converse
#print axioms sum_comparison
#print axioms rounded_multiple
#print axioms single_cost
#print axioms tail_comparison
#print axioms tail_degree
#print axioms bracket_power
#print axioms power_divides_bracket
#print axioms bracket_product
#print axioms quotient_unit
#print axioms terminal_degree_impossible
#print axioms index_change
#print axioms inverse_index
#print axioms index_bounds
#print axioms height_bounds
#print axioms carry_digit
#print axioms double_parameters
#print axioms count_gap
#print axioms equal_rank_count
#print axioms branch_degree
#print axioms reduced_factor
#print axioms initial_cross
#print axioms leading_interpolation
#print axioms quadratic_weight
#print axioms scale_identity
#print axioms positive_small_disk
#print axioms pole_coefficient
#print axioms end_term_V
#print axioms small_disk_rounding
#print axioms genus_comparison
#print axioms carry_exponent
#print axioms prefix_equality
#print axioms tangent_jacobian
#print axioms right_inverse
#print axioms nonconstant_residue
#print axioms edge_resonance
#print axioms gradient_cost
#print axioms sweep_exclusion
#print axioms high_index_comparison
#print axioms critical_fibres
#print axioms final_endpoint
#print axioms final_divisibility

end ProjectionGap
