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
namespace TraceShape

section Trace
variable {K : Type*} [Field K]

theorem divided_quartic (x y a b c d e : K) :
    (a*x^4+b*x^3+c*x^2+d*x+e)-(a*y^4+b*y^3+c*y^2+d*y+e)
    = (x-y)*(a*((x+y)^3-2*(x+y)*x*y)+b*((x+y)^2-x*y)+c*(x+y)+d) := by
  ring

theorem two_roots (a b c d F G E v : K) (h : G ≠ 0) :
    -(a*((-F/G)^3-2*(-F/G)*((E-v)/G))+b*((-F/G)^2-(E-v)/G)+c*(-F/G)+d)/G
    = a*F^3/G^4-2*a*F*E/G^3-b*F^2/G^3+b*E/G^2+c*F/G^2-d/G
      + v*(2*a*F/G^3-b/G^2) := by
  field_simp
  ring

theorem split_chart (x d H D dh : K) :
    3*(x^2*d)*(H+x*dh)-2*(2*x*d+x^2*D)*(x*H)
    = -x^2*(d*H+2*x*D*H-3*x*d*dh) := by
  ring

theorem square_chart (w d H D dh : K) :
    3*w*d*(2*w*dh)-2*(d+2*w^2*D)*H
    = -2*(d*H+2*w^2*D*H-3*w^2*d*dh) := by
  ring

theorem first_trace (x f H E u : K) :
    x^2*(u*H+x*f)^3 - 2*x^2*(u*H+x*f)*E*(x*H)
    -2*u*x*(u*H+x*f)^2*(x*H) + 2*u*x*E*(x*H)^2
    +u^2*(u*H+x*f)*(x*H)^2
    = x^4*((u*H+x*f)*f^2-2*E*H*f) := by
  ring

theorem split_cancellation [CharZero K] (x f H E u Z : K) :
    (u*H+x*f)*f^2-2*(E+u*f/2+u^2*Z/4)*H*f
     = x*f^3-2*E*H*f-u^2*Z*H*f/2 := by
  ring

theorem critical_shift (H F E v x y : K)
    (hF : F = -H*(x+y)) (hE : E-v=H*x*y) [CharZero K] :
    E-F^2/(4*H) = v-H*(x-y)^2/4 := by
  rw [hF, show E = H*x*y+v by linear_combination hE]
  by_cases h : H=0
  · simp [h]
  field_simp
  ring

theorem remove_derivative [CharZero K] (L N H l n h : K) :
    2*L*(n*H/2-N*h) = 2*(l*N+L*n)*H-2*L*N*h-(2*l*N+L*n)*H := by
  ring

theorem mixed_zero [CharZero K] (H N : K) (u : H ≠ 0) (e : 2*N*H=0) : N=0 := by
  have h := (mul_eq_zero.mp e).resolve_right u
  exact (mul_eq_zero.mp h).resolve_left (by norm_num)

theorem mixed_factor (s w C : K) :
    s*(1+C*s^2+w*s^3)=w*s^4+C*s^3+s := by ring

theorem mixed_trace (w F E H C d : K) (h : H ≠ 0) :
    w*F^3/H^4-2*w*F*E/H^3-C*F^2/H^3+C*E/H^2-d/H =
    (w*F^3-2*w*F*E*H-C*F^2*H+C*E*H^2-d*H^3)/H^4 := by
  field_simp [h]

theorem mixed_inconsistent (A B C : K) (e : C ≠ 0)
    (h : A^5=0 ∧ B^5=0 ∧ C^5=0) : False := (pow_ne_zero 5 e) h.2.2

end Trace


section Width

theorem increase_ratio (r B C u v : ℚ) (w : B < r*C) (h : u < v) :
    (C-u)*(B-r*v) < (C-v)*(B-r*u) := by
  nlinarith [mul_pos (sub_pos.mpr w) (sub_pos.mpr h)]

theorem terminal_scale (r B : ℚ) (h : 5*r-1 ≠ 0) :
    B-r*((4*B+1)/(5*r-1)) = (r*(B-1)-B)/(5*r-1) := by
  apply (eq_div_iff h).2
  rw [sub_mul, mul_assoc r, div_mul_cancel₀ _ h]
  ring

theorem double_bound (B k i : ℚ) (hk : 9*k=4*B+1)
    (hi : i ≤ 2*B - 3*k) : 3*i ≤ 2*B-1 := by linarith

theorem witness_degree (B i g : ℤ) (b : 1 ≤ B) (h : 3*i ≤ 2*B-1)
    (hg : g ≤ 2*i-B) : g+i-2 ≤ B-3 ∧ B+g < 2*B ∧ 2*i < 2*B := by omega

theorem terminal_test (m j R : ℤ) (e : j = (m-1)*(R-1)-R) :
    5*j=(R-1)*(5*m-6)-(4*R+1) := by rw [e]; ring

theorem trajectory_bound (t R : ℤ) (h : 5*(t*R)-6 ≤ 3*(4*R+1))
    (hR : 2 ≤ R) : t ≤ 3 := by
  by_contra! h1
  nlinarith

theorem mixed_counts (M N h : ℤ) (hm : 1 ≤ M) (hn : 1 ≤ N)
    (hh : 3*h=8*M+N) (hr : h ≤ 2*M+1) : M=1 ∧ N=1 ∧ h=3 := by
  omega

theorem local_order (i j : ℕ) (h : i ≥ 2 ∨ j ≥ 9) (h' : 9*i+j ≤ 9) :
    i=0 ∧ j=9 := by omega

theorem terminal_conflict (d : ℤ) (h : d ≤ 4) (a : 16 ≤ 3*d) : False := by omega

end Width


section Jacobian
variable {R : Type*} [CommRing R]

theorem cubic_bound (p w i : R) :
    (2*p-2*w^3-3*w*i)*(2*p+2*w^3+3*w*i)
      = 4*(p^2-(w^2+i)^3)+3*w^2*i^2+4*i^3 := by ring

theorem reduced_jacobian (w i g wx wy ix iy gx gy : R) :
    2*((6*w^2*wx+3*wx*i+3*w*ix+2*gx)*(2*w*wy+iy)
      -(6*w^2*wy+3*wy*i+3*w*iy+2*gy)*(2*w*wx+ix))
      = wx*(6*i*iy-8*wy*g-8*w*gy)-wy*(6*i*ix-8*wx*g-8*w*gx)
        +4*(gx*iy-gy*ix) := by ring

theorem root_nonzero_constant (i t w c J a : R) (h : i^2 = c+t*w)
    (h1 : 2*i*J=t*a) : t ∣ 2*c*J := by
  refine ⟨i*a-2*w*J, ?_⟩
  linear_combination i*h1 - 2*J*h

theorem root_zero_constant (i t w J b d : R) (h : i^2=t*w)
    (h2 : 2*J^2 + 2*i*b=t*d) : t ∣ 4*J^4 := by
  refine ⟨d*(2*J^2-2*i*b)+4*w*b^2, ?_⟩
  linear_combination (2*J^2-2*i*b)*h2 + 4*b^2*h

theorem primitive_differential (p h px py qx qy hx hy sm : R)
    (hu : hx*qy=hy*qx) :
    (px*h*qy+p*hx*qy+p*h*sm)-(py*h*qx+p*hy*qx+p*h*sm)
        = h*(px*qy-py*qx) := by
  linear_combination p*hu

end Jacobian


section SquareTest

open Polynomial
variable {K : Type*} [Field K]

theorem simple_obstruction (u s : Polynomial K) (a k : K) (hk : k ≠ 0)
    (hs : eval a s = 0) (hd : eval a (derivative s) ≠ 0) :
    u^2 ≠ C k * s := by
  intro h
  have e := congrArg (eval a) h
  simp only [eval_pow, eval_mul, hs, mul_zero] at e
  have eu : eval a u = 0 := by
    by_contra hu
    exact (pow_ne_zero 2 hu) e
  have t := congrArg (fun p : Polynomial K => eval a (derivative p)) h
  simp only [sq, derivative_mul, derivative_C, zero_mul, zero_add, eval_add,
    eval_mul, eval_C, eu, mul_zero, add_zero] at t
  exact (mul_ne_zero hk hd) t.symm

theorem residue_nonsquare (u s : Polynomial K) (a : K) (hs : eval a s = 0)
    (hd : eval a (derivative s) ≠ 0) (t : u^2 = s) : False := by
  apply simple_obstruction u s a 1 one_ne_zero hs hd
  simpa using t

theorem only_constant_divisor (d : Polynomial K) (k : K) (hk : k ≠ 0)
    (h : d ∣ C k) : d.natDegree = 0 := by
  have hn : C k ≠ (0 : Polynomial K) := by simpa using hk
  have ht := natDegree_le_of_dvd h hn
  simpa using ht

end SquareTest


section LocalBounds

theorem endpoint_width (m s p j v : ℤ)
    (hm : 1 ≤ m) (hv : 1 ≤ v) (hj : 1 ≤ j)
    (hp : 1 ≤ p) (hs : s ≤ 2*m)
    (eq : ((p+2)*m - 1)*v = s*j) : p < 2*j := by
  have e1 : 0 < (p+2)*m-1 := by nlinarith
  have e2 : (p+2)*m-1 ≤ ((p+2)*m-1)*v :=
    le_mul_of_one_le_right e1.le hv
  have e3 : s*j ≤ (2*m)*j := mul_le_mul_of_nonneg_right hs (by omega : 0 ≤ j)
  by_contra! a
  nlinarith [mul_le_mul_of_nonneg_right a (by omega : 0 ≤ m)]

theorem six_width (a r h k : ℤ) (hp : 0 < h)
    (hk : 0 ≤ k) (hr : r ≤ 5)
    (deg : 2*h*a ≤ h*(12-r)) (lo : r ≥ k+2)
    (width : 7*a+5*k ≥ 40) : False := by
  have hx : 2*a ≤ 12-r := by
    by_contra! e
    nlinarith [mul_lt_mul_of_pos_left e hp]
  omega

theorem axis_shift (B r : ℤ) (e : 1 ≤ r) (q : r ≤ 5) (h : 0 < B) :
    (r+1)*(4*B+1) ≥ B*(5*r-1) := by
  nlinarith [mul_le_mul_of_nonneg_right q h.le]

theorem residual_width (I k r e d : ℚ) (hd : d ≤ 2*e+(r-1)*k)
    (he : e=I-r*k) : d ≤ 2*I-(r+1)*k := by
  rw [he] at hd
  linarith

end LocalBounds


section Quintic
variable {K : Type*} [Field K] [CharZero K]

omit [CharZero K] in
theorem elliptic_derivative (u g a b c d : K) :
    2*u*(a+g*b+u*c+u*g*d)-g*(2*u*b+c+2*u^2*d)
      = 2*u*a+2*u^2*c-g*c := by ring

theorem even_reduction (v g x h u : K) (hv : v = u^2+g) :
    (x*(h+x^3*u)^2 + x*(h-x^3*u)^2)/2 =
    x*h^2+x^7*(v-g) := by rw [hv]; ring

theorem quartic_integral (x u g v z w r : K) :
    let b := x^8/16 + r - w*u/2 + 3*z*u^2/8 + v*(w-z*u/2) + v^2*z
    let h := x^7/2 - w*g/2 + 3*z*u*g/4 - v*z*g/2
    2*(v+u)*h + g*b = x^7*(v+u)+g*(x^8/16+r-3*w*u/2+15*z*u^2/8) := by
  dsimp
  ring

theorem quartic_obstruction (A B C r k z : K)
    (top : 4*(1/16+15*z/8)=1)
    (r1 : 3*A*(1/16+15*z/8)+15*z*A=A)
    (r2 : 2*B*(1/16+15*z/8)+3*A*(15*z*A/4)+4*(15*z/8)*(2*B+A^2)=B)
    (r3 : C*(1/16+15*z/8)+2*B*(15*z*A/4)+3*A*(15*z/8)*(2*B+A^2)+
      4*(15*z/8)*(2*C+2*A*B)=C)
    (r4 : C*r=k) (pos : k ≠ 0) : False := by
  have hz : z = 1/10 := by linear_combination 2*top/15
  rw [hz] at r1 r2 r3
  have ha : A = 0 := by linear_combination 4*r1/5
  rw [ha] at r2 r3
  have hb : B = 0 := by linear_combination r2
  rw [hb] at r3
  have hc : C = 0 := by linear_combination 4*r3/3
  exact pos (by rw [← r4, hc, zero_mul])
end Quintic

section TwoJets
variable {K : Type*} [Field K]

theorem trace_two_ends (r n a e : K) (hr : r ≠ 0) (hr1 : r ≠ 1) (hn : n ≠ 0)
    (jet : (1-r)*a=(r-1)*e) (inf : (1-r*n)*a = -e) :
    a = 0 ∧ e = 0 := by
  have hv : (1-r)*(a+e)=0 := by linear_combination jet
  have h1 := (mul_eq_zero.mp hv).resolve_left (sub_ne_zero.mpr (Ne.symm hr1))
  have h2 : (r*n)*a=0 := by linear_combination h1-inf
  have ha := (mul_eq_zero.mp h2).resolve_left (mul_ne_zero hr hn)
  exact ⟨ha, by rw [ha,zero_add] at h1; exact h1⟩

theorem gap_identity (p q w i g d : K) (hp : 2*p=2*w^3+3*w*i+2*g)
    (hq : q=w^2+i) (hd : 3*d=3*i^2-8*w*g) :
    4*(p^2-q^3) = -3*w^2*d+12*w*i*g+4*g^2-4*i^3 := by
  rw [hq]
  linear_combination (2*p+2*w^3+3*w*i+2*g)*hp+w^2*hd

theorem top_cubic (s g i d : K) (hg : 8*s*g=3*i^2)
    (hd : 3*s^2*d=12*s*i*g-4*i^3) : 6*s^2*d=i^3 := by
  linear_combination 2*hd+3*i*hg

theorem outer_round (i : ℤ) (hi : 2*i ≤ 20-5) : i ≤ 7 := by omega

theorem three_terminal (p : ℤ) (h : 0 < p)
    (h1 : p ≤ 3) (h2 : 19 ∣ 7*p) : False := by
  omega

end TwoJets
section RemainderGap
variable {K : Type*} [Field K]

theorem gap_seven_derivative (w u a b c d : K) :
    let tw := a*(896*w^6+2240*w^4*u+1680*w^2*u^2+280*u^3) +
              b*(640*w^4+960*w^2*u+240*u^2) + c*(384*w^2+192*u)+128*d
    let tu := a*(448*w^5+1120*w^3*u+840*w*u^2) +
              b*(320*w^3+480*w*u) + c*192*w
    let du := a*140*u^3 + b*120*u^2 + c*96*u + 64*d
    tw-2*w*tu-2*du = 0 := by
  dsimp
  ring

theorem chain_product (j w g h z p q : K) (hw : w ≠ 0)
    (dj : j=(p-2*w*q)*h) (dh : (p-2*w*q)*w^2= -z)
    (dg : w*g=z) : j*w = -g*h := by
  apply mul_right_cancel₀ hw
  rw [dj]
  linear_combination h*dh + h*dg

theorem finite_fiber_derivative (px py qx qy dy : K)
    (hp : px+py*dy=0) (hq : qx+qy*dy=0) :
    px*qy-py*qx=0 := by
  linear_combination qy*hp-py*hq

theorem gap_coefficient (d a k : ℤ)
    (ga : 4 ≤ d) (lo : 4 ≤ a) (hi : 3*a+d ≤ 18) (hk : 7*a+5*k ≥ 40)
    (gr : (d ≥ 1+2*k ∨ d ≥ 5+k)) : False := by omega

theorem two_cubic_roots (m : ℤ) (hp : 0 < m) (hq : m ≤ 3)
    (possible : 19 ∣ 5*m ∨ 34 ∣ 10*m) : False := by omega

theorem target_generation (r j m p q s v : ℤ)
    (hm : 1 ≤ m) (hv : 1 ≤ v) (hj : 1 ≤ j) (hp : 1 ≤ p) (hq : 2 ≤ q)
    (hs : s ≤ q*m) (eq : ((p+q)*m - 1)*v = s*j)
    (hr : r=q*j) : p < r := by
  have hu : p*m < (p+q)*m-1 := by nlinarith
  have ht : (p+q)*m-1 ≤ s*j := eq ▸ (le_mul_of_one_le_right
    (by nlinarith : 0 ≤ (p+q)*m-1) hv)
  have hf := mul_le_mul_of_nonneg_right hs (by omega : 0 ≤ j)
  rw [hr]
  by_contra! h
  nlinarith [mul_le_mul_of_nonneg_right h (by omega : 0 ≤ m)]

end RemainderGap

#print axioms divided_quartic
#print axioms two_roots
#print axioms split_chart
#print axioms square_chart
#print axioms first_trace
#print axioms split_cancellation
#print axioms critical_shift
#print axioms remove_derivative
#print axioms mixed_zero
#print axioms mixed_factor
#print axioms mixed_trace
#print axioms mixed_inconsistent
#print axioms increase_ratio
#print axioms terminal_scale
#print axioms double_bound
#print axioms witness_degree
#print axioms terminal_test
#print axioms trajectory_bound
#print axioms mixed_counts
#print axioms local_order
#print axioms terminal_conflict
#print axioms cubic_bound
#print axioms reduced_jacobian
#print axioms root_nonzero_constant
#print axioms root_zero_constant
#print axioms primitive_differential
#print axioms simple_obstruction
#print axioms residue_nonsquare
#print axioms only_constant_divisor
#print axioms endpoint_width
#print axioms six_width
#print axioms axis_shift
#print axioms residual_width
#print axioms elliptic_derivative
#print axioms even_reduction
#print axioms quartic_integral
#print axioms quartic_obstruction
#print axioms trace_two_ends
#print axioms gap_identity
#print axioms top_cubic
#print axioms outer_round
#print axioms three_terminal
#print axioms gap_seven_derivative
#print axioms chain_product
#print axioms finite_fiber_derivative
#print axioms gap_coefficient
#print axioms two_cubic_roots
#print axioms target_generation

end TraceShape
