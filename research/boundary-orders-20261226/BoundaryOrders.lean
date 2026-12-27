import Mathlib.Algebra.Field.ZMod
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Order.Interval.Finset.Nat
open Finset
namespace BoundaryOrders

section Endpoints

theorem degree_rows {s : Finset ℕ} {r a f b : ℕ → ℚ}
    {L w C n : ℚ} (ha : ∑ i ∈ s, r i * a i = L)
    (hn : n = w + L*C*w)
    (hf : ∀ i ∈ s, f i = a i*C*w-b i) :
    n - ∑ i ∈ s, r i * f i = w + ∑ i ∈ s, r i * b i := by
  rw [hn, ← ha, Finset.sum_mul, Finset.sum_mul]
  have eq : (∑ i ∈ s, r i * f i) =
      (∑ i ∈ s, r i * a i * C * w) - ∑ i ∈ s, r i * b i := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i hi => by rw [hf i hi]; ring
  rw [eq]
  ring

theorem surplus_height {w j F B : ℚ}
    (hw : 2 ≤ w) (hj : 1 ≤ j) (hf : 1 ≤ F) (hb : w - 1 ≤ B) :
    0 ≤ F * B - 1 / j := by
  have hu : 1 / j ≤ 1 := (div_le_iff₀ (by linarith : 0 < j)).mpr (by linarith)
  nlinarith [mul_nonneg (show 0 ≤ F - 1 by linarith) (show 0 ≤ B by linarith)]

theorem positive_residual {s : Finset ℕ} {r b : ℕ → ℚ} {w : ℚ}
    (hw : 0 < w) (hr : ∀ i ∈ s, 0 ≤ r i) (hb : ∀ i ∈ s, 0 ≤ b i) :
    0 < w + ∑ i ∈ s, r i * b i := by
  exact add_pos_of_pos_of_nonneg hw
    (Finset.sum_nonneg fun i hi => mul_nonneg (hr i hi) (hb i hi))

theorem compensation {w b E a k F R : ℤ}
    (hw : w=F*b) (hb : b=E-a*k) (hr : R=E*F) :
    w + a*F*k = R := by rw [hw, hb, hr]; ring

theorem vertical_line_poles {w E a k F B X : ℤ}
    (hw : w+a*F*k=E) (hb : B=k*(w-1)+X) :
    w + B - 1 + (1+k)*a*(F*k) = (1+k)*(E-1)+X := by
  rw [← hw, hb]
  ring

theorem full_orbit {g E b A m n : ℕ}
    (hg : 0 < g) (hm : m*g=b*E) (hn : n*g=A) :
    (m*g=b*E) ∧ (n*(b*E)=m*A) ∧ g ≠ 0 := by
  refine ⟨hm, ?_, hg.ne'⟩
  rw [← hm, ← hn]
  ring

theorem orbit_degree (E A : ℕ) (hE : E ≠ 0) :
    let g := Nat.gcd E A
    g * (E / g) = E ∧ g * (A / g) = A ∧ 0 < g := by
  exact ⟨Nat.mul_div_cancel' (Nat.gcd_dvd_left E A),
         Nat.mul_div_cancel' (Nat.gcd_dvd_right E A),
         Nat.gcd_pos_of_pos_left A (Nat.pos_of_ne_zero hE)⟩

theorem integer_height {d D C : ℤ} (hd : 2*d=C+1) (hD : 2*D=C+1) :
    d=D ∧ C%2=1 := by omega

end Endpoints


section LocalNorm

theorem no_multiple_period {c k : ℤ} (hc : 1 ≤ c) (hk : 0 ≤ k)
    (he : c + k*(c-1) ≤ k) : c = 1 := by
  by_contra h
  have : 0 ≤ k * (c-2) := mul_nonneg hk (by omega)
  nlinarith

theorem marked_majority {A B : Finset ℕ} {p : ℕ → ℕ}
    (hp : ∀ i ∈ B, 1 ≤ p i)
    (he : A.card = 1 + ∑ i ∈ B, p i) : B.card < A.card := by
  have hl : ∑ _i ∈ B, (1:ℕ) ≤ ∑ i ∈ B, p i := Finset.sum_le_sum hp
  simp only [Finset.sum_const, smul_eq_mul, mul_one] at hl
  omega

theorem incompatible_majorities {n a b : ℕ}
    (ha : n < 2*a) (hb : n < 2*b) : n < a+b := by omega

theorem root_slope {M Φ h d : ℚ} (hp : 0 < Φ) (hm : 0 < M)
    (hh : 0 < h) (eq : d*Φ + M*h = 0) : d < 0 := by
  by_contra! hn
  have hm' := mul_pos hm hh
  have hd := mul_nonneg hn hp.le
  linarith

theorem preserve_ratio {M Φ h x y : ℚ} (eq : y*Φ = -M*h) :
    (h+x*y)*Φ = h*(Φ-x*M) := by
  linear_combination x * eq

theorem cannot_rejoin {d h x y : ℚ}
    (hd : h < d) (hx : 0 ≤ x) (hy : y < 0) : h + x*y < d+x := by
  nlinarith [mul_nonpos_of_nonneg_of_nonpos hx hy.le]

theorem min_weight {h u M V : ℚ}
    (hu : u = h*V) : (h*(-M))*V-u*(-M) = 0 := by
  rw [hu]
  ring

theorem weighted_flow {M V d t b : ℚ} :
    V*(t-b*M) - (t*d+b*V)*(-M) = t*(V+d*M) := by ring

theorem balance_at_vertex {s : Finset ℕ} {r φ H u : ℚ}
    {b j : ℕ → ℚ}
    (hr : r = φ*(u - ∑ i ∈ s, b i)) :
    r = (φ*u-H*(∑ i ∈ s, j i)) -
        ∑ i ∈ s, (φ*b i-H*j i) := by
  rw [hr, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum]
  ring

theorem split_contribution {s : Finset ℕ} {r d φ b : ℚ}
    {m p : ℕ → ℚ}
    (hp : ∀ i ∈ s, p i * φ = d * m i)
    (hr : r = φ*(1-b+∑ i ∈ s, p i)) :
    r=(1-b)*φ+d*(∑ i ∈ s, m i) := by
  have e : (∑ i ∈ s, p i)*φ=d*(∑ i ∈ s, m i) := by
    rw [Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl hp
  rw [hr, ← e]
  ring

theorem first_binary {x y f n R : ℤ}
    (hx : 0 < x) (hy : 0 < y) (hf : 0 < f) (hn : 1 ≤ n)
    (hr : R = n*(f+x+y)-(f+x)-(f+y)) (hp : 0 ≤ R) :
    2 ≤ n ∧ x + y ≤ R := by
  have h2 : 2 ≤ n := by
    by_contra ht
    have h1 : n=1 := by omega
    rw [h1] at hr
    omega
  refine ⟨h2, ?_⟩
  nlinarith [mul_nonneg (show 0 ≤ n-2 by omega) (show 0 ≤ f+x+y by omega)]

theorem two_orders_one_period {A n c l s : ℕ}
    (h : Nat.Coprime l s)
    (hl : A ∣ n*c*l) (hs : A ∣ n*c*s) :
    A ∣ n*c := by
  have he := Nat.dvd_gcd hl hs
  rw [Nat.gcd_mul_left, h.gcd_eq_one, mul_one] at he
  exact he

end LocalNorm

section Heights

theorem normalizing_product (n N : ℚ) :
    (N+1)*(N*n+1)-2*N*(n+1)=(N-1)*(N*n-1) := by ring

theorem positive_step {n N : ℚ} (hn : 1 ≤ n) (hN : 2 ≤ N) :
    0 < (N+1)*(N*n+1)-2*N*(n+1) := by
  rw [normalizing_product]
  have : 0 ≤ (N-2)*(n-1) := mul_nonneg (by linarith) (by linarith)
  exact mul_pos (by linarith) (by nlinarith)

theorem second_radius {N : ℚ} (hN : 5 ≤ N) : 1+N < (N-1)^2/2 := by
  nlinarith [sq_nonneg (N-5)]

theorem divided_gap {l n s e b : ℤ}
    (hs : s-1 < l*n) (he : 0 < e) :
    -l*(n*e+b) < -l*b-(s-1)*e := by
  nlinarith [mul_lt_mul_of_pos_right hs he]

theorem tied_block {n N H lam r s : ℤ}
    (hn : 0 < N) (hr : 0 < r)
    (hx : H ≤ lam*(N*r+1))
    (hl : (s*N+1)*(N*r+1) ≤ H)
    (ht : 3*lam ≤ N*n+1) : 3*s < n := by
  have mulh : 0 < N*r+1 := by positivity
  have h : s*N+1 ≤ lam := le_of_mul_le_mul_right (hl.trans hx) mulh
  by_contra! hns
  nlinarith [mul_le_mul_of_nonneg_right hns hn.le]

theorem genus_at_successor (d m u : ℤ) :
    (u-1)*(d*u-2)+2*(u+1)*(d*u-1)-m*(u+1)*u =
    (3*d-m)*u^2+(d-m-4)*u := by ring

theorem finite_pole_cap {d m u A : ℤ}
    (hd : 0 < d) (hm : 3*d < m) (hu : 0 < u)
    (hf : 0 ≤ (u-1)*(d*u-2)+2*A*(d*u-1)-m*A*(A-1)) :
    A ≤ u := by
  by_contra! h
  have h1 : (3*d-m)*u^2 ≤ 0 :=
    mul_nonpos_of_nonpos_of_nonneg (by linarith) (sq_nonneg _)
  have h2 : (d-m-4)*u < 0 := mul_neg_of_neg_of_pos (by linarith) hu
  have hm' : 0 < m := by omega
  have h3 : 0 ≤ (A-u-1)*(m*(A+u)-2*(d*u-1)) := by
    apply mul_nonneg (by omega)
    nlinarith [mul_nonneg (show 0 ≤ m-2*d by omega) hu.le,
      mul_nonneg hm'.le (show 0 ≤ A-u by omega)]
  nlinarith [genus_at_successor d m u]

theorem global_pole_bound {A u H B : ℤ}
    (hu : 0 < u) (hb : 0 ≤ B) (ha : A ≤ u)
    (he : (H+1)*u ≤ B*(2*u+A)) : H+1 ≤ 3*B := by
  apply le_of_mul_le_mul_right _ hu
  nlinarith [mul_le_mul_of_nonneg_left ha hb]

theorem far_primitive {u v K n r B H : ℤ}
    (hu : 0 < u) (hv : 0 ≤ v) (hr : 1 ≤ r) (hn : 0 ≤ n)
    (he : r*v ≤ u) (hb : B ≤ K)
    (hp : (H+1)*u ≤ B*(u-r*v)+(r*K+n)*v) : H+1 ≤ K+n := by
  have h1 : v ≤ u := by nlinarith [mul_nonneg (show 0 ≤ r-1 by omega) hv]
  apply le_of_mul_le_mul_right _ hu
  nlinarith [mul_le_mul_of_nonneg_left h1 hn,
    mul_le_mul_of_nonneg_right hb (show 0 ≤ u-r*v by omega)]

theorem required_far {N n r : ℤ} (hn : 1 ≤ n) (hr : 1 ≤ r) (hs : n+3 ≤ N) :
    N*n+1+n < (N+1)*(N*r+1)+1 := by
  have hN : 0 < N := by omega
  have h : n+3 ≤ N*r := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_left h hN.le]

end Heights

section TwoCharts

theorem aggregate_height {N n r s d : ℤ}
    (hn : 1 ≤ n) (hr : 1 ≤ r) (hd : 1 ≤ d)
    (hs : 1 ≤ s) (he : N = d*(n+1)+2)
    (hc : 3 ≤ d*r*s) :
    3*(N*n+1) < (s*N+1)*(N*r+1)+1 := by
  have hN : 0 < N := by nlinarith
  have h1 : 3*(n+1) ≤ N*r*s := by
    rw [he]
    nlinarith [mul_le_mul_of_nonneg_right hc (show 0 ≤ n+1 by omega),
      mul_nonneg (show 0 ≤ r by omega) (show 0 ≤ s by omega)]
  nlinarith [mul_le_mul_of_nonneg_left h1 hN.le]

theorem one_finite_pole_threshold {n N : ℤ}
    (hn : 4 ≤ n) (he : N=2*n+4)
    (hc : (N+1)^2+1 ≤ 3*(n*(N-1)+1)) : 20 ≤ N ∧ 8 ≤ n := by
  subst N
  have : 8 ≤ n := by
    by_contra! h
    nlinarith [mul_nonneg (show 0 ≤ n-4 by omega) (show 0 ≤ 7-n by omega)]
  omega

theorem logarithmic_degree {N d j : ℤ} :
    (1-(N-d)) + (2*d+3) + (N-j-1) = 3*d+3-j := by ring

theorem log_error {A B T R Rd J Jd D Dd : ℚ}
    (ha : A*Jd=B*J)
    (hd : D=J-T*R) (hdd : Dd=Jd-T*Rd) :
    A*Dd-B*D=T*(B*R-A*Rd) := by
  rw [hd,hdd]
  linear_combination ha

theorem disk_weight {m N d j u w : ℤ}
    (hd : 0 < d) (hm : 2*d < m) (hN : 2*d < N)
    (hj : j=0 ∨ j=1)
    (hu : u ≤ 2*d)
    (hw : N+m ≤ w)
    (he : w=j*m+u) : False := by
  rcases hj with h|h <;> rw [h] at he <;> linarith

theorem tail_margin {M L J x t : ℚ} (hm : M = L+x) (hx : t < x)
    (hj : 0 < J) : L/J < (M-t)/J := by
  exact (div_lt_div_iff_of_pos_right hj).mpr (by linarith)

theorem nonintegral_exclusion {L B k : ℚ}
    (hb : k < B) (hl : L ≤ B+k) : L < 2*B := by linarith

theorem tail_index {n N J s : ℤ} (hn : J ≤ n+2) (hs : s ≤ n*(N-1)) :
    J ≤ N*n+2-s := by nlinarith

theorem double_conic {n N H B : ℤ} (hn : 0 < n)
    (he : N=n+3) (hb : B ≤ n*N+1)
    (hh : (2*N+1)*(N+1) ≤ H) :
    4*B < 2*(H+1) := by
  subst N
  nlinarith

theorem odd_pole {n k l : ℤ} (hl : l%2=1) (hk : (k*l)%2=0)
    (hp : (l*(n*(n+3-k)+1))%2=0) : False := by
  obtain ⟨x,hx⟩ : ∃ x : ℤ, l=2*x+1 := ⟨l/2,by omega⟩
  have hk' : k*l=2*(k*x)+k := by rw [hx]; ring
  rw [hk'] at hk
  obtain ⟨y,hy⟩ : ∃ y : ℤ, k=2*y := ⟨k/2,by omega⟩
  have h : n%2=0 ∨ n%2=1 := by omega
  rcases h with h|h
  · obtain ⟨z,hz⟩ : ∃ z : ℤ, n=2*z := ⟨n/2,by omega⟩
    have e : l*(n*(n+3-k)+1)=2*(l*z*(n+3-k)+x)+1 := by rw [hx,hz]; ring
    rw [e] at hp
    omega
  · obtain ⟨z,hz⟩ : ∃ z : ℤ, n=2*z+1 := ⟨n/2,by omega⟩
    have e : l*(n*(n+3-k)+1)=2*(l*n*(z+2-y)+x)+1 := by rw [hx,hz,hy]; ring
    rw [e] at hp
    omega

end TwoCharts

section RationalOrders

theorem weighted_span {N n H r s : ℤ} (hN : n+3 ≤ N) (hn : 1 ≤ n)
    (hs : 1 ≤ s) (hr : 1 ≤ r) (hh : (s*N+1)*(N*r+1) ≤ H)
    (ht : 2*n+2 ≤ N*r*s) : 2*(N*n+1) < H+1 := by
  have h0 : 0 < N := by linarith
  nlinarith [mul_le_mul_of_nonneg_left ht h0.le]

theorem ball_threshold {d J M T F a : ℚ} (h : d=J+1)
    (h2 : a ≤ d*T) (h3 : M+T-a ≤ F) : M-J*T ≤ F := by
  subst d
  nlinarith

theorem one_ball {m d : ℤ} (hm : 2*d < m)
    {n : ℤ} (hn : n ≤ 2*d) (he : m ≤ n) : False := by omega

theorem fraction_identity {a l μ y : ℚ}
    (hl : 1-l*y ≠ 0) (hm : 1-μ*y ≠ 0) :
    (1-a*y)/((1-l*y)*(1-μ*y)) =
      1/(1-μ*y)+(l-a)*y/((1-l*y)*(1-μ*y)) := by
  have hp := mul_ne_zero hl hm
  rw [div_eq_iff hp, add_mul, div_mul_cancel₀ _ hp, mul_comm (1-l*y),
      ← mul_assoc, div_mul_cancel₀ _ hm]
  ring

theorem first_conic_difference {z x e d r s b l c : ℚ}
    (h : z*x=c) (h1 : z-e ≠ 0) (h2 : x-e ≠ 0)
    (hd : d = r-s-l/(c-e*(z+x)+e^2)) :
    z*r+b+x*s+l/(z-e)-(x*r+b+z*s+l/(x-e)) =
      (z-x)*d := by
  have hx : c-e*(z+x)+e^2=(z-e)*(x-e) := by rw [← h]; ring
  rw [hd,hx]
  field_simp
  ring

theorem aggregate_strict {n x k j : ℤ}
    (hn : 4 ≤ n) (hx : n ≤ x) (hk : 1 ≤ k)
    (hj : j ≤ k) : 0 < k*x-j := by
  nlinarith [mul_le_mul_of_nonneg_left hx (show 0 ≤ k by omega)]

theorem degree_count {v u H N R L : ℤ}
    (he : L=u+v) (hh : (H-N)*u ≤ N*(v-R)) :
    H*u + N*R ≤ N*L := by
  rw [he]
  linarith

theorem weighted_first_term {α β h s : ℚ} (hh : h ≠ 0) (hs : s ≠ 0)
    (he : α=h*s*β) (ha : α=0) : β=0 := by
  exact (mul_eq_zero.mp (he.symm.trans ha)).resolve_left (mul_ne_zero hh hs)

end RationalOrders

section Interpolation
open Polynomial

variable {R K : Type} [CommRing R] [IsDomain R] [Field K]
variable {ι : Type} [Fintype ι]

theorem monic_interpolant (f : R →+* K) (u : ι → R)
    (hu : Function.Injective (fun i => f (u i)))
    (D : R[X]) (J : K[X]) (hj : J.natDegree < Fintype.card ι)
    (he : ∀ i, J.eval (f (u i)) = f (D.eval (u i))) :
    ∃ V : R[X], V.natDegree < Fintype.card ι ∧ J = V.map f := by
  classical
  let B : R[X] := ∏ i, (X - C (u i))
  have hm : B.Monic := monic_prod_X_sub_C u univ
  have hn : B.natDegree = Fintype.card ι := by
    dsimp [B]
    rw [natDegree_prod_of_monic _ _ (fun i _ => monic_X_sub_C (u i))]
    simp
  have hb (i : ι) : B.eval (u i) = 0 := by
    dsimp [B]
    rw [eval_prod]
    exact Finset.prod_eq_zero (mem_univ i) (by simp)
  let V := D %ₘ B
  have hd : V.natDegree < Fintype.card ι := by
    by_cases hv : V = 0
    · rw [hv,natDegree_zero]
      omega
    apply (natDegree_lt_iff_degree_lt hv).mpr
    rw [← hn, ← degree_eq_natDegree hm.ne_zero]
    exact degree_modByMonic_lt _ hm
  refine ⟨V,hd,?_⟩
  apply eq_of_natDegree_lt_card_of_eval_eq J (V.map f) hu
  · intro i
    change eval (f (u i)) J = eval (f (u i)) (V.map f)
    rw [he, eval_map, eval₂_at_apply]
    have h := congrArg (eval (u i)) (modByMonic_add_div D B)
    rw [eval_add, eval_mul, hb,zero_mul,add_zero] at h
    exact congrArg f h.symm
  exact max_lt hj (lt_of_le_of_lt natDegree_map_le hd)

omit [IsDomain R] in
theorem scaled_integral_evaluation (f : R →+* K) (x y : R) (hy : f y ≠ 0)
    (D : R[X]) (k : ℕ) (hd : D.natDegree ≤ k) :
    ∃ a : R, f a = (f y)^k * eval (f x / f y) (D.map f) := by
  refine ⟨∑ i ∈ range (k+1), D.coeff i * x^i * y^(k-i),?_⟩
  have hdm : (D.map f).natDegree < k+1 :=
    Nat.lt_succ_of_le (natDegree_map_le.trans hd)
  rw [map_sum, eval_eq_sum_range' hdm, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i hi
  have hi' : i ≤ k := Nat.le_of_lt_succ (mem_range.mp hi)
  rw [map_mul,map_mul,map_pow,map_pow,coeff_map,div_pow,
    ← pow_sub_mul_pow (f y) hi']
  field_simp

theorem outside_interpolation (f : R →+* K) (u : ι → R)
    (hu : Function.Injective (fun i => f (u i))) (x y : R) (hy : f y ≠ 0)
    (D : R[X]) (value : K)
    (hout : ∀ a : R, f a ≠ (f y)^(Fintype.card ι - 1) * value) :
    ¬ ∃ J : K[X], J.natDegree < Fintype.card ι ∧
      (∀ i, J.eval (f (u i)) = f (D.eval (u i))) ∧
      J.eval (f x / f y) = value := by
  rintro ⟨J,hj,he,hx⟩
  obtain ⟨V,hv,rfl⟩ := monic_interpolant f u hu D J hj he
  obtain ⟨a,ha⟩ := scaled_integral_evaluation f x y hy V (Fintype.card ι - 1) (by omega)
  rw [hx] at ha
  exact hout a ha

end Interpolation

#print axioms degree_rows
#print axioms surplus_height
#print axioms positive_residual
#print axioms compensation
#print axioms vertical_line_poles
#print axioms full_orbit
#print axioms orbit_degree
#print axioms integer_height
#print axioms no_multiple_period
#print axioms marked_majority
#print axioms incompatible_majorities
#print axioms root_slope
#print axioms preserve_ratio
#print axioms cannot_rejoin
#print axioms min_weight
#print axioms weighted_flow
#print axioms balance_at_vertex
#print axioms split_contribution
#print axioms first_binary
#print axioms two_orders_one_period
#print axioms normalizing_product
#print axioms positive_step
#print axioms second_radius
#print axioms divided_gap
#print axioms tied_block
#print axioms genus_at_successor
#print axioms finite_pole_cap
#print axioms global_pole_bound
#print axioms far_primitive
#print axioms required_far
#print axioms aggregate_height
#print axioms one_finite_pole_threshold
#print axioms logarithmic_degree
#print axioms log_error
#print axioms disk_weight
#print axioms tail_margin
#print axioms nonintegral_exclusion
#print axioms tail_index
#print axioms double_conic
#print axioms odd_pole
#print axioms weighted_span
#print axioms ball_threshold
#print axioms one_ball
#print axioms fraction_identity
#print axioms first_conic_difference
#print axioms aggregate_strict
#print axioms degree_count
#print axioms weighted_first_term
#print axioms monic_interpolant
#print axioms scaled_integral_evaluation
#print axioms outside_interpolation

end BoundaryOrders
