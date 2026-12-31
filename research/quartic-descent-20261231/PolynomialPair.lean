import Mathlib.Algebra.MvPolynomial.PDeriv
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

open Polynomial

noncomputable section
namespace PolynomialPair

set_option maxHeartbeats 1800000

variable {K : Type*} [Field K]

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
theorem firstId (c k t y : R) (hc : c*k=1) :
    c * rad k t y ^ 2 - cur c t y * t^4 - t^2 = rad k t y := by
  unfold rad cur
  linear_combination (k+2*t^2*(1+t^2*y)) * hc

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



structure Rows (c : K) where
  A : K[X]
  D : K[X]
  G : K[X]
  h : K[X]
  r : K[X]
  k : K[X]
  l : K[X]
  a : K[X]
  d : K[X]
  H : K[X]
  b : K[X]
  J : K[X]
  aeq : A=X*a
  deq : D=X*d
  heq : h=X*H
  req : r=X*b
  keq : k=X*J-4*H
  h0 : H.coeff 0=1
  top : 3*derivative A*h-2*A*derivative h=X
  cub : derivative A*r-3*derivative D*h-A*derivative r+D*derivative h=0
  sq : derivative A*k-4*derivative D*r+3*derivative G*h-2*A*derivative k+2*D*derivative r= -4
  linear : A*derivative l= D*derivative k-derivative D*k+r*derivative G
  last : k*derivative G+2*D*derivative l=16*C c

def wr (a H : K[X]) : K[X] := a*H+3*X*derivative a*H-2*X*a*derivative H
def center (a P : K[X]) : K[X] := 2*derivative a*P-a*derivative P
def member (H P : K[X]) : K[X] := 2*(H-2*X*derivative H)*P+3*X*H*derivative P
def rhs (D r : K[X]) : K[X] := 4*derivative D*r-2*D*derivative r-4
def thirdG (a Z E : K[X]) : K[X] :=
  2*(2*X*a*derivative Z-(a+3*X*derivative a)*Z+a*E)
def smallK (H Z E : K[X]) : K[X] :=
  2*X*(H*derivative Z-derivative H*Z)+H*E

def Condition (c : K) (a H P Z : K[X]) : Prop :=
  let A := X*a
  let D := X^2*center a P
  let r := X*member H P
  let E := rhs D r
  let B := thirdG a Z E
  let k := smallK H Z E
  let W := 3*(D*derivative k-derivative D*k)+r*derivative B
  c≠0 ∧ H.coeff 0=1 ∧ wr a H=1 ∧ A ∣ W ∧
    A*k*derivative B+2*D*W=48*C c*A

theorem topId (a H : K[X]) (hw : wr a H=1) :
    3*derivative (X*a)*(X*H)-2*(X*a)*derivative (X*H)=X := by
  rw [derivative_mul,derivative_mul,derivative_X]
  unfold wr at hw
  linear_combination X*hw

theorem notZero (A h : K[X])
    (ht : 3*derivative A*h-2*A*derivative h=X) : A≠0 := by
  intro e
  rw [e,map_zero] at ht
  exact (X_ne_zero : (X:K[X]) ≠ 0) (by simpa using ht.symm)

theorem cubic (a H P A h D r : K[X]) (ha : A=X*a) (hh : h=X*H)
    (hd : D=X^2*center a P) (hr : r=X*member H P)
    (hw : wr a H=1) (ht : 3*derivative A*h-2*A*derivative h=X) :
    derivative A*r-3*derivative D*h-A*derivative r+D*derivative h=0 := by
  have hM : A*r+3*h*D=2*X^2*P := by
    rw [ha,hh,hd,hr]
    unfold wr at hw
    unfold member center
    linear_combination 2*X^2*P*hw
  have H1 : 2*derivative A*(A*r+3*h*D)-A*derivative (A*r+3*h*D)=2*X*D := by
    rw [hM,ha,hd]
    unfold center
    simp only [derivative_mul, derivative_X, derivative_pow, derivative_ofNat]
    norm_num
    rw [map_ofNat]
    ring
  apply mul_left_cancel₀ (notZero A h ht)
  simp only [map_add,derivative_mul,derivative_ofNat] at H1
  linear_combination H1-2*D*ht

theorem square [CharZero K] (a H Z A h G k E : K[X])
    (ha : A=X*a) (hh : h=X*H) (hw : wr a H=1)
    (ht : 3*derivative A*h-2*A*derivative h=X)
    (hG : 3*G=thirdG a Z E) (hk : k=smallK H Z E) :
    derivative A*k-2*A*derivative k+3*h*derivative G=E := by
  have hM : 2*A*k-3*h*G=2*X*Z := by
    rw [ha,hh,hk]
    unfold wr at hw
    unfold smallK
    unfold thirdG at hG
    linear_combination 2*X*Z*hw-X*H*hG
  have H1 : 2*A*derivative (2*A*k-3*h*G)-3*derivative A*(2*A*k-3*h*G)
      = 3*X*G-2*A*E := by
    rw [hM,ha]
    unfold thirdG at hG
    simp only [derivative_mul,derivative_X,derivative_ofNat]
    linear_combination -X*hG
  apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:K[X])≠0) (notZero A h ht))
  simp only [map_sub,derivative_mul,derivative_ofNat] at H1
  linear_combination -H1+3*G*ht

theorem recover [CharZero K] {c : K} {a H P Z : K[X]} (e : Condition c a H P Z) :
    Nonempty (Rows c) := by
  let A := X*a
  let h := X*H
  let d := X*center a P
  let D := X^2*center a P
  let b := member H P
  let r := X*b
  let E := rhs D r
  let B := thirdG a Z E
  let k := smallK H Z E
  let W := 3*(D*derivative k-derivative D*k)+r*derivative B
  obtain ⟨_,h0,hw,hdv,hL⟩ := e
  change A ∣ W at hdv
  change A*k*derivative B+2*D*W=48*C c*A at hL
  have ht := topId a H hw
  have hu : IsUnit (3 : K[X]) := by
    simpa only [map_ofNat] using (isUnit_iff_ne_zero.mpr (by norm_num : (3:K) ≠ 0)).map (C : K →+* K[X])
  obtain ⟨G,hG⟩ := (hu.dvd : (3:K[X]) ∣ B)
  obtain ⟨u,hu'⟩ := hdv
  obtain ⟨f,hf⟩ := (hu.dvd : (3:K[X]) ∣ u)
  obtain ⟨l,hl⟩ := primitive f
  have he : derivative B=3*derivative G := by
    rw [hG,derivative_mul,derivative_ofNat,zero_mul,zero_add]
  have hd : D=X*d := by dsimp only [D,d]; ring
  have hW : W=3*A*derivative l := by rw [hl,hu',hf]; ring
  let J := 2*(H*derivative Z-derivative H*Z)+H*(4*derivative D*b-2*d*derivative r)
  refine ⟨⟨A,D,G,h,r,k,l,a,d,H,b,J,rfl,hd,rfl,rfl,?_,h0,ht,
    cubic a H P A h D r rfl rfl rfl rfl hw ht,?_,?_,?_⟩⟩
  · dsimp only [J,k,smallK,E,rhs]
    rw [hd]
    dsimp only [r]
    ring
  · have hs := square a H Z A h G k E rfl rfl hw ht hG.symm rfl
    unfold E rhs at hs
    linear_combination hs
  · unfold W at hW
    rw [he] at hW
    apply mul_left_cancel₀ (by norm_num : (3:K[X])≠0)
    linear_combination -hW
  · rw [he,hW] at hL
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (3:K[X])≠0) (notZero A h ht))
    linear_combination hL

variable {c : K}

def low (s : Rows c) (R g w m : Plane K) :=
  aeval w s.G - g*m^2*aeval w s.a + 2*R*g*m*aeval w s.d

def high (s : Rows c) (R g w m : Plane K) :=
  aeval w s.l - g*m^2*aeval w s.b - R*g*m*aeval w s.J +
    (-4*algebraMap K (Plane K) c*(1+T^2*Y))*m*aeval w s.H

def lv (s : Rows c) (R w m : Plane K) :=
  aeval w s.A*m^2-2*aeval w s.D*m*R+aeval w s.G*R^2
def lu (s : Rows c) (R w m : Plane K) :=
  aeval w s.h*m^3+aeval w s.r*m^2*R+aeval w s.k*m*R^2+aeval w s.l*R^3

theorem clear (s : Rows c) (u R g w m : Plane K)
    (hu : algebraMap K (Plane K) c*u=1) (hr : R=rad u T Y)
    (hg : g=cur (algebraMap K (Plane K) c) T Y) (hw : w= -R^2*g) (hm : m=2*T) :
    R^2*low s R g w m=lv s R w m ∧ R^3*high s R g w m=lu s R w m := by
  have h : algebraMap K (Plane K) c*(1+T^2*Y)*R=1+g*T^2 := by
    rw [hr,hg]
    unfold rad cur
    linear_combination (1+T^2*Y)*hu
  unfold low high lv lu
  rw [s.aeq,s.deq,s.heq,s.req,s.keq]
  simp only [map_sub,map_mul,map_ofNat,aeval_X,hw,hm]
  constructor
  · ring
  · linear_combination -8*R^2*T*aeval (-R^2*g) s.H*h

def va (s : Rows c) (R w m : Plane K) :=
  aeval w (derivative s.A)*m^2-2*aeval w (derivative s.D)*m*R+aeval w (derivative s.G)*R^2
def vb (s : Rows c) (R w m : Plane K) := 2*aeval w s.A*m-2*aeval w s.D*R
def ua (s : Rows c) (R w m : Plane K) :=
  aeval w (derivative s.h)*m^3+aeval w (derivative s.r)*m^2*R+
    aeval w (derivative s.k)*m*R^2+aeval w (derivative s.l)*R^3
def ub (s : Rows c) (R w m : Plane K) :=
  3*aeval w s.h*m^2+2*aeval w s.r*m*R+aeval w s.k*R^2

theorem diff (s : Rows c) (R w m V U : Plane K) (D : Derivation K (Plane K) (Plane K))
    (hv : R^2*V=lv s R w m) (hu : R^3*U=lu s R w m) :
    R^3*D V=va s R w m*R*D w+vb s R w m*edge D R m ∧
    R^4*D U=ua s R w m*R*D w+ub s R w m*edge D R m := by
  unfold lv at hv
  unfold lu at hu
  have hv' := congrArg D hv
  have hu' := congrArg D hu
  have h2 : D 2=0 := D.map_natCast 2
  simp only [map_sub,map_add,Derivation.leibniz,Derivation.leibniz_pow,
    chain,smul_eq_mul,nsmul_eq_mul,h2] at hv' hu'
  norm_num at hv' hu'
  unfold va vb ua ub edge
  constructor
  · linear_combination R*hv'-2*D R*hv
  · linear_combination R*hu'-3*D R*hu

theorem rowsDet (s : Rows c) (R w m : Plane K) :
    va s R w m * ub s R w m - vb s R w m * ua s R w m =
      w*m^4-4*m^2*R^2+16*algebraMap K (Plane K) c*R^4 := by
  have e := congrArg (aeval w) s.top
  have f := congrArg (aeval w) s.cub
  have i := congrArg (aeval w) s.sq
  have j := congrArg (aeval w) s.linear
  have k := congrArg (aeval w) s.last
  simp only [map_sub,map_add,map_mul,map_neg,map_zero,map_ofNat,aeval_X,aeval_C] at e f i j k
  unfold va ub vb ua
  linear_combination m^4*e+2*m^3*R*f+m^2*R^2*i-2*m*R^3*j+R^4*k

theorem jacProof (s : Rows c) (u C₀ R g w m V U : Plane K)
    (hc : C₀=algebraMap K (Plane K) c) (hu : u=algebraMap K (Plane K) c⁻¹)
    (hck : C₀*u=1) (hrn : R≠0) (hr : R=rad u T Y)
    (hg : g=cur C₀ T Y) (hw : w= -R^2*g) (hm : m=2*T)
    (hv : R^2*V=lv s R w m) (hh : R^3*U=lu s R w m) : jac V U=32 := by
  have hT : dt (T : Plane K) = 1 := MvPolynomial.pderiv_X_self _
  have hYT : dy (T : Plane K) = 0 := MvPolynomial.pderiv_X_of_ne (by decide)
  have ht : dt (2:Plane K) = 0 := dt.map_natCast 2
  have hy : dy (2:Plane K) = 0 := dy.map_natCast 2
  have he : dt w*edge dy R m-dy w*edge dt R m=2*R^3 := by
    have hb := detBase u C₀ R g w hck (by rw [hu,dt.map_algebraMap])
      (by rw [hu,dy.map_algebraMap]) (by rw [hc,dt.map_algebraMap])
      (by rw [hc,dy.map_algebraMap]) hr hg hw
    unfold edge
    rw [hm,dy.leibniz,dt.leibniz,ht,hy,hT,hYT]
    simp only [smul_eq_mul]
    linear_combination hb
  have hd : va s R w m*ub s R w m-vb s R w m*ua s R w m=16*R^3 := by
    rw [rowsDet,← hc,hm,hw]
    have hi := firstId C₀ u T Y hck
    rw [← hr,← hg] at hi
    linear_combination 16*R^2*hi
  obtain ⟨tv,tu⟩ := diff s R w m V U dt hv hh
  obtain ⟨yv,yu⟩ := diff s R w m V U dy hv hh
  apply mul_left_cancel₀ (pow_ne_zero 7 hrn)
  calc
    R^7*jac V U = R^3*dt V*(R^4*dy U)-R^3*dy V*(R^4*dt U) := by unfold jac; ring
    _ = R*(va s R w m*ub s R w m-vb s R w m*ua s R w m)*
      (dt w*edge dy R m-dy w*edge dt R m) := by rw [tv,tu,yv,yu]; ring
    _ = R^7*32 := by rw [hd,he]; ring

theorem reverseCub [CharZero K] (s : Rows c) (P : K[X]) (hw : wr s.a s.H=1)
    (hp : 2*P=s.a*s.b+3*s.H*s.d) :
    s.D=X^2*center s.a P ∧ s.r=X*member s.H P := by
  have hM : s.A*s.r+3*s.h*s.D=2*X^2*P := by
    rw [s.aeq,s.req,s.heq,s.deq]
    linear_combination -X^2*hp
  have h1 : 2*derivative s.A*(s.A*s.r+3*s.h*s.D)-
      s.A*derivative (s.A*s.r+3*s.h*s.D)=2*X*s.D := by
    simp only [map_add,derivative_mul,derivative_ofNat]
    linear_combination s.A*s.cub+2*s.D*s.top
  have hd : s.D=X^2*center s.a P := by
    rw [hM,s.aeq] at h1
    simp only [derivative_mul,derivative_X,derivative_pow,derivative_ofNat] at h1
    norm_num at h1
    rw [map_ofNat] at h1
    unfold center
    apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:K[X])≠0) X_ne_zero)
    linear_combination -h1
  refine ⟨hd,?_⟩
  apply mul_left_cancel₀ (notZero s.A s.h s.top)
  rw [s.aeq,s.heq,hd] at hM
  rw [s.aeq]
  unfold center at hM
  unfold wr at hw
  unfold member
  linear_combination hM-2*X^2*P*hw

theorem reverseSq [CharZero K] (s : Rows c) (Z E : K[X]) (hw : wr s.a s.H=1)
    (hz : 2*Z=2*s.a*s.k-3*s.H*s.G) (he : E=rhs s.D s.r) :
    3*s.G=thirdG s.a Z E ∧ s.k=smallK s.H Z E := by
  have hM : 2*s.A*s.k-3*s.h*s.G=2*X*Z := by
    rw [s.aeq,s.heq]
    linear_combination -X*hz
  have h1 : 2*s.A*derivative (2*s.A*s.k-3*s.h*s.G)-
      3*derivative s.A*(2*s.A*s.k-3*s.h*s.G)=3*X*s.G-2*s.A*E := by
    simp only [map_sub,derivative_mul,derivative_ofNat]
    rw [he]
    unfold rhs
    linear_combination -2*s.A*s.sq+3*s.G*s.top
  have hg : 3*s.G=thirdG s.a Z E := by
    rw [hM,s.aeq] at h1
    simp only [derivative_mul,derivative_X,derivative_ofNat] at h1
    unfold thirdG
    apply mul_left_cancel₀ (X_ne_zero : (X:K[X])≠0)
    linear_combination -h1
  refine ⟨hg,?_⟩
  apply mul_left_cancel₀ (mul_ne_zero (by norm_num : (2:K[X])≠0) (notZero s.A s.h s.top))
  rw [s.aeq,s.heq] at hM
  rw [s.aeq]
  unfold wr at hw
  unfold thirdG at hg
  unfold smallK
  linear_combination hM+X*s.H*hg-2*X*Z*hw

theorem reverse [CharZero K] (s : Rows c) (hc : c≠0) :
    ∃ P Z : K[X], Condition c s.a s.H P Z := by
  have hw : wr s.a s.H=1 := by
    have ht := s.top
    rw [s.aeq,s.heq] at ht
    simp only [derivative_mul,derivative_X] at ht
    apply mul_left_cancel₀ (X_ne_zero : (X:K[X])≠0)
    unfold wr
    linear_combination ht
  have hu : IsUnit (2 : K[X]) := by
    simpa only [map_ofNat] using (isUnit_iff_ne_zero.mpr (by norm_num : (2:K) ≠ 0)).map (C : K →+* K[X])
  obtain ⟨P,hp⟩ := (hu.dvd : (2:K[X]) ∣ s.a*s.b+3*s.H*s.d)
  obtain ⟨Z,hz⟩ := (hu.dvd : (2:K[X]) ∣ 2*s.a*s.k-3*s.H*s.G)
  obtain ⟨hd,hr⟩ := reverseCub s P hw hp.symm
  obtain ⟨hg,hk⟩ := reverseSq s Z _ hw hz.symm rfl
  refine ⟨P,Z,hc,s.h0,hw,?_⟩
  rw [← hd,← hr,← s.aeq,← hg,← hk,derivative_mul,derivative_ofNat]
  constructor
  · refine ⟨3*derivative s.l,?_⟩
    linear_combination -3*s.linear
  · linear_combination -6*s.D*s.linear+3*s.A*s.last

theorem misses [Infinite K] (s : Rows c) (k : K)
    (hck : c*k=1) (r g w m : Plane K)
    (hr : r=rad (algebraMap K (Plane K) k) T Y)
    (hg : g=cur (algebraMap K (Plane K) c) T Y)
    (hw : w= -r^2*g) (hm : m=2*T)
    (Q : Plane K) (h : ∀ t y : K, atPoint (atPoint t y (low s r g w m))
      (atPoint t y (high s r g w m)) Q = t) : False := by
  apply inverseBarrier (s.G.coeff 0 + 4*s.a.coeff 0) (s.l.coeff 0 + 4*s.b.coeff 0) Q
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
  have hm0 : atPoint t y m=2*t := by rw [hm,map_mul,map_ofNat,ht]
  have h4 : -x^2*(2*t)^2= -4 := by dsimp only [t]; field_simp; ring
  have h8 : 4*x^2*(2*t)=8*x := by dsimp only [t]; field_simp; ring
  have hf := h t y
  unfold low high at hf
  simp only [map_add,map_mul,map_sub,map_pow,map_neg,map_one,map_ofNat,constant,ht,hy,
    nilcomp _ _ _ w hw0,hr0,hg0,hm0,h4,hL,h8,s.h0,mul_zero,zero_mul,mul_one,
    sub_zero,add_zero] at hf
  simp only [neg_mul,sub_neg_eq_add] at hf
  exact hf

/-- A univariate polynomial input satisfying the stated conditions suffices.
This theorem makes no assertion that such an input exists. -/
theorem inputImpliesCounterexample [CharZero K] [Infinite K] {a H P Z : K[X]}
    (e : Condition c a H P Z) :
    ∃ V U : Plane K, jac V U = 32 ∧ jac V U ≠ 0 ∧
      ¬ ∃ Q : Plane K, ∀ t y : K, atPoint (atPoint t y V) (atPoint t y U) Q = t := by
  obtain ⟨s⟩ := recover e
  have hc : c≠0 := e.1
  let k := algebraMap K (Plane K) c⁻¹
  let C₀ := algebraMap K (Plane K) c
  let r := rad k T Y
  let g := cur C₀ T Y
  let w := -r^2*g
  let m : Plane K := 2*T
  have hck : C₀*k=1 := by
    dsimp only [C₀,k]
    rw [← map_mul, mul_inv_cancel₀ hc, map_one]
  obtain ⟨hv,hu⟩ := clear s k r g w m hck rfl rfl rfl rfl
  have hj := jacProof s k C₀ r g w m _ _ rfl rfl hck
    (rad_ne _ (inv_ne_zero hc)) rfl rfl rfl rfl hv hu
  refine ⟨_, _, hj, ?_, ?_⟩
  · rw [hj]
    intro hh
    have hx := congrArg (atPoint (0:K) 0) hh
    rw [map_ofNat, map_zero] at hx
    exact (by norm_num : (32:K) ≠ 0) hx
  · rintro ⟨Q,hQ⟩
    exact misses s c⁻¹ (mul_inv_cancel₀ hc) r g w m rfl rfl rfl rfl Q hQ

#print axioms primitive
#print axioms chain
#print axioms firstId
#print axioms rad_ne
#print axioms detBase
#print axioms point
#print axioms constant
#print axioms nilcomp
#print axioms onLineEval
#print axioms inverseBarrier
#print axioms arc
#print axioms topId
#print axioms notZero
#print axioms cubic
#print axioms square
#print axioms recover
#print axioms clear
#print axioms diff
#print axioms rowsDet
#print axioms jacProof
#print axioms reverseCub
#print axioms reverseSq
#print axioms reverse
#print axioms misses
#print axioms inputImpliesCounterexample

end PolynomialPair
