import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.Complex.Exponential
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace ShiftAngle

theorem rationalBound (a c x y z : ℝ)
    (h : a*x+c*z=(a+c)*y) (ha : 0≤a) (hc : 0≤c)
    (hx : 0≤x) (hz : 0≤z) (hx' : x≤1) (hz' : z≤1)
    (hs : (a+c)*y≤2) :
    a*(x-y)^2+c*(z-y)^2≤2 := by
  have hu : a*(x-y)^2+c*(z-y)^2=a*x^2+c*z^2-(a+c)*y^2 := by
    linear_combination (-2*y)*h
  rw [hu]
  have h1 : a*x^2≤a*x := mul_le_mul_of_nonneg_left (by nlinarith) ha
  have h2 : c*z^2≤c*z := mul_le_mul_of_nonneg_left (by nlinarith) hc
  linarith [mul_nonneg (add_nonneg ha hc) (sq_nonneg y)]

theorem twoRemainders (a c x y z f g h s : ℝ)
    (he : a*x+c*z=(a+c)*y) (ha : 0<a) (hc : 0<c)
    (hr : a*(x-y)^2+c*(z-y)^2≤2)
    (u : 0 < f-g-s*(x-y)) (v : 0 < h-g-s*(z-y))
    (u' : f-g-s*(x-y)<(x-y)^2/2)
    (v' : h-g-s*(z-y)<(z-y)^2/2) :
    0 < a*f+c*h-(a+c)*g ∧ a*f+c*h-(a+c)*g<1 := by
  have ht : a*f+c*h-(a+c)*g=a*(f-g-s*(x-y))+c*(h-g-s*(z-y)) := by
    linear_combination s*he
  rw [ht]
  constructor
  · exact add_pos (mul_pos ha u) (mul_pos hc v)
  · linarith [mul_lt_mul_of_pos_left u' ha,mul_lt_mul_of_pos_left v' hc]

theorem nonrealRatio (t : ℝ) (hl : 0<t) (hu : t<1) :
    0 < (Complex.exp (((2*t:ℝ):ℂ)*Complex.I)).im := by
  rw [Complex.exp_ofReal_mul_I_im]
  exact Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_gt_three])

theorem phaseConflict (x y : ℂ) (t : ℝ) (hl : 0<t) (hu : t<1)
    (hi : x.im=0) (hj : y.im=0)
    (h : x/y=Complex.exp (((2*t:ℝ):ℂ)*Complex.I)) : False := by
  have he := nonrealRatio t hl hu
  rw [← h,Complex.div_im,hi,hj] at he
  simp at he

theorem oneStep (a b c i j k x y z : ℝ)
    (h1 : i+j+k=0) (h2 : i*x+j*y+k*z=0) (h3 : i=a)
    (h4 : k=c) (h5 : b=a+c) :
    j= -b ∧ a*x+c*z=b*y := by
  subst i
  subst k
  have hj : j= -b := by linarith
  exact ⟨hj,by rw [hj] at h2; linear_combination h2⟩

#print axioms rationalBound
#print axioms twoRemainders
#print axioms nonrealRatio
#print axioms phaseConflict
#print axioms oneStep

end ShiftAngle
