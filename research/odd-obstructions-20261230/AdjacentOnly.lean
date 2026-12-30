import Mathlib.Basic.Complex.Basic
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace AdjacentOnly

theorem nonpositiveZ (w z : ℝ) (hw : w<0) (hz : z≤0) :
    0<3*(z^2-z)-w := by nlinarith [sq_nonneg z]

theorem nonnegativeZ (w z p : ℝ) (hw : w<0) (hz : 0≤z) (hp : 0≤p)
    (he : 2*w*p=3*(z^2+z)-w) : False := by nlinarith [sq_nonneg z]

theorem columnReality (u v : ℂ) (A B C D : ℝ)
    (h : A*D-B*C≠0) (h1 : ((A:ℂ)*u+B*v).im=0)
    (h2 : ((C:ℂ)*u+D*v).im=0) : u.im=0 ∧ v.im=0 := by
  simp only [Complex.add_im,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,
             zero_mul,add_zero] at h1 h2
  constructor
  · apply (mul_eq_zero.mp (show (A*D-B*C)*u.im=0 by linear_combination D*h1-B*h2)).resolve_left h
  · apply (mul_eq_zero.mp (show (A*D-B*C)*v.im=0 by linear_combination A*h2-C*h1)).resolve_left h

theorem oddElim {K : Type*} [CommRing K] (x y a b c d f v : K)
    (h : b*x+c*y=a) (e : d*x^2+f*x*y=a*v) :
    (f*b-d*c)*x^2-a*f*x+a*c*v=0 := by linear_combination f*x*h-c*e

theorem evenElim {L : Type*} [CommRing L] (x y a b c G H J K t : L)
    (h : b*x+c*y=a) (e : x*(J*x+K*y)=t*(G*x+H*y)) :
    (K*b-J*c)*x^2-(K*a+t*(H*b-G*c))*x+t*H*a=0 := by
  linear_combination (K*x-t*H)*h-c*e

theorem realRoot (x : ℂ) (R A U B C D : ℝ) (h : A*U<B*R)
    (e : (R:ℂ)*x^2-A*x+C=0) (f : (U:ℂ)*x^2-B*x+D=0) : x.im=0 := by
  have h0 : ((A*U-B*R:ℝ):ℂ)*x+((D*R-C*U:ℝ):ℂ)=0 := by
    simp only [Complex.ofReal_sub,Complex.ofReal_mul]
    linear_combination (R:ℂ)*f-(U:ℂ)*e
  have h1:=congrArg Complex.im h0
  simp only [Complex.add_im,Complex.mul_im,Complex.ofReal_re,Complex.ofReal_im,
             Complex.zero_im,zero_mul,add_zero] at h1
  exact (mul_eq_zero.mp h1).resolve_left (sub_ne_zero.mpr (ne_of_lt h))

theorem strictCoeff (M R U K a f t : ℝ)
    (hm : 0<M) (hr : 0<R) (ht : 1<t) (he : 0<(M+K*a)*R-a*f*U) :
    a*f*U<(K*a+t*M)*R := by
  have h : M<t*M := by nlinarith
  nlinarith [mul_lt_mul_of_pos_right h hr]

theorem positiveX (x a c f R v : ℝ) (ha : 0<a) (hc : 0<c)
    (hf : 0<f) (hr : 0<R) (hv : 1<v) (he : R*x^2-a*f*x+a*c*v=0) :
    0<x := by
  by_contra! hx
  have h1 : 0≤R*x^2 := by positivity
  have h2 : a*f*x≤0 := mul_nonpos_of_nonneg_of_nonpos (by positivity) hx
  have h3 : 0<a*c*v := mul_pos (mul_pos ha hc) (by linarith)
  linarith

theorem strictUpper (x a b c d f v : ℝ) (ha : 0<a) (hc : 0<c)
    (hh : 2*d*c<f*b) (hd : 0<d) (hv : 1<v) (hs : a*d<b^2)
    (he : (f*b-d*c)*x^2-a*f*x+a*c*v=0) : b*x<a := by
  by_contra! hx
  have hR : 0<f*b-d*c := by nlinarith
  have p0 : 0≤(f*b-d*c)*(b*x-a)^2 := by positivity
  have p1 := mul_nonneg (mul_nonneg ha.le (sub_nonneg.mpr hh.le)) (sub_nonneg.mpr hx)
  have h : a*d<v*b^2 := by nlinarith [mul_nonneg (sub_nonneg.mpr hv.le) (sq_nonneg b)]
  have p2 := mul_pos (mul_pos ha hc) (sub_pos.mpr h)
  have pos := add_pos_of_nonneg_of_pos (add_nonneg p0 p1) p2
  have eq : (f*b-d*c)*(b*x-a)^2+a*(f*b-2*d*c)*(b*x-a)+a*c*(v*b^2-a*d)=0 := by
    linear_combination b^2*he
  exact (ne_of_gt pos) eq

theorem squareReal (z : ℂ) (h : (z^2).im=0) (hpos : 0<(z^2).re) :
    z.im=0 := by
  simp only [sq,Complex.mul_im,Complex.mul_re] at h hpos
  have hr : z.re≠0 := by
    intro he
    rw [he] at hpos
    nlinarith [sq_nonneg z.im]
  exact (mul_eq_zero.mp (show z.re*z.im=0 by linarith)).resolve_left hr

#print axioms nonpositiveZ
#print axioms nonnegativeZ
#print axioms columnReality
#print axioms oddElim
#print axioms evenElim
#print axioms realRoot
#print axioms strictCoeff
#print axioms positiveX
#print axioms strictUpper
#print axioms squareReal

end AdjacentOnly
