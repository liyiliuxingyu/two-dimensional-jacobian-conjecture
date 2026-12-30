import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Polynomial

noncomputable section
namespace PlaneCriterion

set_option maxHeartbeats 1200000

variable {K : Type*} [Field K]

def Equation (c : K) (B p : K[X]) : Prop :=
  c ≠ 0 ∧ B.coeff 0 = 0 ∧ p.coeff 0 = -4 ∧
    p * (p - 2 * X * derivative p) =
    (6 * X * B^2 - 4) * p - 3 * X^2 * B^4 + 12 * X * B^2 - 48 * C c * X

structure Data (c : K) (B p : K[X]) where
  F : K[X]
  v : K[X]
  e : K[X]
  h1 : p - 2 * X * derivative p = 6 * X * B^2 - 4 - 3 * X * derivative F
  h2 : derivative F * p = X * B^4 - 4 * B^2 + 16 * C c
  h3 : X * derivative v = -2 * B
  h4 : X * derivative e = X * derivative F * v - 2 * X * B^3 + 4 * B

theorem primitive [CharZero K] (f : K[X]) : ∃ g : K[X], derivative g = f := by
  induction f using Polynomial.induction_on' with
  | add a b ha hb =>
    obtain ⟨u, hu⟩ := ha
    obtain ⟨v, hv⟩ := hb
    exact ⟨u+v, by rw [map_add, hu, hv]⟩
  | monomial n a =>
    refine ⟨C (a / ((n+1 : ℕ) : K)) * X^(n+1), ?_⟩
    have hn : ((n+1 : ℕ) : K) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.succ_ne_zero _)
    rw [derivative_C_mul_X_pow, div_mul_cancel₀ _ hn, Nat.add_sub_cancel, C_mul_X_pow_eq_monomial]

theorem recover [CharZero K] {c : K} {B p : K[X]} (h : Equation c B p) :
    Nonempty (Data c B p) := by
  obtain ⟨_, hb, hp, he⟩ := h
  obtain ⟨b, hb'⟩ := X_dvd_iff.mpr hb
  have hpa : X * p.divX + -4 = p := by
    simpa only [hp, map_neg, map_ofNat] using X_mul_divX_add p
  have h3 : (3 : K[X]) ≠ 0 := by norm_num
  have hu : IsUnit (3 : K[X]) := by
    simpa only [map_ofNat] using (isUnit_iff_ne_zero.mpr (by norm_num : (3:K) ≠ 0)).map (C : K →+* K[X])
  obtain ⟨d,hd⟩ := (hu.dvd : (3 : K[X]) ∣ (6*B^2 - p.divX + 2 * derivative p))
  obtain ⟨F,hF⟩ := primitive d
  obtain ⟨v,hv⟩ := primitive (-2 * b)
  obtain ⟨e,he'⟩ := primitive (derivative F * v - 2 * B^3 + 4 * b)
  have h1 : p - 2 * X * derivative p = 6 * X * B^2 - 4 - 3 * X * derivative F := by
    rw [hF]
    linear_combination -hpa - X * hd
  refine ⟨⟨F,v,e,h1,?_,?_,?_⟩⟩
  · apply mul_left_cancel₀ (mul_ne_zero h3 (X_ne_zero : (X:K[X]) ≠ 0))
    linear_combination p * h1 - he
  · rw [hv,hb']
    ring
  · rw [he',hb']
    ring

section Differential
variable {R : Type*} [CommRing R] [Algebra K R]

theorem chain (D : Derivation K R R) (w : R) (f : K[X]) :
    D (aeval w f) = aeval w (derivative f) * D w := by
  induction f using Polynomial.induction_on with
  | C x => rw [aeval_C, D.map_algebraMap, derivative_C, map_zero, zero_mul]
  | add a b ha hb => rw [map_add, map_add, ha, hb, map_add, map_add, add_mul]
  | monomial n a h =>
    rw [pow_succ, ← mul_assoc, derivative_mul, derivative_X, map_add, map_mul (aeval w) _ X,
      aeval_X, D.leibniz, h, smul_eq_mul, smul_eq_mul]
    simp only [map_mul, map_one, aeval_X]
    ring

end Differential

section Algebra
variable {R : Type*} [CommRing R]

def rad (k t y : R) : R := k + t^2 * (1 + t^2 * y)
def cur (c t y : R) : R := c * (1 + t^2 * y)^2 + y
def lin (c t y g r f B : R) : R := -4*c*(1+t^2*y) - g*(r*f-4*t*B+r*B^2)

theorem firstId (c k t y : R) (hc : c*k=1) :
    c * rad k t y ^ 2 - cur c t y * t^4 - t^2 = rad k t y := by
  unfold rad cur
  linear_combination (k+2*t^2*(1+t^2*y)) * hc

theorem clear (c k t y r g w m f B p : R)
    (hc : c*k=1) (hr : r=rad k t y) (hg : g=cur c t y)
    (hw : w= -r^2 * g) (hm : m=2*t-r*B) (hp : w*f+ -4=p) :
    r * lin c t y g r f B = p + -g*m^2 := by
  unfold lin
  rw [← hp, hw, hm, hr, hg]
  unfold rad cur
  linear_combination (-4*(1+t^2*y)) * hc

theorem finish (t c w r g m a B p d h v u e : R)
    (h1 : p-2*w*d = 6*w*B^2-4-3*w*h)
    (h2 : h*p = w*B^4-4*B^2+16*c)
    (h3 : w*u = -2*B)
    (h4 : w*e = w*h*v - 2*w*B^3 + 4*B)
    (hw : w= -r^2*g) (ha : a= -g*m^2) (hm : m=2*t-r*B)
    (hc : c*r^2-g*t^4-t^2=r) :
    4*w*m*(r^2*(h*v-e-u*a)+r*m*(h-d)) +
      (2*r^3*h+2*r*m^2)*(p+a) = r^2*32 := by
  calc
    _ = 8*m*r^2*(w*B^3-2*B+B*a) + 2*r*m^2*(6*w*B^2-4) +
        2*r^3*(w*B^4-4*B^2+16*c) + 2*r*m^2*a +
        2*r*h*(r^2*a-w*m^2) := by
      linear_combination 2*r*m^2*h1 + 2*r^3*h2 - 4*m*r^2*a*h3 - 4*m*r^2*h4
    _ = r^2*32 := by
      rw [hw, ha, hm]
      linear_combination 32*r*hc

theorem diff (r m p a l dr dm dp da dl : R) (hl : r*l=p+a)
    (hdl : dr*l+r*dl=dp+da) :
    r^2*(dm*l+m*dl)=(r*dm-m*dr)*(p+a)+r*m*(dp+da) := by
  rw [← hl, ← hdl]
  ring

theorem wedge (r m p a w h d e v u w₁ w₂ a₁ a₂ b₁ b₂ j₁ j₂ : R)
    (hw : w₁*a₂-w₂*a₁=4*w*m) (hb : w₁*b₂-w₂*b₁=2*r^3)
    (ha : a₁*b₂-a₂*b₁=2*r*m^2)
    (h1 : r^2*j₁ = r^2*(e*w₁+u*w₁*a+v*a₁)+b₁*(p+a)+r*m*(d*w₁+a₁))
    (h2 : r^2*j₂ = r^2*(e*w₂+u*w₂*a+v*a₂)+b₂*(p+a)+r*m*(d*w₂+a₂)) :
    r^2*((h*w₁+a₁)*j₂-(h*w₂+a₂)*j₁) =
        4*w*m*(r^2*(h*v-e-u*a)+r*m*(h-d)) +
        (2*r^3*h+2*r*m^2)*(p+a) := by
  linear_combination (h*w₁+a₁)*h2 - (h*w₂+a₂)*h1 +
    (r^2*(h*v-e-u*a)+r*m*(h-d))*hw + h*(p+a)*hb + (p+a)*ha

end Algebra

abbrev Plane (K : Type*) [Field K] := MvPolynomial Bool K
abbrev T : Plane K := MvPolynomial.X false
abbrev Y : Plane K := MvPolynomial.X true
abbrev dt : Derivation K (Plane K) (Plane K) := MvPolynomial.pderiv false
abbrev dy : Derivation K (Plane K) (Plane K) := MvPolynomial.pderiv true

def jac (f g : Plane K) := dt f * dy g - dy f * dt g
def edge (D : Derivation K (Plane K) (Plane K)) (r m : Plane K) := r * D m - m * D r

theorem rad_ne (k : K) (hk : k ≠ 0) :
    rad (algebraMap K (Plane K) k) T Y ≠ 0 := by
  intro h
  have he := congrArg (MvPolynomial.aeval (R := K) (fun _ : Bool => (0:K))) h
  unfold rad T Y at he
  simp only [map_add, map_zero, map_one, map_mul, map_pow, MvPolynomial.aeval_X,
    AlgHom.commutes] at he
  exact hk (by simpa using he)

theorem detBase (k c r g w : Plane K)
    (hck : c*k=1) (hk : dt k=0) (hk' : dy k=0) (hc : dt c=0) (hc' : dy c=0)
    (hr : r=rad k T Y) (hg : g=cur c T Y) (hw : w= -r^2*g) :
    dt w * (-2*T*dy r) -
      dy w * (2*(r - T*dt r)) = 2*r^3 := by
  have hT : dt (T : Plane K) = 1 := MvPolynomial.pderiv_X_self _
  have hY : dy (Y : Plane K) = 1 := MvPolynomial.pderiv_X_self _
  have hTY : dt (Y : Plane K) = 0 := MvPolynomial.pderiv_X_of_ne (by decide)
  have hYT : dy (T : Plane K) = 0 := MvPolynomial.pderiv_X_of_ne (by decide)
  rw [hw, hr, hg]
  unfold rad cur
  simp only [map_neg, map_add, Derivation.map_one_eq_zero, Derivation.leibniz,
    Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul, hk,hk',hc,hc',hT,hY,hTY,hYT]
  norm_num
  linear_combination 4*T^2*(1+T^2*Y)*(k+T^4*Y+T^2)^2*hck

theorem detEdge (k c r g w m : Plane K) (B : K[X])
    (hck : c*k=1) (hk : dt k=0) (hk' : dy k=0) (hc : dt c=0) (hc' : dy c=0)
    (hr : r=rad k T Y) (hg : g=cur c T Y) (hw : w= -r^2*g)
    (hm : m=2*T-r*aeval w B) :
    dt w * edge dy r m - dy w * edge dt r m = 2*r^3 := by
  have hT : dt (T : Plane K) = 1 := MvPolynomial.pderiv_X_self _
  have hYT : dy (T : Plane K) = 0 := MvPolynomial.pderiv_X_of_ne (by decide)
  have ht : dt (2:Plane K) = 0 := dt.map_natCast 2
  have hy : dy (2:Plane K) = 0 := dy.map_natCast 2
  unfold edge
  rw [hm]
  rw [map_sub, map_sub, dy.leibniz, dy.leibniz, dt.leibniz, dt.leibniz,
    chain dy w B, chain dt w B, hy, ht, hT, hYT]
  simp only [smul_eq_mul]
  linear_combination detBase k c r g w hck hk hk' hc hc' hr hg hw

theorem diffA (r m g w a : Plane K) (D : Derivation K (Plane K) (Plane K))
    (hw : w= -r^2*g) (ha : a= -g*m^2) :
    r^2 * D a = m^2 * D w - 2*r*g*m*edge D r m := by
  rw [ha,hw]
  unfold edge
  simp only [map_neg, Derivation.leibniz, Derivation.leibniz_pow, smul_eq_mul, nsmul_eq_mul]
  norm_num
  ring

theorem both (r m g w a : Plane K) (hr : r ≠ 0) (hw : w= -r^2*g) (ha : a= -g*m^2)
    (hb : dt w * edge dy r m - dy w * edge dt r m = 2*r^3) :
    jac w a=4*w*m ∧ dt a * edge dy r m - dy a * edge dt r m=2*r*m^2 := by
  have ht := diffA r m g w a dt hw ha
  have hy := diffA r m g w a dy hw ha
  constructor
  · apply mul_left_cancel₀ (pow_ne_zero 2 hr)
    unfold jac
    linear_combination dt w * hy - dy w * ht - 2*r*g*m*hb - 4*r^2*m*hw
  · apply mul_left_cancel₀ (pow_ne_zero 2 hr)
    linear_combination edge dy r m * ht - edge dt r m * hy + m^2*hb

def low (F : K[X]) (w a : Plane K) : Plane K := aeval w F + a

def high (e v : K[X]) (w a m l : Plane K) : Plane K :=
  aeval w e + aeval w v * a + m * l

theorem diffHigh (D : Derivation K (Plane K) (Plane K)) (e v p : K[X])
    (r w a m l : Plane K) (hl : r*l=aeval w p+a) :
    r^2 * D (high e v w a m l) =
      r^2*(aeval w (derivative e)*D w + aeval w (derivative v)*D w*a + aeval w v*D a) +
        edge D r m*(aeval w p+a)+r*m*(aeval w (derivative p)*D w+D a) := by
  have hdl := congrArg D hl
  rw [D.leibniz, map_add, chain] at hdl
  simp only [smul_eq_mul] at hdl
  have hi := diff r m (aeval w p) a l (D r) (D m) (aeval w (derivative p)*D w) (D a) (D l)
    hl (by linear_combination hdl)
  unfold high edge
  rw [map_add, map_add, D.leibniz, D.leibniz, chain, chain]
  simp only [smul_eq_mul]
  linear_combination hi

theorem jacProof {c : K} {B p : K[X]} (H : Data c B p)
    (k C₀ r g w m a l : Plane K)
    (hk : k=algebraMap K (Plane K) c⁻¹) (hC : C₀=algebraMap K (Plane K) c)
    (hck : C₀*k=1) (hne : r ≠ 0)
    (hr : r=rad k T Y) (hg : g=cur C₀ T Y) (hw : w= -r^2*g)
    (hm : m=2*T-r*aeval w B) (ha : a= -g*m^2) (hl : r*l=aeval w p+a) :
    jac (low H.F w a) (high H.e H.v w a m l) = 32 := by
  have hb := detEdge k C₀ r g w m B hck
    (by rw [hk, dt.map_algebraMap]) (by rw [hk, dy.map_algebraMap])
    (by rw [hC, dt.map_algebraMap]) (by rw [hC, dy.map_algebraMap]) hr hg hw hm
  obtain ⟨hw', ha'⟩ := both r m g w a hne hw ha hb
  have h1 := congrArg (aeval w) H.h1
  have h2 := congrArg (aeval w) H.h2
  have h3 := congrArg (aeval w) H.h3
  have h4 := congrArg (aeval w) H.h4
  simp only [map_mul, map_pow, map_sub, map_add, map_neg, map_ofNat,
    aeval_X, aeval_C, ← hC] at h1 h2 h3 h4
  have hf := finish T C₀ w r g m a (aeval w B) (aeval w p) (aeval w (derivative p))
    (aeval w (derivative H.F)) (aeval w H.v) (aeval w (derivative H.v)) (aeval w (derivative H.e))
    h1 h2 h3 h4 hw ha hm (by rw [hr,hg]; exact firstId _ _ _ _ hck)
  apply mul_left_cancel₀ (pow_ne_zero 2 hne)
  unfold jac low
  rw [map_add, map_add, chain dt, chain dy]
  exact (wedge r m (aeval w p) a w (aeval w (derivative H.F)) (aeval w (derivative p))
    (aeval w (derivative H.e)) (aeval w H.v) (aeval w (derivative H.v))
    (dt w) (dy w) (dt a) (dy a) (edge dt r m) (edge dy r m) _ _ hw' hb ha'
    (diffHigh dt H.e H.v p r w a m l hl) (diffHigh dy H.e H.v p r w a m l hl)).trans hf

def atPoint (t y : K) : Plane K →ₐ[K] K :=
  MvPolynomial.aeval (fun b : Bool => if b then y else t)

theorem point (t y : K) : atPoint t y T = t ∧ atPoint t y Y = y := by
  unfold atPoint T Y
  simp only [MvPolynomial.aeval_X]
  exact ⟨rfl,rfl⟩

theorem constant (t y b : K) : atPoint t y (algebraMap K (Plane K) b) = b :=
  (atPoint t y).commutes b

theorem nilcomp (t y : K) (f : K[X]) (w : Plane K) (hw : atPoint t y w=0) :
    atPoint t y (aeval w f) = f.coeff 0 := by
  have h := congrArg (fun z => atPoint t y (aeval w z)) (X_mul_divX_add f)
  rw [map_add, map_mul, aeval_X, aeval_C, map_add, map_mul, hw, zero_mul,
    zero_add, constant] at h
  exact h.symm

def onLine (a b : K) (Q : Plane K) : K[X] :=
  MvPolynomial.aeval (fun i : Bool => if i then C b + 8*X else C a) Q

theorem onLineEval (a b x : K) (Q : Plane K) :
    eval x (onLine a b Q) = atPoint a (b+8*x) Q := by
  unfold onLine atPoint
  induction Q using MvPolynomial.induction_on with
  | C c => rw [MvPolynomial.aeval_C, MvPolynomial.aeval_C]; exact eval_C
  | add p q hp hq => rw [map_add, map_add, eval_add, hp, hq]
  | mul_X p i hp =>
    rw [map_mul, map_mul, eval_mul, hp, MvPolynomial.aeval_X, MvPolynomial.aeval_X]
    cases i <;> simp

theorem inverseBarrier [Infinite K] (a b : K) (Q : Plane K)
    (h : ∀ x : K, x ≠ 0 → atPoint a (b+8*x) Q = x⁻¹) : False := by
  let P := onLine a b Q
  have hf : X * (X * P - 1) = (0:K[X]) := by
    apply Polynomial.funext
    intro x
    rw [eval_mul, eval_sub, eval_mul, eval_X, eval_one, eval_zero]
    by_cases hx : x=0
    · rw [hx, zero_mul]
    · rw [onLineEval, h x hx, mul_inv_cancel₀ hx, sub_self, mul_zero]
  have he := (mul_eq_zero.mp hf).resolve_left X_ne_zero
  have hh := congrArg (eval 0) he
  simp at hh

theorem arc (c k x : K) (hck : c*k=1) (hx : x ≠ 0) :
    let t := x⁻¹
    let y := -x^2-k*x^4
    rad k t y=0 ∧ cur c t y= -x^2 ∧ -4*c*(1+t^2*y)=4*x^2 := by
  dsimp only
  unfold rad cur
  have h : 1+(x⁻¹)^2*(-x^2-k*x^4)= -k*x^2 := by field_simp; ring
  rw [h]
  constructor
  · field_simp
    ring
  constructor
  · linear_combination k*x^4*hck
  · linear_combination 4*x^2*hck

theorem misses [Infinite K] (c k : K) (B f F v e : K[X]) (hb : B.coeff 0 = 0)
    (hck : c*k=1) (r g w m a l : Plane K)
    (hr : r=rad (algebraMap K (Plane K) k) T Y)
    (hg : g=cur (algebraMap K (Plane K) c) T Y)
    (hw : w= -r^2*g) (hm : m=2*T-r*aeval w B) (ha : a= -g*m^2)
    (hl : l=lin (algebraMap K (Plane K) c) T Y g r (aeval w f) (aeval w B))
    (Q : Plane K) (h : ∀ t y : K, atPoint (atPoint t y (low F w a))
      (atPoint t y (high e v w a m l)) Q = t) : False := by
  apply inverseBarrier (F.coeff 0 + 4) (e.coeff 0 + v.coeff 0 * 4) Q
  intro x hx
  let t := x⁻¹
  let y := -x^2-k*x^4
  obtain ⟨ht,hy⟩ := point t y
  have ha' : rad k t y=0 ∧ cur c t y= -x^2 ∧ -4*c*(1+t^2*y)=4*x^2 := arc c k x hck hx
  obtain ⟨hR,hG,hL⟩ := ha'
  have hr0 : atPoint t y r=0 := by
    rw [hr]
    unfold rad
    simp only [map_add,map_one,map_mul,map_pow,constant,ht,hy]
    exact hR
  have hg0 : atPoint t y g= -x^2 := by
    rw [hg]
    unfold cur
    simp only [map_add,map_one,map_mul,map_pow,constant,ht,hy]
    exact hG
  have hw0 : atPoint t y w=0 := by rw [hw,map_mul,map_neg,map_pow,hr0]; ring
  have hm0 : atPoint t y m=2*t := by
    rw [hm,map_sub,map_mul,map_mul,map_ofNat,ht,hr0,zero_mul,sub_zero]
  have ha0 : atPoint t y a=4 := by
    rw [ha,map_mul,map_neg,map_pow,hg0,hm0]
    dsimp only [t]
    field_simp
    ring
  have hl0 : atPoint t y l=4*x^2 := by
    rw [hl]
    unfold lin
    simp only [map_add,map_one,map_mul,map_sub,map_neg,map_pow,map_ofNat,constant,ht,hy,
      hr0,nilcomp _ _ B w hw0,hb,zero_mul,mul_zero,sub_zero,add_zero]
    exact hL
  have hm1 : 2*t*(4*x^2)=8*x := by
    dsimp only [t]
    field_simp
    ring
  have hf := h t y
  unfold low high at hf
  simp only [map_add,map_mul,nilcomp _ _ _ w hw0,ha0,hm0,hl0,hm1] at hf
  exact hf

/-- A scalar solution implies a constant nonzero Jacobian pair with no
polynomial recovering its first input, even pointwise over the base field. -/
theorem scalarImpliesCounterexample [CharZero K] [Infinite K] {c : K} {B p : K[X]}
    (h : Equation c B p) :
    ∃ V U : Plane K, jac V U = 32 ∧ jac V U ≠ 0 ∧
      ¬ ∃ Q : Plane K, ∀ t y : K, atPoint (atPoint t y V) (atPoint t y U) Q = t := by
  obtain ⟨H⟩ := recover h
  obtain ⟨hc,hB,hp,_⟩ := h
  let k := algebraMap K (Plane K) c⁻¹
  let C₀ := algebraMap K (Plane K) c
  let r := rad k T Y
  let g := cur C₀ T Y
  let w := -r^2*g
  let m := 2*T-r*aeval w B
  let a := -g*m^2
  let l := lin C₀ T Y g r (aeval w p.divX) (aeval w B)
  have hck : C₀*k=1 := by
    dsimp only [C₀,k]
    rw [← map_mul, mul_inv_cancel₀ hc, map_one]
  have hp' : w*aeval w p.divX + -4=aeval w p := by
    have hf := congrArg (aeval w) (X_mul_divX_add p)
    simpa only [hp, map_add, map_mul, aeval_X, aeval_C, map_neg, map_ofNat] using hf
  have hl : r*l=aeval w p+a :=
    clear C₀ k T Y r g w m _ (aeval w B) _ hck rfl rfl rfl rfl hp'
  have hj := jacProof H k C₀ r g w m a l rfl rfl hck
    (rad_ne _ (inv_ne_zero hc)) rfl rfl rfl rfl rfl hl
  refine ⟨_, _, hj, ?_, ?_⟩
  · rw [hj]
    intro hh
    have hx := congrArg (atPoint (0:K) 0) hh
    rw [map_ofNat, map_zero] at hx
    exact (by norm_num : (32:K) ≠ 0) hx
  · rintro ⟨Q,hQ⟩
    exact misses c c⁻¹ B p.divX H.F H.v H.e hB (mul_inv_cancel₀ hc) r g w m a l
      rfl rfl rfl rfl rfl rfl Q hQ

#print axioms primitive
#print axioms recover
#print axioms chain
#print axioms firstId
#print axioms clear
#print axioms finish
#print axioms diff
#print axioms wedge
#print axioms rad_ne
#print axioms detBase
#print axioms detEdge
#print axioms diffA
#print axioms both
#print axioms diffHigh
#print axioms jacProof
#print axioms point
#print axioms constant
#print axioms nilcomp
#print axioms onLineEval
#print axioms inverseBarrier
#print axioms arc
#print axioms misses
#print axioms scalarImpliesCounterexample

end PlaneCriterion
