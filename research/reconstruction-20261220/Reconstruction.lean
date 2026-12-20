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
open Finset
namespace Reconstruction

section CriticalDegree

theorem degree_pair (n d : ℕ) (h : 2*n=4*d) (hn : n%3=2) (hd : 2 ≤ d) :
    n=2*d ∧ d%3=1 ∧ 4 ≤ d ∧ (d+2)%3=0 ∧ (n+1)%3=0 ∧
    d+2 < n+1 ∧ n+1 < 3*d := by omega

theorem root_three (n d : ℕ) (h : 2*n=4*d) (hn : n%3=2) (hd : 2 ≤ d) :
    (n-2)/3 > (d-1)/3 ∧ 0 < (d-1)/3 := by omega

theorem terminal (n N : ℕ) (hn : n%3≠2) (he : (2*N)%3=n%3) :
    N%3≠1 := by omega

theorem no_odd_four (m r : ℕ) (hp : 0 < m) (he : 2*m-1=4*r) : False := by
  omega

theorem third_limit (u v : ℚ) (h₁ : u ≤ v) (h₂ : 2*u-1 ≤ v)
    (h : 3*u-1 ≥ 2*v) : u=1 ∧ v=1 := by
  constructor <;> linarith

theorem cubes_and_four (d n e : ℕ) (he : 4*d=1+n+e)
    (h₁ : e%3=0) (h₂ : n%3≠2) : d%3≠0 := by omega

theorem third_order (k r : ℕ) (h : 4*k=2+3*r) : k%3=2 := by omega

theorem derivative_bound (g h l : ℕ) (hdeg : 2+3*h+4*l ≤ h+4*g) :
    l < g ∧ l < 3*g := by omega

theorem order_division (i j : ℕ) (hi : i%3=0) (hj : j%3=0) :
    (i+j)%3=0 := by omega

theorem slope_pass (L : List ℕ) (n : ℕ) (hn : n%3=2)
    (h : ∀ i ∈ L, ∀ j ∈ L, i%3=j%3) (ha : n∈L) :
    ∀ i ∈ L, i%3=2 := by
  intro i hi
  exact (h i hi n ha).trans hn

theorem through_all_slopes (q : ℕ → ℕ) (t : ℕ)
    (h : ∀ i, i<t → q (i+1)%3=q i%3) : q t%3=q 0%3 := by
  induction t with
  | zero => rfl
  | succ n ih =>
    rw [h n (Nat.lt_succ_self n), ih (fun i hi => h i (by omega))]

theorem projected_high {K : Type*} [Field K] (α k₁ X Y : K)
    (hx : X ≠ 0) (hy : Y ≠ 0)
    (hp : α*X=0) (hw : k₁*Y=0)
    (h : α ≠ 0 ∨ k₁ ≠ 0) : False := by
  have a := (mul_eq_zero.mp hp).resolve_right hx
  have b := (mul_eq_zero.mp hw).resolve_right hy
  exact h.elim (fun f => f a) (fun f => f b)

end CriticalDegree

section InitialValues

theorem scaled_third (D B c d w r s : ℚ) (hr : r^4=3) :
    (3*(s^2*D)^2-2*w*(s^2*D)*(s^2*d)-
      (6*B^2-6*(s*c)*B-w)*(s^2*D)+
      3*(B^4-2*(s*c)*B^3-w*B^2+2*(s*c)*w^2*B-w^3)) =
      (3*s^4*D^2-2*w*s^4*D*d+w*s^2*D+(r*B)^4+
       6*s*c*w^2*B-3*w^3-
       2*r^2*(r*B)^2*s^2*D+2*r^3*c*(r*B)*s^3*D-
       2*r*c*(r*B)^3*s-r^2*w*(r*B)^2) := by
  linear_combination (-B^4+2*B^2*s^2*D-2*c*B*s^3*D+2*c*B^3*s+w*B^2)*hr

theorem homogeneous_three (a c S t p q V W T : ℚ) :
    S*(p^3+S*q^3+S^2*t^3)*(q^3-S*t^3+a)+
      (V^3+S*W^3+S^2*T^3)*c =
    S*(p^3*(q^3+a)-S^3*t^6+c*W^3)+
      S^2*(q^3*(q^3+a)-p^3*t^3+c*T^3)+
      (S^3*a*t^3+c*V^3) := by ring

theorem g584_derivative (z H L L' : ℚ) :
    2*z*H^3*L^4+z^2*H^3*4*L^3*L' =
    z*H^3*L^3*(2*L+z*L')+3*z^2*H^3*L^3*L' := by ring

theorem pure_square {K : Type*} [Field K] (q x : K)
    (h : q*(q+1) = -x^2) :
    (2*q+1)^2+(2*x)^2=1 := by
  linear_combination 4*h

theorem start_degrees (n q : ℕ) (he : q+1=2*n)
    (hn : n%3≠1) : q%6≠1 := by omega

end InitialValues

section Projection
open Polynomial
variable {K : Type*} [Field K]

noncomputable def wt (p : K[X]) : K[X] := X * derivative p

noncomputable def project (p : K[X]) : K[X] := p - wt (wt p)

theorem wt_coeff (p : K[X]) (i : ℕ) : (wt p).coeff i = p.coeff i * (i:K) := by
  cases i with
  | zero => simp [wt]
  | succ i => rw [wt, coeff_X_mul, coeff_derivative, Nat.cast_succ]

theorem cast_cube [CharP K 3] (n : ℕ) : (n:K)^3 = (n:K) := by
  have h3 : (3:K) = 0 := by simpa using CharP.cast_eq_zero K 3
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ]
    linear_combination ih + ((n:K)^2 + (n:K))*h3

theorem project_coeff (p : K[X]) (i : ℕ) :
    (project p).coeff i = p.coeff i*(1-(i:K)^2) := by
  rw [project, coeff_sub, wt_coeff, wt_coeff]
  ring

theorem project_keep [CharP K 3] (p : K[X]) {i : ℕ} (h : 3 ∣ i) :
    (project p).coeff i=p.coeff i := by
  rw [project_coeff, (CharP.cast_eq_zero_iff K 3 i).mpr h]
  ring

theorem project_degree (p : K[X]) :
    (project p).natDegree ≤ p.natDegree := by
  by_contra! h
  have hp : project p ≠ 0 := by
    intro h0
    rw [h0,natDegree_zero] at h
    omega
  have hw := project_coeff p (project p).natDegree
  rw [coeff_natDegree, coeff_eq_zero_of_natDegree_lt h, zero_mul] at hw
  exact (leadingCoeff_ne_zero.mpr hp) hw

theorem project_add (p q : K[X]) :
    project (p+q) = project p + project q := by
  ext i
  simp only [project_coeff, coeff_add]
  ring

theorem project_sub (p q : K[X]) :
    project (p-q) = project p - project q := by
  ext i
  simp only [project_coeff, coeff_sub]
  ring

theorem project_wt [CharP K 3] (p : K[X]) : project (wt p)=0 := by
  ext i
  rw [project_coeff, wt_coeff, coeff_zero]
  linear_combination -(p.coeff i)*(cast_cube (K:=K) i)

theorem project_square [CharP K 3] (p : K[X]) : project (X*p*derivative p)=0 := by
  have h : wt (p^2) = X*p*derivative p+X*p*derivative p := by
    rw [wt, sq, derivative_mul]
    ring
  have h₂ : (2:K) ≠ 0 := by
    have hh : ¬(3 ∣ (2:ℕ)) := by decide
    simpa using mt (CharP.cast_eq_zero_iff K 3 2).mp hh
  have h0 := project_wt (p^2)
  rw [h,project_add] at h0
  ext i
  have he := congrArg (fun r : K[X] => r.coeff i) h0
  simp only [coeff_add,coeff_zero] at he
  rw [coeff_zero]
  apply (mul_eq_zero.mp (show (2:K) * (project (X*p*derivative p)).coeff i = 0 by
    rw [two_mul]
    exact he)).resolve_left h₂

theorem wt_cube [CharP K 3] (p q : K[X]) : wt (p^3*q)=p^3*wt q := by
  have h3 : (3:K) = 0 := by simpa using CharP.cast_eq_zero K 3
  rw [wt,derivative_mul,derivative_pow,wt]
  norm_num
  rw [h3,map_zero]
  ring

theorem project_fourth [CharP K 3] (p : K[X]) : project (p^4)=p^3*project p := by
  rw [show p^4=p^3*p by ring,project,wt_cube,wt_cube,project]
  ring

end Projection

section ProjectEndpoint
open Polynomial
variable {K : Type*} [Field K] [CharP K 3]

theorem projected_relation (p a : K[X]) (b c t : K)
    (he : X*p*(derivative p+C b)+a^4+C c*(X^2*a)-C t*X^3=0) :
    a^3*project a + project (C b*(X*p)+C c*(X^2*a)-C t*X^3) = 0 := by
  have h : X*p*derivative p+a^4+(C b*(X*p)+C c*(X^2*a)-C t*X^3)=0 := by
    linear_combination he
  have h0 := congrArg project h
  have hz : project (0:K[X])=0 := by simp [project,wt]
  rw [project_add,project_add,project_square,project_fourth,hz,zero_add] at h0
  exact h0

theorem project_endpoint (p a : K[X]) (b c t : K)
    (hp : p ≠ 0) (ha : a ≠ 0)
    (hd : 2 ≤ a.natDegree) (hn : p.natDegree%3=2)
    (hdeg : 2*p.natDegree = 4*a.natDegree)
    (hbc : b ≠ 0 ∨ c ≠ 0)
    (he : X*p*(derivative p+C b)+a^4+C c*(X^2*a)-C t*X^3=0) :
    False := by
  obtain ⟨hnd,hmod,hmin,hdiv,hdiv',hsmall,hbig⟩ := degree_pair _ _ hdeg hn hd
  let R : K[X] := C b*(X*p)+C c*(X^2*a)-C t*X^3
  have hX : (C b*(X*p)).natDegree ≤ 1+p.natDegree := by
    exact (natDegree_C_mul_le _ _).trans (natDegree_mul_le.trans (by simp))
  have hY : (C c*(X^2*a)).natDegree ≤ 2+a.natDegree := by
    exact (natDegree_C_mul_le _ _).trans (natDegree_mul_le.trans (by simp))
  have hZ : (C t*X^3).natDegree ≤ 3 := by
    exact (natDegree_C_mul_le _ _).trans (by simp)
  have hr : R.natDegree ≤ p.natDegree+1 := by
    exact (natDegree_sub_le_of_le (natDegree_add_le_of_le hX hY) hZ).trans (by omega)
  have hr' : (project R).natDegree < 3*a.natDegree := by
    have := project_degree R
    omega
  have eq : a^3*project a+project R=0 := projected_relation p a b c t he
  have hz : project a=0 := by
    by_contra h
    have hh := congrArg Polynomial.natDegree (eq_neg_of_add_eq_zero_left eq)
    rw [natDegree_neg,natDegree_mul (pow_ne_zero 3 ha) h, natDegree_pow] at hh
    omega
  rw [hz,mul_zero,zero_add] at eq
  have hb : b=0 := by
    have hn' : 3 ∣ p.natDegree+1 := Nat.dvd_of_mod_eq_zero hdiv'
    have hc := project_keep R hn'
    rw [eq,coeff_zero] at hc
    unfold R at hc
    rw [coeff_sub,coeff_add,coeff_eq_zero_of_natDegree_lt (p:=C c*(X^2*a)) (show
      (C c*(X^2*a)).natDegree < p.natDegree+1 by omega),
      coeff_eq_zero_of_natDegree_lt (p:=C t*X^3) (show (C t*X^3).natDegree < p.natDegree+1 by omega),
      coeff_C_mul,coeff_X_mul,coeff_natDegree,add_zero,sub_zero] at hc
    exact (mul_eq_zero.mp hc.symm).resolve_right (leadingCoeff_ne_zero.mpr hp)
  have hc : c=0 := by
    have hd' : 3 ∣ a.natDegree+2 := Nat.dvd_of_mod_eq_zero hdiv
    have hw := project_keep R hd'
    rw [eq,coeff_zero] at hw
    unfold R at hw
    rw [hb,map_zero,zero_mul,zero_add,coeff_sub,
      coeff_eq_zero_of_natDegree_lt (p:=C t*X^3) (show (C t*X^3).natDegree < a.natDegree+2 by omega),
      coeff_C_mul,coeff_X_pow_mul,coeff_natDegree,sub_zero] at hw
    exact (mul_eq_zero.mp hw.symm).resolve_right (leadingCoeff_ne_zero.mpr ha)
  exact hbc.elim (fun h => h hb) (fun h => h hc)

end ProjectEndpoint

section Denominator
open Polynomial
variable {K : Type*} [Field K] [CharP K 3]

theorem cube_removal (x y p : K[X]) (hy : y ≠ 0)
    (hp : p ≠ 0) (hc : IsCoprime y x)
    (he : wt p*y^2+p*x^2=0) :
    ∃ w : K[X], p=y^3*w ∧ w ≠ 0 ∧ wt w*y^2+w*x^2=0 := by
  have hdiv : y^2 ∣ p := by
    apply (hc.pow (m:=2) (n:=2)).dvd_of_dvd_mul_right (y:=p)
    exact ⟨-wt p, by linear_combination he⟩
  obtain ⟨v,hv⟩ := hdiv
  have hw : y ∣ wt p := by
    rw [hv, wt, sq, derivative_mul, derivative_mul]
    exact ⟨X*(2*derivative y*v+y*derivative v), by ring⟩
  have he' : wt p+v*x^2=0 := by
    apply mul_left_cancel₀ (pow_ne_zero 2 hy)
    linear_combination he - x^2*hv
  have hdiv' : y ∣ v := by
    apply (hc.pow_right (n:=2)).dvd_of_dvd_mul_right (y:=v)
    exact (dvd_add_right hw).mp (by rw [he']; exact dvd_zero y)
  obtain ⟨w, hw'⟩ := hdiv'
  have h : p=y^3*w := by rw [hv,hw']; ring
  have hn : w ≠ 0 := by
    intro hz
    rw [hz,mul_zero] at h
    exact hp h
  refine ⟨w,h,hn,?_⟩
  rw [h,wt_cube] at he
  apply mul_left_cancel₀ (pow_ne_zero 3 hy)
  linear_combination he

theorem denominator_constant (x y p : K[X]) (hy : y ≠ 0)
    (hp : p ≠ 0) (hc : IsCoprime y x)
    (he : wt p*y^2+p*x^2=0) : y.natDegree=0 := by
  by_contra hne
  suffices h : ∀ n : ℕ, ∀ q : K[X], q ≠ 0 → wt q*y^2+q*x^2=0 →
                       n ≤ q.natDegree from by
    have := h (p.natDegree+1) p hp he
    omega
  intro n
  induction n with
  | zero => exact fun q _ _ => Nat.zero_le _
  | succ n ih =>
    intro q hq hqe
    obtain ⟨w,h,hw,hw'⟩ := cube_removal x y q hy hq hc hqe
    have := ih w hw hw'
    rw [h, natDegree_mul (pow_ne_zero 3 hy) hw, natDegree_pow]
    omega

theorem coeff_same_class (p : K[X]) (a : K)
    (he : wt p=C a*p) {i j : ℕ} (hi : p.coeff i ≠ 0)
    (hj : p.coeff j ≠ 0) : i%3=j%3 := by
  have eq : ∀ k : ℕ, p.coeff k ≠ 0 → (k:K)=a := by
    intro k hk
    have hk' := wt_coeff p k
    rw [he,coeff_C_mul,mul_comm a] at hk'
    exact (mul_left_cancel₀ hk hk').symm
  exact (CharP.cast_eq_iff_mod_eq K 3).mp ((eq i hi).trans (eq j hj).symm)

end Denominator

section Homogeneous
open Polynomial
variable {K : Type*} [Field K] [CharP K 3]

omit [CharP K 3] in
theorem rational_square (p a : K[X]) (hp : p ≠ 0)
    (he : X*p*derivative p = -(a^4)) :
    ∃ x y : K[X], y ≠ 0 ∧ IsCoprime y x ∧ wt p*y^2+p*x^2=0 := by
  classical
  let g := EuclideanDomain.gcd p (a^2)
  have hg : g ≠ 0 := fun h => hp (EuclideanDomain.gcd_eq_zero_iff.mp h).1
  obtain ⟨y,hy⟩ := EuclideanDomain.gcd_dvd_left p (a^2)
  obtain ⟨x,hx⟩ := EuclideanDomain.gcd_dvd_right p (a^2)
  change p = g*y at hy
  change a^2 = g*x at hx
  refine ⟨x,y,fun h => hp (by rw [hy,h,mul_zero]),?_,?_⟩
  · let u := EuclideanDomain.gcdA p (a^2)
    let v := EuclideanDomain.gcdB p (a^2)
    have hh : g = p*u + a^2*v := EuclideanDomain.gcd_eq_gcd_ab p (a^2)
    refine ⟨u,v,?_⟩
    apply mul_left_cancel₀ hg
    linear_combination -hh - u*hy - v*hx
  · apply mul_left_cancel₀ (pow_ne_zero 2 hg)
    have h₁ : g^2*y^2=p^2 := by rw [← mul_pow,←hy]
    have h₂ : g^2*x^2=a^4 := by rw [← mul_pow,←hx]; ring
    rw [wt]
    linear_combination p*he + (X*derivative p)*h₁ + p*h₂

theorem all_exponents (p a : K[X]) (hp : p ≠ 0)
    (he : X*p*derivative p = -(a^4))
    {i j : ℕ} (hi : p.coeff i ≠ 0) (hj : p.coeff j ≠ 0) :
    i%3=j%3 := by
  obtain ⟨x,y,hy,hc,he'⟩ := rational_square p a hp he
  have hd := denominator_constant x y p hy hp hc he'
  have hx : x.natDegree = 0 := by
    by_cases h : x=0
    · rw [h,natDegree_zero]
    have hb : (wt p).natDegree ≤ p.natDegree := by
      by_cases hz : p.natDegree=0
      · have heq := eq_C_of_natDegree_eq_zero hz
        unfold wt
        rw [heq,derivative_C,mul_zero,natDegree_zero]
        exact Nat.zero_le _
      · have ht := natDegree_derivative_lt hz
        apply natDegree_mul_le.trans
        rw [natDegree_X]
        omega
    have hr := congrArg Polynomial.natDegree (eq_neg_of_add_eq_zero_right he')
    rw [natDegree_mul hp (pow_ne_zero 2 h),natDegree_pow,natDegree_neg] at hr
    have hs : (wt p * y^2).natDegree ≤ (wt p).natDegree+(y^2).natDegree :=
      natDegree_mul_le
    rw [natDegree_pow,hd] at hs
    omega
  have hy0 : y.coeff 0 ≠ 0 := by
    intro h
    have hw := eq_C_of_natDegree_eq_zero hd
    rw [h,map_zero] at hw
    exact hy hw
  have hl : wt p = C (-(x.coeff 0)^2/(y.coeff 0)^2)*p := by
    apply mul_right_cancel₀ (pow_ne_zero 2 hy)
    have h : C (-(x.coeff 0)^2/(y.coeff 0)^2)*y^2 = -(x^2) := by
      calc
        _ = C ((-(x.coeff 0)^2/(y.coeff 0)^2)*(y.coeff 0)^2) := by
          rw [map_mul,map_pow,← eq_C_of_natDegree_eq_zero hd]
        _ = -(x^2) := by
          rw [div_mul_cancel₀ _ (pow_ne_zero 2 hy0),map_neg,map_pow,
             ← eq_C_of_natDegree_eq_zero hx]
    linear_combination he' - p*h
  exact coeff_same_class p _ hl hi hj

end Homogeneous

section EndpointComplete
open Polynomial
variable {K : Type*} [Field K] [CharP K 3]

theorem critical_product (p : K[X]) (b : K) (hp : p ≠ 0)
    (hn : p.natDegree%3=2) :
    (X*p*(derivative p+C b)).natDegree = 2*p.natDegree := by
  have hp' : p.natDegree ≠ 0 := by omega
  have hD : (p.natDegree:K) ≠ 0 := by
    intro h
    have hd := (CharP.cast_eq_zero_iff K 3 p.natDegree).mp h
    omega
  have hd1 : (wt p).natDegree ≤ p.natDegree := by
    apply natDegree_mul_le.trans
    rw [natDegree_X]
    have := natDegree_derivative_lt hp'
    omega
  have hd2 : (wt p).coeff p.natDegree ≠ 0 := by
    rw [wt_coeff,coeff_natDegree]
    exact mul_ne_zero (leadingCoeff_ne_zero.mpr hp) hD
  have hd : (wt p).natDegree = p.natDegree := by
    exact le_antisymm hd1 (le_of_not_gt fun h => hd2 (coeff_eq_zero_of_natDegree_lt h))
  have hx : (C b*X).natDegree < (wt p).natDegree := by
    have hc : (C b*X).natDegree ≤ 1 :=
      (natDegree_C_mul_le _ _).trans (by simp)
    omega
  have he : (wt p+C b*X).natDegree = p.natDegree :=
    (natDegree_add_eq_left_of_natDegree_lt hx).trans hd
  have hz : wt p+C b*X ≠ 0 := by
    intro h
    rw [h,natDegree_zero] at he
    omega
  rw [show X*p*(derivative p+C b)=p*(wt p+C b*X) by unfold wt; ring,
      natDegree_mul hp hz,he,two_mul]

theorem critical_scale (p a : K[X]) (b c t : K)
    (hp : p ≠ 0) (ha : X^2 ∣ a)
    (hbc : b ≠ 0 ∨ c ≠ 0)
    (he : X*p*(derivative p+C b)+a^4+C c*(X^2*a)-C t*X^3=0) :
    p.natDegree%3 ≠ 2 := by
  intro hn
  have heq : X*p*(derivative p+C b)=-(a^4 + (C c*(X^2*a)-C t*X^3)) := by
    linear_combination he
  have hmain := critical_product p b hp hn
  have hZ : (C t*X^3).natDegree ≤ 3 := (natDegree_C_mul_le _ _).trans (by simp)
  rw [heq,natDegree_neg] at hmain
  by_cases hz : a=0
  · rw [hz,zero_pow (by decide : 4 ≠ 0),zero_add,mul_zero,mul_zero,
        zero_sub,natDegree_neg] at hmain
    omega
  have hd : 2 ≤ a.natDegree := by
    simpa using natDegree_le_of_dvd ha hz
  have hY : (C c*(X^2*a)).natDegree ≤ 2+a.natDegree :=
    (natDegree_C_mul_le _ _).trans (natDegree_mul_le.trans (by simp))
  have hlt : (C c*(X^2*a)-C t*X^3).natDegree < (a^4).natDegree := by
    rw [natDegree_pow]
    exact lt_of_le_of_lt (natDegree_sub_le_of_le hY hZ) (by omega)
  rw [natDegree_add_eq_left_of_natDegree_lt hlt,natDegree_pow] at hmain
  exact project_endpoint p a b c t hp hz hd hn hmain.symm hbc he

end EndpointComplete

section Defect
variable {K : Type*} [CommRing K]

theorem reverse_coefficients (w Q b A B C da db dc de df : K)
    (h3 : 2*A+6*w*db-2*w*da-2*B = -b)
    (h2 : C+4*A*db+3*w*df-2*w*dc-2*B*da = -1)
    (h1 : 2*C*db+2*A*df-2*w*de-2*B*dc = b) :
    (Q^2+2*db*Q+df)*(3*w*Q^2+2*A*Q+C)
       - (2*w*Q+2*B)*(Q^3+da*Q^2+dc*Q+de)
       - (w*Q^4-b*Q^3-Q^2+b*Q-1) = df*C-2*B*de+1 := by
  linear_combination Q^3*h3 + Q^2*h2 + Q*h1

theorem critical_error (w b B D d G E : K)
    (hg : 3*w^2*G = 6*B^2+3*b*B-w-3*D+2*d)
    (he : E = 3*D^2 - 2*D*d - (6*B^2+3*b*B-w)*D
       +3*(B^4+b*B^3-w*B^2-b*w^2*B-w^3)) :
    3*w^2*G*D + E = 3*(B^4+b*B^3-w*B^2-b*w^2*B-w^3) := by
  linear_combination D*hg + he

theorem valuation_square (C T S w d Z : K) (hz : 2*Z=T-2*C) :
    12*C^2 - 8*C*d - 4*(3*T-3*S-1)*C
      +3*(T^2-2*S*T-2*T+4*S*w-4*w) =
    4*(3*(Z^2-Z-w-S*(Z-w)) - (T-2*Z)*(d+1)) := by
  linear_combination (-6*Z-3*T+6*C+2+6*S-4*d)*hz


end Defect

section Sums
theorem contact_zero (b m r s : ℤ) (hr : 0<r) (hs : 0<s)
    (hb : b=m*r) (k : ℤ) (hk : 0≤k) (hm : 0<m)
    (h : (b+2)*k = r*(m-s)) : k=0 ∧ s=m := by
  have hb' : 0 < b := hb.symm ▸ mul_pos hm hr
  have hz : k=0 := by
    by_contra hn
    have h1 : 1≤k := by omega
    nlinarith [mul_nonneg (show 0 ≤ b+2 by omega) (show 0 ≤ k-1 by omega),
      mul_pos hr hs]
  have : r*(m-s)=0 := by rw [← h,hz,mul_zero]
  exact ⟨hz, by have h' := (mul_eq_zero.mp this).resolve_left hr.ne'; omega⟩

theorem indiv_square (u : ℤ) : u ≤ u^2 := by
  by_cases h : 1 ≤ u
  · nlinarith
  · have : u ≤ 0 := by omega
    nlinarith [sq_nonneg u]

theorem sum_squares {ι : Type*} (s : Finset ι) (u : ι → ℤ) :
    (∑ i ∈ s, u i) ≤ ∑ i ∈ s, (u i)^2 := by
  exact Finset.sum_le_sum (fun i _ => indiv_square (u i))

theorem square_distance {ι : Type*} (s : Finset ι) (u : ι → ℤ) :
    (∑ i ∈ s, ∑ j ∈ s, (u i-u j)^2) =
    2*(s.card:ℤ)*(∑ i ∈ s,(u i)^2) - 2*(∑ i ∈ s, u i)^2 := by
  simp only [sub_sq, sum_add_distrib, sum_sub_distrib, sum_const, nsmul_eq_mul,
    ← Finset.mul_sum, ← Finset.sum_mul]
  ring

theorem variance_identity (a B N v : ℤ) :
    (2*a+1)*(a*(B-2*N)^2-2*(B-2*N)*N+v)-2*(a*B-(2*a+1)*N)^2 =
    (2*a+1)*(v-2*(B-N)*N)+a*B^2 := by ring

theorem degree_lower (B b p delta : ℤ) (hd : 0 < delta)
    (hp : delta ≤ p) (hb : 0 ≤ b)
    (h : (b+1)*p ≤ B*delta) : b+1 ≤ B := by
  nlinarith [mul_nonneg (show 0 ≤ b+1 by omega) (sub_nonneg.mpr hp)]

theorem axis_count (B b K r : ℕ) (hl : b+1 ≤ B)
    (h : r*B+K=b+1) (hr : 1≤r) :
    B=b+1 ∧ K=0 ∧ r=1 := by
  have : B ≤ r*B := by nlinarith
  have h1 : B=b+1 := by omega
  have h2 : K=0 := by omega
  refine ⟨h1,h2,?_⟩
  nlinarith

theorem contact_gap (a h H : ℤ) (ha : 0<a) (hh : 2 ≤ h)
    (he : h*(H+a+1)=a) : 2*(-H) ≥ a+2 := by
  have : H+a+1>0 := by nlinarith
  nlinarith

end Sums

section NewCoordinates
variable {K : Type*} [CommRing K]

theorem quadratic_residue (c z A O S T I J e s : K)
    (h2 : (2:K) = 0) (ha : A=e+z*O) (hs : c*T=S*A) (ht : T*z=A^2)
    (he : (I+A*O)^2+(I+A*O)+s^2*z^2+S*(I+A*O) =
      T*(A*O+(J+e*O)+c*O)) :
    I^2+I+s^2*z^2+A*O=S*I+T*J := by
  linear_combination he + O*hs - O^2*ht - T*O*ha +
    (-I*A*O+T*A*O-A^2*O^2-I*S)*h2

theorem plane_second_order (x b c v : K) :
   ((-b*x+x^2*c)*(1+x*v)+b*x)*(1+x*v) =
   x^2*((1+x*v)*(c*(1+x*v)-b*v)) := by ring

theorem auxiliary_det (b w Q D d : K) :
    Q^2*(D+Q*d*(2*w*Q-b))-(2*w*Q-b)*(Q*d*Q^2)=Q^2*D := by ring

theorem source_det (x y D d p : K) :
    (2*x*y+p*(D+x*d*(2*x*y)))*(x*d*x^2)
       - (x^2+p*(x*d*x^2))*(D+x*d*(2*x*y)) = -x^2*D := by ring

theorem leading_pole (l k d n : ℤ)
    (hl : 0<l) (hk : 0<k) (hd : 0≤d) (hn : 0<n) :
    0 < l*n+k*d := by nlinarith

theorem degree_obstruction (l k d n a b : ℤ)
    (hl : l=k+1) (hk : 0<k) (hn : 0<n)
    (he : d+n-1=a*b-2) (hc : l=1 ∨ a*b-2<d) : False := by
  rcases hc with h | h <;> omega

theorem degree_balance (a B N m h s H w t : ℤ)
    (hw : h*w=B*(s+1)) (ht : h*t=(N+1)*(s+1)-1) (hh : H=a*w-m*t) :
    h*H=(s+1)*(a*B-m*N)-m*s := by
  rw [hh]
  linear_combination a*hw - m*ht

theorem normal_form (a h H : ℤ) (he : h*(H+a+1)=a) (hu : H= -a) :
    h=a := by rw [hu] at he; linear_combination he

end NewCoordinates

#print axioms degree_pair
#print axioms root_three
#print axioms terminal
#print axioms no_odd_four
#print axioms third_limit
#print axioms cubes_and_four
#print axioms third_order
#print axioms derivative_bound
#print axioms order_division
#print axioms slope_pass
#print axioms through_all_slopes
#print axioms projected_high
#print axioms scaled_third
#print axioms homogeneous_three
#print axioms g584_derivative
#print axioms pure_square
#print axioms start_degrees
#print axioms wt_coeff
#print axioms cast_cube
#print axioms project_coeff
#print axioms project_keep
#print axioms project_degree
#print axioms project_add
#print axioms project_sub
#print axioms project_wt
#print axioms project_square
#print axioms wt_cube
#print axioms project_fourth
#print axioms projected_relation
#print axioms project_endpoint
#print axioms cube_removal
#print axioms denominator_constant
#print axioms coeff_same_class
#print axioms rational_square
#print axioms all_exponents
#print axioms critical_product
#print axioms critical_scale
#print axioms reverse_coefficients
#print axioms critical_error
#print axioms valuation_square
#print axioms contact_zero
#print axioms indiv_square
#print axioms sum_squares
#print axioms square_distance
#print axioms variance_identity
#print axioms degree_lower
#print axioms axis_count
#print axioms contact_gap
#print axioms quadratic_residue
#print axioms plane_second_order
#print axioms auxiliary_det
#print axioms source_det
#print axioms leading_pole
#print axioms degree_obstruction
#print axioms degree_balance
#print axioms normal_form

end Reconstruction
