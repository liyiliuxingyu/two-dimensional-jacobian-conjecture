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

section SinglePrefix

theorem two_gradings (r n R p m h i j : ℤ)
    (rm : r*m=3*p-1) (rh : 3*h=r*n-1)
    (deg : 3*R=m+n) (one : r*i+h*j=0)
    (two : i+R*j=0) : p*(3*i+n*j)=0 := by
  have elim : (1+r*m)*i+(R+m*h)*j=0 := by linear_combination m*one+two
  have rel : 3*(R+m*h)=3*p*n := by linear_combination deg+m*rh+n*rm
  have e : 3*(p*(3*i+n*j))=0 := by linear_combination 3*elim-3*i*rm-j*rel
  omega

theorem model_weight (r n p m h i j k : ℤ)
    (rm : r*m=3*p-1) (rh : 3*h=r*n-1)
    (top : 3*i+n*j=m) (ord : 3*k=j+1) :
    r*i+h*j+k=p := by
  have e : 3*(r*i+h*j+k-p)=0 := by
    linear_combination r*top+j*rh+ord+rm
  omega

theorem shift_congruence {F : Type*} [CommRing F] (A B C D E L M N R : F)
    (one : N*A + C=0) (two : 2*N*B + M*A^2+2*E*A+2*D=0)
    (jet : L*B=-(R-1)*A^2) :
    L*M*C^2-2*L*E*C*N+2*L*D*N^2-2*(R-1)*C^2*N=0 := by
  have cc : C=-(N*A) := by linear_combination one
  rw [cc]
  linear_combination L*N^2*two-2*N^3*jet

theorem axial_inequality (m B W K R d e : ℤ)
    (h : W*R=K*B) (hd : d=K*(B-m)) (he : e=2*R-K)
    (hk : 0 < K) (hw : 0 < W) (hm : W < m) :
    2*d < W*e := by
  nlinarith only [h,hd,congrArg (fun z : ℤ => W*z) he,
    mul_lt_mul_of_pos_left hm hk, mul_pos hw hk]

theorem axial_next (p r m W B R : ℤ)
    (eq : r*m=W*p-1) (cover : B=W*R)
    (high : m+1 < B) (hr : 0 < r) (hw : 0 < W) :
    p < r*R := by
  by_contra! h
  have gap : 2 ≤ r*(B-m) := by
    nlinarith only [mul_le_mul_of_nonneg_left (show 2 ≤ B-m by omega) hr.le,hr]
  nlinarith only [eq,gap,congrArg (fun t : ℤ => r*t) cover,
    mul_le_mul_of_nonneg_left h hw.le]

theorem four_cycle_budget (z e b a c : ℤ) (lo : z < e) (he : e ≤ b)
    (sum : a+c ≤ z) (h₁ : 2*b ≤ 4*a) (h₂ : 2*b ≤ 4*c) : False := by omega

theorem simple_pole_factor (p b₀ b₁ d j : ℤ)
    (m : b₀*b₁=p*d+1) (lo : b₀=p*j+1) :
    b₁=p*(d-j*b₁)+1 := by
  linear_combination m-b₁*lo

theorem transposition_contradiction (p q b k : ℤ)
    (hq : 0 < q) (hp : q < p) (hb : 1 < b)
    (res : b=p*k+1) (edges : b-1 ≤ q) : False := by
  have pos : 1 ≤ k := by
    by_contra! h
    nlinarith only [mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ p by omega)
      (show k ≤ 0 by omega),res,hb]
  nlinarith only [mul_le_mul_of_nonneg_left pos (show 0 ≤ p by omega),hp,res,edges]

end SinglePrefix

section TwoMarks

theorem shift_moment {F : Type*} [CommRing F] (j R : F) :
    -2*j*(R-1)+j*(j-1)=j*(j-(2*R-1)) := by ring

theorem trace_pair {F : Type*} [CommRing F] (a b x y t : F)
    (prod : x*y=1) (sum : x+y=2*t) :
    y*(-a+b*x)^2+x*(-a+b*y)^2=2*t*(a^2+b^2)-4*a*b := by
  linear_combination ((x+y)*b^2-4*a*b)*prod+(a^2+b^2)*sum

theorem phase_quadratic {F : Type*} [CommRing F] (t c J : F)
    (circle : c^2+t^2=1) :
    t*(t*((t+c*J)^2+1)-2*(t+c*J)) =
    c^2*(t*J-c+1)*(t*J-c-1) := by
  linear_combination (t^2-c^2+2*c*t*J)*circle

theorem two_ranges :
    33/40 + (1+(99:ℚ)/70)*67/1000 < 1 ∧
    (11:ℚ)/10*(67/100)+8/31 < 1 ∧
    (619:ℚ)/1381 < (67/100)^2 ∧
    ((99:ℚ)/70)^2 > 2 ∧
    (2-(99:ℚ)/70)/4 > (381/1000)^2 ∧
    (6:ℚ) > (24494/10000)^2 ∧
    3*((24494:ℚ)/10000-99/70) > 31/10 := by norm_num

theorem parity_loss (B m R p r : ℤ)
    (rel : r*m=6*p-1) (cov : 3*R=B)
    (marks : m+2 ≤ B) (hr : 0 < r) : 2*p < r*R := by
  have h : 2 ≤ r*(B-m) := by
    nlinarith only [mul_le_mul_of_nonneg_left (show 2 ≤ B-m by omega) hr.le, hr]
  nlinarith only [h,rel,congrArg (fun z : ℤ => r*z) cov]

theorem parity_conflict (p j : ℤ) (supported : 1-6*p=2*j) : False := by omega

end TwoMarks
section RationalEnvelope

theorem dual_sign (a c B D : ℤ) (ha : 0 ≤ a) (hB : 0 < B)
    (gap : B ≤ D) (det : a*D < B*c) : a < c := by
  by_contra! h
  nlinarith only [det, mul_le_mul_of_nonneg_left gap ha,
    mul_le_mul_of_nonneg_left h hB.le]

theorem unequal_empty (a c B D : ℤ) (ha : 0 ≤ a) (hc : 0 < c)
    (hB : 0 < B) (gap : B < D) :
    D+c+(B*c-a*D) ≤ 2*c*D := by
  nlinarith only [mul_le_mul_of_nonneg_left (show B+1 ≤ D by omega) hc.le,
    mul_le_mul_of_nonneg_right (show 1 ≤ c by omega) (show 0 ≤ D by omega),
    mul_nonneg ha (show 0 ≤ D by omega)]

theorem unequal_marked (a c B D e : ℤ) (ha : 0 ≤ a) (hB : 0 < B)
    (gap : B < D) (bound : c-a ≤ e) (he : 1 ≤ e) :
    D+c+(B*c-a*D) ≤ 2*e*D := by
  have h : c+B*c-a*D ≤ (B+1)*(c-a) := by
    nlinarith only [mul_le_mul_of_nonneg_left (show B+1 ≤ D by omega) ha]
  nlinarith only [h,mul_le_mul_of_nonneg_left bound (show 0 ≤ B+1 by omega),
    mul_le_mul_of_nonneg_right (show B+1 ≤ D by omega) (show 0 ≤ e by omega),
    mul_le_mul_of_nonneg_left he (show 0 ≤ D by omega)]

theorem multipole_endpoint (s D K e l : ℤ)
    (hs : 2 ≤ s) (hD : 1 ≤ D) (he : 1 ≤ e) (hl : l ≤ e)
    (hK : K ≤ s*D+1) (gap : 2*s*e*D < D+K*e+D*l) :
    s=2 ∧ K=2*D+1 ∧ l=e ∧ (D=1 ∨ e=1) := by
  have ep : 0 ≤ e := by omega
  have dp : 0 ≤ D := by omega
  have a := mul_le_mul_of_nonneg_right hK ep
  have b := mul_le_mul_of_nonneg_left hl dp
  have ed : 0 ≤ e*D := mul_nonneg ep dp
  have red : ((s-1)*e-1)*D < e := by nlinarith only [a,b,gap]
  have small : s=2 := by
    by_contra h
    have f := mul_le_mul_of_nonneg_right (show 3 ≤ s by omega) ed
    nlinarith only [red,f,mul_le_mul_of_nonneg_right he dp,
      mul_le_mul_of_nonneg_left hD ep]
  subst s
  have near : K=2*D+1 := by
    by_contra h
    nlinarith only [mul_le_mul_of_nonneg_right (show K ≤ 2*D by omega) ep,
      gap,b,mul_le_mul_of_nonneg_right he dp]
  have top : l=e := by
    by_contra h
    nlinarith only [a,gap,mul_le_mul_of_nonneg_left (show l ≤ e-1 by omega) dp,
      mul_le_mul_of_nonneg_left hD ep]
  refine ⟨rfl,near,top,?_⟩
  by_cases h : D=1
  · exact Or.inl h
  · right
    by_contra hh
    nlinarith only [red, mul_le_mul_of_nonneg_left (show 2 ≤ D by omega)
      (show 0 ≤ e-1 by omega),show 2 ≤ e by omega]

theorem singlepole_endpoint (k K D l e b M : ℤ)
    (hK : 2 ≤ K) (hk : K ≤ k) (hd : k ≤ D) (hl : l ≤ e)
    (he : 1 ≤ e) (hb : 0 ≤ b) (hm : 0 < M)
    (low : D*(k-K)*M ≤ k*b)
    (up : 2*(K-1)*e*b < (D+K*e+D*l-2*e*D)*M) :
    k=K ∧ l=e := by
  have dp : 0 ≤ D := by omega
  have ep : 0 ≤ e := by omega
  have lhs : K ≤ 2*(K-1)*e := by
    nlinarith only [hK,mul_le_mul_of_nonneg_left he (show 0 ≤ K-1 by omega)]
  have rightpos : 0 < D+K*e+D*l-2*e*D := by
    by_contra! zz
    nlinarith only [up,mul_nonpos_of_nonpos_of_nonneg zz hm.le,
      mul_nonneg (show 0 ≤ 2*(K-1)*e by omega) hb]
  have eql : l=e := by
    by_contra h
    nlinarith only [rightpos,mul_le_mul_of_nonneg_left (show l ≤ e-1 by omega) dp,
      mul_le_mul_of_nonneg_right (show K ≤ D by omega) ep]
  have right : D+K*e+D*l-2*e*D ≤ K := by
    nlinarith only [mul_le_mul_of_nonneg_left hl dp,
      mul_le_mul_of_nonneg_right (show K ≤ D by omega) (show 0 ≤ e-1 by omega)]
  have small : b < M := by
    by_contra! h
    nlinarith only [up,mul_le_mul_of_nonneg_right lhs hb,
      mul_le_mul_of_nonneg_right right hm.le,
      mul_le_mul_of_nonneg_left h (show 0 ≤ K by omega)]
  refine ⟨?_,eql⟩
  by_contra h
  have larger : k ≤ D*(k-K) := by
    nlinarith only [hd,mul_le_mul_of_nonneg_left (show 1 ≤ k-K by omega) dp]
  nlinarith only [low,mul_le_mul_of_nonneg_right larger hm.le,
    mul_lt_mul_of_pos_left small (show 0 < k by omega)]

theorem two_bad_orders (k D : ℤ) (lo : 2 ≤ k) (div : k ∣ D) :
    ¬ D ∣ k+1 ∧ ¬ D ∣ k-1 := by
  have bad (h : k ∣ 1) : False := by
    have e := Int.le_of_dvd (show (0:ℤ) < 1 by decide) h
    omega
  constructor
  · intro h
    have hh : k ∣ k+1 := dvd_trans div h
    apply bad
    simpa using (dvd_sub hh (dvd_refl k))
  · intro h
    have hh : k ∣ k-1 := dvd_trans div h
    apply bad
    simpa using (dvd_sub (dvd_refl k) hh)

end RationalEnvelope
section LineFamilies

theorem homogeneous_wronskian {F : Type*} [CommRing F]
    (B C Bu Bv Cu Cv U V n : F)
    (hb : U*Bu+V*Bv=n*B) (hc : U*Cu+V*Cv=n*C) :
    V*(Bu*Cv-Bv*Cu)=n*(Bu*C-B*Cu) := by
  linear_combination Bu*hc-Cu*hb

theorem linear_chart {F : Type*} [CommRing F] (A B C u v w X Y J : F)
    (eq : A+B*X+C*Y=0) (tangent : u+v*X+w*Y=J) :
    (v*C-B*w)*X=C*(J-u)+w*A ∧
    (v*C-B*w)*Y= -B*(J-u)-v*A := by
  constructor
  · linear_combination C*tangent-w*eq
  · linear_combination v*eq-B*tangent

theorem local_derivative_power (a j m : ℤ)
    (ord : m*j=a) (pos : 1 ≤ j) : (m-1)*j ≤ a-1 := by
  nlinarith only [ord,pos]

theorem degree_surplus (n r d t : ℤ)
    (h : r ≤ n-2) (hn : r ≠ n-2) (hd : 0 < d)
    (root : t ≤ n-1) :
    2*d-2 < (2*n-2-r-t)*d := by
  nlinarith only [mul_le_mul_of_nonneg_right
    (show 2 ≤ 2*n-2-r-t by omega) hd.le,hd]

theorem pencil_ramification (n k₁ k₂ : ℤ)
    (h : 2*n-2=k₁+k₂) (h₁ : k₁ ≤ n-1) (h₂ : k₂ ≤ n-1) :
    k₁=n-1 ∧ k₂=n-1 := by omega

end LineFamilies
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
#print axioms two_gradings
#print axioms model_weight
#print axioms shift_congruence
#print axioms axial_inequality
#print axioms axial_next
#print axioms four_cycle_budget
#print axioms simple_pole_factor
#print axioms transposition_contradiction
#print axioms shift_moment
#print axioms trace_pair
#print axioms phase_quadratic
#print axioms two_ranges
#print axioms parity_loss
#print axioms parity_conflict
#print axioms dual_sign
#print axioms unequal_empty
#print axioms unequal_marked
#print axioms multipole_endpoint
#print axioms singlepole_endpoint
#print axioms two_bad_orders
#print axioms homogeneous_wronskian
#print axioms linear_chart
#print axioms local_derivative_power
#print axioms degree_surplus
#print axioms pencil_ramification

end ProjectionGap
