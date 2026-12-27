import Mathlib.RingTheory.Polynomial.Cyclotomic.Expand
import Mathlib.RingTheory.RootsOfUnity.AlgebraicallyClosed
import Mathlib.FieldTheory.IsAlgClosed.AlgebraicClosure
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
open Polynomial
namespace Contacts

section Integral
noncomputable section
-- Denominator and cleared antiderivative of (1-X^N)^n.
def den (N : ℕ) : ℕ → ℕ
  | 0 => 1
  | n+1 => den N n * (N*(n+1)+1)

def prim (N : ℕ) : ℕ → ℤ[X]
  | 0 => X
  | n+1 => C (den N n : ℤ) * X * (1-X^N)^(n+1) +
      C ((N : ℤ)*(n+1)) * prim N n

theorem den_pos (N n : ℕ) : 0 < den N n := by
  induction n with
  | zero => simp [den]
  | succ n ih => rw [den]; exact Nat.mul_pos ih (Nat.succ_pos _)

theorem prim_zero (N n : ℕ) : (prim N n).eval 0 = 0 := by
  induction n with
  | zero => simp [prim]
  | succ n ih => simp [prim, ih]

theorem prim_derivative (N n : ℕ) (hN : 0 < N) :
    derivative (prim N n) = C (den N n : ℤ) * (1-X^N)^n := by
  induction n with
  | zero => simp [prim, den]
  | succ n ih =>
    rw [prim, den, derivative_add, derivative_mul, derivative_mul, derivative_C,
        derivative_X, derivative_pow, derivative_sub, derivative_one,
        derivative_X_pow, derivative_mul, derivative_C, ih]
    simp only [Nat.cast_mul, Nat.cast_succ,
      Nat.add_sub_cancel, map_mul, map_add, map_one]
    rw [pow_succ (1-X^N)]
    have h : (X : ℤ[X])*X^(N-1)=X^N := by
      rw [← pow_succ', Nat.sub_add_cancel hN]
    linear_combination -(C (den N n : ℤ)) * (C (n : ℤ)+1) * C (N : ℤ) * (1-X^N)^n * h

variable {K : Type*} [Field K]

theorem prim_scale (N n : ℕ) {x y : K} (h : x^N=y^N) :
    y * aeval x (prim N n) = x * aeval y (prim N n) := by
  induction n with
  | zero => simp [prim, mul_comm]
  | succ n ih =>
    rw [prim]
    simp only [map_add, map_mul, map_pow, map_sub, map_one, aeval_X, aeval_C, h]
    linear_combination ((algebraMap ℤ K (N : ℤ))*(algebraMap ℤ K (n : ℤ)+1)) * ih

theorem prim_one_ne [CharZero K] (N n : ℕ) (hN : 0<N) :
    aeval (1:K) (prim N n) ≠ 0 := by
  induction n with
  | zero => simp [prim]
  | succ n ih =>
    rw [prim]
    simp only [map_add, map_mul, map_pow, map_sub, map_one, aeval_X, aeval_C,
      one_pow, sub_self, zero_pow (Nat.succ_ne_zero _), mul_zero, zero_add]
    apply mul_ne_zero _ ih
    simp only [algebraMap_int_eq, eq_intCast, Int.cast_natCast]
    exact_mod_cast (Nat.mul_ne_zero hN.ne' (Nat.succ_ne_zero n))

theorem prim_inj_pow [CharZero K] {N n : ℕ} (hN : 0<N) {x y : K}
    (hx : aeval x (prim N n) = aeval (1:K) (prim N n))
    (hy : aeval y (prim N n) = aeval (1:K) (prim N n))
    (hp : x^N=y^N) : x=y := by
  have h := prim_scale N n hp
  rw [hx,hy] at h
  exact mul_right_cancel₀ (prim_one_ne N n hN) h.symm

theorem den_reduced {N : ℕ} (n : ℕ) (h : (N:K) = 0) : (den N n : K) = 1 := by
  induction n with
  | zero => simp [den]
  | succ n ih => simp [den,h,ih]

theorem prim_reduced {N : ℕ} (n : ℕ) (h : (N:K) = 0) (x : K) :
    aeval x (prim N (n+1)) = x*(1-x^N)^(n+1) := by
  rw [prim]
  simp [h,den_reduced n h]

theorem eval_shifted (P : ℤ[X]) (z : K) :
    aeval z (P-C (P.eval 1)) = aeval z P - aeval (1:K) P := by
  simp only [map_sub, aeval_C]
  rw [aeval_def (1:K), eval₂_eq_eval_map, ← map_one (algebraMap ℤ K), eval_map_apply]

theorem root_transfer {L : Type*} [Field L] [CharZero L] {m : ℕ} {x : L}
    (hm : 0<m) (hx : IsPrimitiveRoot x m) {y : K}
    (hy : (cyclotomic m K).IsRoot y) (P : ℤ[X])
    (he : aeval x P = aeval (1:L) P) :
    aeval y P = aeval (1:K) P := by
  let Q : ℤ[X] := P - C (P.eval 1)
  have hdiv : cyclotomic m ℤ ∣ Q := by
    rw [cyclotomic_eq_minpoly hx hm]
    apply minpoly.isIntegrallyClosed_dvd (hx.isIntegral hm)
    rw [show Q=P-C (P.eval 1) from rfl,eval_shifted, he, sub_self]
  obtain ⟨R,hR⟩ := hdiv
  have hz : aeval y (cyclotomic m ℤ) = 0 := by
    rw [aeval_def, eval₂_eq_eval_map, map_cyclotomic]
    exact hy
  apply sub_eq_zero.mp
  rw [← eval_shifted, ← show Q=P-C (P.eval 1) from rfl, hR, map_mul, hz, zero_mul]

end
end Integral

section Descent
variable {L : Type*} [Field L] [CharZero L] {N m p n : ℕ} {x : L}

theorem order_mod_prime (hp : Nat.Prime p) (hd : p ∣ N)
    {b s : ℕ} (hb : ¬ p ∣ b) (hord : m=p^s*b)
    (hm : 0<m) (hx : IsPrimitiveRoot x m)
    (he : aeval x (prim N (n+1)) = aeval (1:L) (prim N (n+1))) :
    b ∣ N := by
  let _ : Fact (Nat.Prime p) := ⟨hp⟩
  let K := AlgebraicClosure (ZMod p)
  have hbn : b ≠ 0 := fun h => hb (h ▸ dvd_zero _)
  let _ : NeZero (b : K) := ⟨mt (CharP.cast_eq_zero_iff K p b).mp hb⟩
  obtain ⟨y,hy⟩ := HasEnoughRootsOfUnity.exists_isPrimitiveRoot K b
  have hc : (cyclotomic m K).IsRoot y := by
    rw [hord]
    exact (isRoot_cyclotomic_prime_pow_mul_iff_of_charP (p := p)).mpr hy
  have hN : (N:K)=0 := (CharP.cast_eq_zero_iff K p N).mpr hd
  have h := root_transfer hm hx hc (prim N (n+1)) he
  rw [prim_reduced n hN, prim_reduced n hN, one_pow, sub_self,
      zero_pow (Nat.succ_ne_zero n), mul_zero] at h
  have hzero := (mul_eq_zero.mp h).resolve_left (hy.ne_zero hbn)
  exact hy.dvd_of_pow_eq_one _ (sub_eq_zero.mp (eq_zero_of_pow_eq_zero hzero)).symm

theorem order_square_obstruction (hp : Nat.Prime p) (hd : p ∣ N) (hN : 0<N)
    (hm : 0<m) (hx : IsPrimitiveRoot x m)
    (he : aeval x (prim N n) = aeval (1:L) (prim N n))
    {b : ℕ} (hmb : m=p*b) : ¬ p ∣ b := by
  intro hpb
  have hb : 0<b := Nat.pos_of_ne_zero (by intro hz; rw [hmb,hz,mul_zero] at hm; omega)
  have hc : (b+1).Coprime b := Nat.coprime_self_add_left.mpr (Nat.coprime_one_left b)
  have hcm : (b+1).Coprime m := by
    rw [hmb]
    exact (hc.of_dvd_right hpb).mul_right hc
  have hy := hx.pow_of_coprime (b+1) hcm
  have hh := root_transfer hm hx (hy.isRoot_cyclotomic hm) _ he
  have hmN : m ∣ b*N := by
    rw [hmb, mul_comm p b]
    exact Nat.mul_dvd_mul_left _ hd
  have hpow : (x^(b+1))^N=x^N := by
    rw [← pow_mul, add_mul, one_mul, pow_add, (hx.pow_eq_one_iff_dvd _).mpr hmN, one_mul]
  have eqx := prim_inj_pow hN hh he hpow
  rw [pow_succ] at eqx
  have hb1 : x^b=1 := mul_right_cancel₀ (hx.ne_zero hm.ne') (eqx.trans (one_mul x).symm)
  exact hx.pow_ne_one_of_pos_of_lt hb.ne' (by rw [hmb]; exact lt_mul_of_one_lt_left hb hp.one_lt) hb1

theorem unity_contact (hN : 2 ≤ N) (hm : 0<m) (hx : IsPrimitiveRoot x m)
    (he : aeval x (prim N (n+1)) = aeval (1:L) (prim N (n+1))) :
    x=1 := by
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd (show N ≠ 1 by omega)
  have hdiv : m ∣ N := by
    by_cases hpm : p ∣ m
    · obtain ⟨b,hmb⟩ := hpm
      have hb := order_square_obstruction hp hd (by omega) hm hx he hmb
      have hbN := order_mod_prime hp hd hb (s := 1) (by simpa using hmb) hm hx he
      rw [hmb]
      exact (hp.coprime_iff_not_dvd.mpr hb).mul_dvd_of_dvd_of_dvd hd hbN
    · exact order_mod_prime hp hd hpm (s := 0) (by simp) hm hx he
  apply prim_inj_pow (by omega : 0<N) he rfl
  rw [one_pow]
  exact (hx.pow_eq_one_iff_dvd N).mpr hdiv

end Descent

section Layers
variable {K : Type*} [Field K] [CharZero K]

theorem initial_data {c d c' d' e a b : K}
    (h1 : 3*c-2*d=a) (h2 : 3*c'-3*c'+4*d'-2*d'=0)
    (h3 : d=a) (h4 : e=b+a*d') : d'=0 ∧ c=a ∧ e=b := by
  have hd : d'=0 := by linear_combination h2 / 2
  rw [hd,mul_zero,add_zero] at h4
  exact ⟨hd,by linear_combination (h1+2*h3)/3,h4⟩

theorem no_zero_linear {v b z : K} (h1 : 120*v*b=0)
    (h2 : 120*(z-2)*v^3+360*b^2=0) (hb : b ≠ 0) : False := by
  have hv : 120*v=0 := (mul_eq_zero.mp h1).resolve_right hb
  have h : v=0 := (mul_eq_zero.mp hv).resolve_left (by norm_num)
  rw [h] at h2
  norm_num at h2
  exact hb h2

omit [CharZero K] in
theorem coeff_recurrence (i h z u : K) :
    (i-h)*u-z*h*u= -(z*h-(i-h))*u := by ring

omit [CharZero K] in
theorem layerColumn (a b ap bp c d cp dp p q j : K) :
    q*b*cp - (p-j)*bp*c + (q-j)*ap*d - p*a*dp =
    (q*b*cp - (p+q-j-q)*bp*c + (p+q-j-p)*ap*d - p*a*dp) := by ring

theorem top_six (r j : ℤ) :
    6*(4*r+1) - 4*((4*r+1)+(3*r+1)-j)=4*j-4*r-2 ∧
    4*j-4*r-2 ≠ 0 := by omega

theorem forced_indices (r : ℤ) :
    let p:=4*r+1
    let q:=3*r+1
    let d:=p+q-(2*r+1)
    5*q-3*d=2 ∧ d=2*p-q ∧ 4*q-3*p=1 ∧ 2*d-2*q=4*r := by
  dsimp
  omega

theorem h_six_correction {d q t u : K} (hd : d ≠ 0) (hq : q ≠ 0) (ht : t=d/q) :
    -u/d*(t/5 - t/6) = -u/(30*q) := by
  rw [ht]
  field_simp
  ring

theorem forced_five {d q h c u : K} (hd : d ≠ 0) (h1 : 5*q-3*d=2)
    (h2 : u = 2*(c*h-u/(5*d))+q*u/d) : c*h=u/5 := by
  field_simp at h2
  apply mul_left_cancel₀ hd
  linear_combination -h2 / 10 - u * h1 / 10

theorem forced_six {q c u a b : K} (hc : c≠0) (hq : q≠0)
    (ha : c*a=u/5) (hb : c*b=u/(30*q)) :
    6*q*b=a := by
  apply mul_left_cancel₀ hc
  rw [← mul_assoc, mul_comm c, mul_assoc, hb, ha]
  field_simp
  ring

theorem late_factor (r j : ℤ) (hj : 2*r+2≤j) :
    0 < 5*(3*r+1)-3*((4*r+1)+(3*r+1)-j) := by omega

theorem exceptional_parameter {r : ℤ} (h : 7*(4*r+1)=9*(3*r+1)) :
    r=2 ∧ ∀ j : ℤ, 2*r+2≤j → j<3*r+1 →
      j=6 ∧ 7*((4*r+1)+(3*r+1)-j)=10*(3*r+1) := by
  constructor
  · omega
  · intro j h1 h2
    omega

theorem positive_quadrants (r j : ℤ) (h1 : 1≤j) (h2 : j≤2*r) :
    ∃ a b : ℤ, 0≤a ∧ 0≤b ∧ r=a+b+1 ∧ (j=a+1 ∨ j=r+a+1) := by
  by_cases h : j≤r
  · exact ⟨j-1,r-j,by omega⟩
  · exact ⟨j-r-1,2*r-j,by omega⟩

end Layers

section Geometry

theorem chart_weights (d n i j : ℤ) (h : i+j=n+1) :
    let N:=d*(n+1)+2
    let m:=N-d
    m*i+(m*j-1)-1=N*n ∧ m-2=d*n ∧ (m*i)*j-(m*j-1)*i=i := by
  dsimp
  refine ⟨?_,by ring,by ring⟩
  linear_combination (d*(n+1)+2-d)*h

theorem normalized_weight (a b i j r : ℤ) :
    a*(b*r+j)-b*(a*r+i)=a*j-b*i := by ring

theorem root_multiplicity (d n : ℤ) :
    d*n+(d-1)=(d*(n+1)+2)-3 := by ring

theorem contact_self (N p q : ℤ) :
    (N*p-N)*N*q+(N-1)*(N-1-N*p)-(N*p-1)=
      N^2*(p*q-p-q)+(N-1)^2+1 := by ring

theorem contact_other (N p q : ℤ) :
    (p-1)*N*q+N-1-N*p = N*(p-1)*(q-1)-1 := by ring

theorem contact_relation (N p q : ℤ) :
    N*(N*(p-1)*(q-1)-1)-(N-2)=N^2*(p*q-p-q)+(N-1)^2+1 := by ring

theorem primitive_euler (b : ℕ) (hb : b ∣ 1) : b=1 := Nat.dvd_one.mp hb

theorem intersection_average (e M : ℕ) (h : (e-1)^2<M-1) (r : ℕ)
    (hr : 0<r) (k : ℕ) (he : k*(M-1)=r*(e-1)^2) : k<r := by
  by_contra! hk
  exact (Nat.mul_lt_mul_of_pos_left h hr).not_ge (he ▸ Nat.mul_le_mul_right (M-1) hk)

theorem order_gap (n : ℤ) (hn : 1≤n) :
    n^2+1 < n*(n+2)^2 ∧ 3≤ n*(n+2)^2-(n+1) := by
  have h : n^2 ≤ n^2*n := by nlinarith [mul_nonneg (sq_nonneg n) (sub_nonneg.mpr hn)]
  constructor <;> nlinarith

theorem polar_formula (n k mu l I v : ℤ)
    (h : n*(k+1)=I+mu-l) (h' : I=v+l-1) : mu=n*(k+1)+1-v := by omega

theorem filter_estimate (n D R M v : ℤ)
    (h : n*D-v=M-2-n) (hl : R≤v) (hu : v≤n*R) :
    n*(D-R)≤M-2-n ∧ M-2-n≤n*D-R := by
  rw [mul_sub]
  omega

theorem repeated_interval (s l : ℤ) (h : 2*s<l) :
    3*s-l<s ∧ s<l-1 ∨ s<1 := by omega

theorem other_interval (s l : ℤ) (h : l<2*s) (h' : s<l-1) :
    s<3*s-l ∧ s<l-1 := by omega

theorem cubic_bounds (D v M : ℤ) (hv : 0≤v) (hu : v≤D)
    (h : 3*D-v=M-5) : 2*D≤M-5 ∧ M-5≤3*D := by omega

theorem non_diagonal (m r : ℤ) :
    let D:=m*((m-1)*r+1)-3
    let N:=2*m-2
    N*(N*(m*r)*((m-1)*r)-1)-(N-2)-D*(D+1)=
     m*(m-1)*((m-1)*(3*m-4)*r^2-(2*m-5)*r-1) := by
  dsimp
  ring

theorem non_diagonal_pos (m r : ℤ) (hm : 3≤m) (hr : 1≤r) :
    0<m*(m-1)*((m-1)*(3*m-4)*r^2-(2*m-5)*r-1) := by
  have hc : (2*m-5)+2 ≤ (m-1)*(3*m-4) := by nlinarith
  have hv : (m-1)*(3*m-4) ≥ 0 := by omega
  have hu : r≤r^2 := by nlinarith
  have h1:=mul_le_mul_of_nonneg_left hu hv
  have h2:=mul_le_mul_of_nonneg_right hc (by omega : 0≤r)
  exact mul_pos (mul_pos (by omega) (by omega)) (by nlinarith)

theorem total_branches (N n M : ℤ) :
    n*(N-1)+(M-(N*n+1))=M-(n+1) ∧ N*n+(M-(N*n+1))=M-1 := by
  constructor <;> ring

theorem balance (d i j r : ℤ) :
    let n:=i+j-1
    let N:=d*(n+1)+2
    let m:=N-d
    let a:=m*i
    let b:=m*j-1
    let p:=a*r+i
    let q:=b*r+j
    let v:=a*q-(N*n+1)
    let D:=(p-1)*(q-1)
    let I:=N*D-1
    (D+n-r*v=i*q ∧ d*(i*q)+(N*r+1)*v=I) ∧
      (I+n*(N-1)-N*r*v=N*i*q-(n+1) ∧
         d*(N*i*q-(n+1))+N*(N*r+1)*v=N*I-(N-2)) := by
  dsimp
  constructor <;> constructor <;> ring

theorem forced_contact (D V A u v d r s N : ℤ) (hd : 0<d) (hs : 0<s) (hN : 0<N)
    (hr : 0<r) (ha : 0≤A) (hb : 0≤V) (hu : 0≤u) (hv : 0≤v) (hn : 0<u+v)
    (h1 : V=A+u-s*r*v) (h2 : D=d*V+s*(N*r+1)*v) : 0<D := by
  by_cases h : v=0
  · rw [h,mul_zero,sub_zero] at h1
    rw [h2,h,mul_zero,add_zero]
    exact mul_pos hd (by omega)
  · have hpos : 0<v := by omega
    rw [h2]
    exact add_pos_of_nonneg_of_pos (mul_nonneg hd.le hb)
      (mul_pos (mul_pos hs (by positivity)) hpos)

theorem far_points (u v H N s : ℤ) (hu : 0<u) (hn : N<H) (hs : 0<s)
    (h : (H-N)*u≤s*v) : 0<v := by
  by_contra! hv
  exact (mul_pos (sub_pos.mpr hn) hu).not_ge (h.trans (mul_nonpos_of_nonneg_of_nonpos hs.le hv))

end Geometry

section Audit
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem power_difference (a b u v w : K) :
    b*(3*a^2*w^8*u)-4*a^3*w^9*v= a^2*w^8*(3*b*u-4*a*w*v) := by ring

theorem seven_lt_eight (a b c d : ℤ)
    (ha : a≤5) (hb : b≤2) (hc : c≤4) (hd : d≤3) :
    max (a+b) (c+d)<8 := by omega

omit [CharZero K] in
theorem even_odd (s h : K) :
    (s-h)^3=(-3*h*s^2-h^3)+s*(s^2+3*h^2) := by ring

omit [CharZero K] in
theorem affine_series (b k y : K) :
    k*y*((6*b+1)*(1+y*k)-(8*b+1)*(1+y*k))+
       b*(1+y*k)*(-6*(1+y*k)+6+8*y*k)=0 := by ring

omit [CharZero K] in
theorem affine_variation (b k y r dr : K) :
    (k*y+dr)*((6*b+1)*(1+y*k+r)-(8*b+1)*(1+y*k))+
       b*(1+y*k+r)*(-6*(1+y*k+r)+6+8*y*k)=
    -2*b*(dr+3*r)+k*y*((2*b+1)*r-2*b*dr)+(6*b+1)*dr*r-6*b*r^2 := by ring

omit [CharZero K] in
theorem eta_check (z t a b c d f g h i j : K) :
    3*z*t*d+2*(h*a+z*i)*c+f*a-z*a*g-2*b*i-3*j*t =
    3*(z*d-j)*t+2*h*a*c+a*(f-z*g)-2*(b-z*c)*i := by ring

theorem contact_double (s a : K) (hs : s+1≠0) (ha : a ≠ 0)
    (h : 2*(s+1)*a^3 = -3*a*(2*s)) : a^2 = -3*s/(s+1) := by
  field_simp
  apply mul_left_cancel₀ ha
  linear_combination h / 2

theorem repeated_first (l : K) (hl : l+1≠0) (u v : K) :
   2*u*(u^2/2 + l*v/(2*(l+1)) + l*v*l/(2*(l+1))) - l*v*u = u^3 := by
  field_simp
  ring

theorem repeated_second (s a u v : K) (hs : s+1≠0) (ht : 2*s+1≠0)
    (ha : a^2*(s+1)= -3*s) :
    2*u*(u^2/2 - 3*a*v*u*(s+1)/(2*(s+1)) +
        (3*a^2+2*s)*v^2*(2*s+1)/(2*(2*s+1))) -
      2*s*v^2*(u-3*a*v/(2*(s+1)))=(u-a*v)^3 := by
  have h1 : 3*a*v*u*(s+1)/(2*(s+1))=3*a*v*u/2 := by field_simp
  have h2 : (3*a^2+2*s)*v^2*(2*s+1)/(2*(2*s+1))=(3*a^2+2*s)*v^2/2 := by field_simp
  rw [h1,h2]
  apply mul_left_cancel₀ hs
  rw [mul_sub, ← mul_assoc (s+1) (2*s*v^2), mul_sub ( (s+1) * (2*s*v^2) )]
  have h3 : (s+1)*(2*s*v^2)*(3*a*v/(2*(s+1)))=3*a*s*v^3 := by field_simp
  rw [h3]
  linear_combination a*v^3 * ha

omit [CharZero K] in
theorem local_jacobian (u D l : K)
    (hn : (u+1)*(u*D+l)+(u+1)*D≠0) :
    let k:=(u+1)*D
    let h:=u*D
    let i:=k+l
    let j:=h+l
    let b:=u*i/((u+1)*j+k)
    u*k-(u+1)*h=0 ∧ i+h=k+j ∧ u*i-b*((u+1)*j+k)=0 := by
  dsimp
  refine ⟨by ring, by ring, ?_⟩
  rw [div_mul_cancel₀ _ hn,sub_self]

theorem local_cases (n : ℤ) (hn : 4≤n) (h5 : n≠5) :
    ∃ D l : ℤ, (D=1 ∨ D=2) ∧ 1≤l ∧ n=3*D+2*l-1 := by
  by_cases h : n%2=0
  · exact ⟨1,(n-2)/2,by omega⟩
  · exact ⟨2,(n-5)/2,by omega⟩

theorem residue_small (i u k v : ℤ)
    (hi : k < i) (hk : 2≤k) (hv : 1≤v) (hd : 1≤u*k-i*v) : 2≤u := by
  by_contra! h
  have h1 : u*k≤k := by nlinarith
  have h2 : i ≤ i*v := by nlinarith
  omega

theorem forbidden_remainder (k v : ℤ) (hk : 2≤k) (hi : k<4)
    (hv : 1≤v) (hd : 1≤2*k-4*v) (he : 2*k-4*v≤4-k) : False := by omega

theorem integer_filter (b c v : ℤ) :
    v-c+(b+1)≤(b*v+c) ↔ 2≤(b-1)*(v-1)+2*c := by
  constructor <;> intro h <;> linarith

end Audit

section Transfer
variable {R : Type*} [Ring R]

theorem relation_projection (r b : R) (h : r*(b-r)=0) : r*r=r*b := by
  rw [mul_sub,sub_eq_zero] at h
  exact h.symm

theorem relation_right (q r b : R) (h : q*(b-r)=0) : q*r=q*b := by
  rw [mul_sub,sub_eq_zero] at h
  exact h.symm

theorem cusp_minor (v : ℤ) : (1+v)*(1+v)-v*v≠0 := by
  rw [show (1+v)*(1+v)-v*v=1+2*v by ring]
  omega

theorem order_divides_two (m h t v n : ℤ) (hv : v=m*n)
    (ht : m*t=(1+h)*(1+v)) (hs : h+v=1) : m ∣ 2 := by
  refine ⟨t-n+m*n^2, ?_⟩
  rw [show h=1-v by omega,hv] at ht
  linear_combination -ht

theorem signed_options (m : ℤ) (h : m ∣ 2) :
    m=1 ∨ m=2 ∨ m= -1 ∨ m= -2 := by
  have ha := Int.natAbs_dvd_natAbs.mpr h
  have hb := Nat.le_of_dvd (show 0 < (2:ℤ).natAbs by decide) ha
  have hn : m ≠ 0 := fun he => by rw [he] at h; norm_num at h
  omega

theorem positive_one (k h t v : ℤ) (hv : v=k+2)
    (ht : t=(1+h)*(1+v)) (hs : h+v=1) : t-(k+3)*h=k+3 := by
  rw [ht,show h=1-v by omega,hv]; ring

theorem positive_two (k h t v : ℤ) (hv : v=2*k)
    (ht : 2*t=(1+h)*(1+v)) (hs : h+v=1) : t-(k+1)*h=2*k := by
  rw [show h=1-v by omega,hv] at ht ⊢
  linarith

theorem negative_one (k h t v : ℤ) (hv : v=6-k)
    (ht : -t=(1+h)*(1+v)) (hs : h+v=1) : t-(k-7)*h=k-7 := by
  rw [show h=1-v by omega,hv] at ht ⊢
  linarith

theorem negative_two (k h t v : ℤ) (hv : v=16-2*k)
    (ht : -2*t=(1+h)*(1+v)) (hs : h+v=1) : t-(k-9)*h=2*k-16 := by
  rw [show h=1-v by omega,hv] at ht ⊢
  linarith

theorem signs_force_last (m k l h t v : ℤ)
    (hm : m ∣ 2) (hk : 0 < k) (hs : h+v=1) (ht : m*t=(1+h)*(1+v))
    (p1 : m=1 → v=k+2 ∧ k=2*l ∧ (t>(k+3)*h → 2 ∣ 3*h))
    (p2 : m=2 → v=2*k ∧ (t>(k+1)*h → 4 ∣ h))
    (n1 : m= -1 → v=6-k ∧ k=max (2*l) 7 ∧ (t>(k-7)*h → 2 ∣ -7*h))
    (n2 : m= -2 → v=16-2*k ∧ 9≤k ∧ (t>(k-9)*h → 4 ∣ -9*h)) :
    m= -1 ∧ k=7 ∧ h=2 ∧ t=0 ∧ v= -1 := by
  rcases signed_options m hm with e|e|e|e
  · obtain ⟨hv,hl,he⟩ := p1 e
    rw [e,one_mul] at ht
    have hp := positive_one k h t v hv ht hs
    have he' := he (by omega)
    omega
  · obtain ⟨hv,he⟩ := p2 e
    rw [e] at ht
    have hp := positive_two k h t v hv ht hs
    have he' := he (by omega)
    omega
  · obtain ⟨hv,hl,he⟩ := n1 e
    rw [e,neg_one_mul] at ht
    have hp := negative_one k h t v hv ht hs
    have h7 : k=7 := by
      by_contra hh
      have he' := he (by omega)
      omega
    rw [show h=2 by omega, show v= -1 by omega] at ht
    omega
  · obtain ⟨hv,hk',he⟩ := n2 e
    rw [e] at ht
    have hp := negative_two k h t v hv ht hs
    have he' := he (by omega)
    omega

end Transfer

section Quotient
variable {K : Type*} [Field K]

theorem quotient_eq (u v : K) :
    v*(9*u-8*v)^2 - (4*v-3*u)^3 = -27*(v-u)*u^2 := by
  ring

theorem quotient_jacobian (u v : K) :
    (-3*u-8*v)*(9*u-24*v)-8*24*v^2= -27*u^2 := by
  ring

theorem fibre_degree (u v : K) (h : u ≠ 0) :
    u^3 - (u+4*v/u^2)*u^2+4*v=0 := by
  field_simp
  ring

end Quotient

section Rectangle
noncomputable section
variable {R : Type*} [CommRing R]

def partialX (f : R[X][X]) : R[X][X] :=
  ∑ i ∈ f.support, monomial i (derivative (f.coeff i))

def hamilton (T f : R[X][X]) :=
  partialX T * derivative f - derivative T * partialX f

theorem partialX_degree (f : R[X][X]) :
    (partialX f).natDegree ≤ f.natDegree := by
  apply natDegree_sum_le_of_forall_le
  intro i hi
  exact (natDegree_monomial_le _).trans (le_natDegree_of_ne_zero (mem_support_iff.mp hi))

theorem hamilton_degree {T : R[X][X]} (hT : 0 < T.natDegree) (f : R[X][X]) :
    (hamilton T f).natDegree ≤ f.natDegree + (T.natDegree-1) := by
  refine (natDegree_sub_le _ _).trans (max_le ?_ ?_)
  · by_cases hf : f.natDegree=0
    · rw [derivative_of_natDegree_zero hf, mul_zero, natDegree_zero]
      exact Nat.zero_le _
    refine natDegree_mul_le.trans ?_
    have h1 := partialX_degree T
    have h2 := natDegree_derivative_le f
    omega
  · refine natDegree_mul_le.trans ?_
    have h1 := partialX_degree f
    have h2 := natDegree_derivative_le T
    omega

theorem iterate_hamilton_degree {T : R[X][X]} (hT : 0 < T.natDegree)
    (f : R[X][X]) (k : ℕ) :
    ((hamilton T)^[k] f).natDegree ≤ f.natDegree + k*(T.natDegree-1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply',Nat.succ_mul,← add_assoc]
    exact (hamilton_degree hT _).trans (Nat.add_le_add_right ih _)

theorem rectangular_bound [IsDomain R] {T U P : R[X][X]} {a : R[X]}
    {p B B₀ A₀ : ℕ} (hp : 0 < p) (hle : B₀ ≤ A₀) (hT : 0 < T.natDegree)
    (hU : U.natDegree=p*B) (hP : P.natDegree=p*A₀) (ha : a ≠ 0)
    (heq : (hamilton T)^[p*B₀] U=C a * P.comp T) :
    B₀ + T.natDegree * (A₀-B₀) ≤ B := by
  have h := iterate_hamilton_degree hT U (p*B₀)
  rw [heq, natDegree_C_mul ha, natDegree_comp,hU,hP] at h
  apply Nat.le_of_mul_le_mul_left _ hp
  have ht := Nat.sub_add_cancel hT
  have he : p*A₀*T.natDegree =
      p*(B₀+T.natDegree*(A₀-B₀))+p*B₀*(T.natDegree-1) := by
    conv => lhs; rw [← Nat.sub_add_cancel hle, ← ht]
    conv => rhs; arg 1; arg 2; arg 2; arg 1; rw [← ht]
    ring
  rw [he] at h
  exact Nat.le_of_add_le_add_right h

theorem strict_shrink {A B A₀ B₀ m k : ℕ}
    (hAB : B < A) (h0 : B₀ < A₀) (hk : 0<k) (hkm : k≤m)
    (h : B₀+m*(A₀-B₀)≤B) :
    B₀ < B₀+k*(A₀-B₀) ∧ B₀+k*(A₀-B₀)≤B ∧
    B₀+k*(A₀-B₀)+B₀<A+B := by
  have hp := Nat.mul_pos hk (Nat.sub_pos_of_lt h0)
  have hl := Nat.mul_le_mul_right (A₀-B₀) hkm
  omega

theorem vertical_shrink {b k A B A₀ : ℕ}
    (he : A=B+b*(A₀-B)) (h0 : B<A₀) (hk : k<b) :
    B+k*(A₀-B)+B<A+B := by
  have hl := Nat.mul_lt_mul_of_pos_right hk (Nat.sub_pos_of_lt h0)
  omega

theorem cyclic_bound {b B Bc Ac A' : ℕ}
    (hc : 0 < Bc) (h : b*Bc < B)
    (he : Ac-B=b*(A'-B)) (hA : B<Ac) :
    b < B ∧ b ∣ Ac-B ∧ b≤Ac-B := by
  have hd : b ∣ Ac-B := ⟨A'-B,he⟩
  have hl := Nat.mul_le_mul_left b (show 1≤Bc from hc)
  rw [mul_one] at hl
  exact ⟨lt_of_le_of_lt hl h,hd,Nat.le_of_dvd (Nat.sub_pos_of_lt hA) hd⟩

end
end Rectangle

#print axioms den_pos
#print axioms prim_zero
#print axioms prim_derivative
#print axioms prim_scale
#print axioms prim_one_ne
#print axioms prim_inj_pow
#print axioms den_reduced
#print axioms prim_reduced
#print axioms eval_shifted
#print axioms root_transfer
#print axioms order_mod_prime
#print axioms order_square_obstruction
#print axioms unity_contact
#print axioms initial_data
#print axioms no_zero_linear
#print axioms coeff_recurrence
#print axioms layerColumn
#print axioms top_six
#print axioms forced_indices
#print axioms h_six_correction
#print axioms forced_five
#print axioms forced_six
#print axioms late_factor
#print axioms exceptional_parameter
#print axioms positive_quadrants
#print axioms chart_weights
#print axioms normalized_weight
#print axioms root_multiplicity
#print axioms contact_self
#print axioms contact_other
#print axioms contact_relation
#print axioms primitive_euler
#print axioms intersection_average
#print axioms order_gap
#print axioms polar_formula
#print axioms filter_estimate
#print axioms repeated_interval
#print axioms other_interval
#print axioms cubic_bounds
#print axioms non_diagonal
#print axioms non_diagonal_pos
#print axioms total_branches
#print axioms balance
#print axioms forced_contact
#print axioms far_points
#print axioms power_difference
#print axioms seven_lt_eight
#print axioms even_odd
#print axioms affine_series
#print axioms affine_variation
#print axioms eta_check
#print axioms contact_double
#print axioms repeated_first
#print axioms repeated_second
#print axioms local_jacobian
#print axioms local_cases
#print axioms residue_small
#print axioms forbidden_remainder
#print axioms integer_filter
#print axioms relation_projection
#print axioms relation_right
#print axioms cusp_minor
#print axioms order_divides_two
#print axioms signed_options
#print axioms positive_one
#print axioms positive_two
#print axioms negative_one
#print axioms negative_two
#print axioms signs_force_last
#print axioms quotient_eq
#print axioms quotient_jacobian
#print axioms fibre_degree
#print axioms partialX_degree
#print axioms hamilton_degree
#print axioms iterate_hamilton_degree
#print axioms rectangular_bound
#print axioms strict_shrink
#print axioms vertical_shrink
#print axioms cyclic_bound

end Contacts
