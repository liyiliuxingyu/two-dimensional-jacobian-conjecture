import Mathlib.Algebra.Field.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Pencils

-- G212a-b. The numerical constraints alone give precisely these center counts.
theorem centers (b t d u : ℤ) (ht : 0 ≤ t) (hd : 0 ≤ d)
    (hp : 3*t + d = 6) (hi : 3*t + 2*d + u = 12)
    (hn : t + d + u = b+2) :
    t = b-4 ∧ d = 6-3*t ∧ u = 3*t ∧ 4 ≤ b ∧ b ≤ 6 := by omega

theorem euler_limit (b c r w e s : ℤ)
    (hb : b = 8-w-e+c) (hc : c ≤ b-r) (he : 0 ≤ e)
    (hs : s ≤ w) (hr : 2 ≤ r) (hbig : 7 ≤ s) : False := by omega

variable {R : Type*} [CommRing R]

theorem marked (c : R) :
    (c+2)^3 - (c-2)^3 = 4*(3*c^2+4) := by ring

theorem half (a r : R) :
    8*a*(6*a*r^2) - 3*(-4*a*r)^2 = 0 := by ring

-- Identity before truncation. The correction 2*J*R*U - U^2
-- is divisible by the third power of eta.
theorem fourth_order (a j k l m h : R) :
    let r := a*k-j^2
    let u := 2*j*r-2*h*a^2*l
    let v := 2*j*u-r^2+4*h^2*a^3*m
    (2*j)^3*u+4*h^2*a^3*(m*(2*j)^2-a*l^2)
      = (2*j)^2*v+4*j*r*u-u^2 := by dsimp; ring

theorem lift_order (a j l m h r u v x y z : R)
    (hr : r=h*x) (hu : u=h^2*y)
    (he : u=j*r-2*h*a^2*l) (hv : v=j*u-r^2+4*h^2*a^3*m)
    (hc : j^3*u+4*h^2*a^3*(m*j^2-a*l^2)=h^3*z) :
    j^2*v=h^3*(z-2*j*x*y+h*y^2) := by
  subst v
  subst r
  subst u
  linear_combination hc + (j*(h*x) - h^2*y + 2*h*a^2*l) * he

-- Critical value correction from the shift v = v0 + h L/(2 A v0^2).
theorem shift (a d l q : R) (h : 2*a*d*q=l) :
    4*a*q^2*(a*d^2*q-l*d) = -q*l^2 := by
  rw [← h]
  ring

-- G211k. The term from the cubic coefficient is essential at the second long root.
theorem long_center (u p n w : R) (hw : w = -n) (hu : u + 2*p*w=0) :
    u=2*p*n := by rw [hw] at hu; linear_combination hu

-- G211j. Orders of the two conjugate unit series.
theorem odd_exponent (n delta : ℤ) (h : n-1=2*delta) (hd : delta=14) :
    n=29 ∧ n-4=25 := by omega

-- G211h. Two short-root coefficients determine the linear correction.
theorem short_center (p c g : R) (h : 3*g = 20*p*c) :
    3*g+4*c*p=24*p*c := by linear_combination h

-- G210. Coefficient on the discarded lowest layer.
theorem obstruction : (32:ℚ)/25 ≠ 0 := by norm_num

-- G214. If l is five and delta is eighteen, the putative exponent is divisible by five.
theorem fifth (n : ℕ) (hd : 2*18 = 4*(n-1)) (hn : ¬ 5 ∣ n) : False := by
  have h : n = 10 := by omega
  exact hn (by rw [h]; norm_num)

theorem arm_square (n e a : ℤ) (hs : a = 4*(e+1))
    (hb : a-n-4*e = -1) : n = 5 := by omega

end Pencils
#print axioms Pencils.centers
#print axioms Pencils.euler_limit
#print axioms Pencils.marked
#print axioms Pencils.half
#print axioms Pencils.fourth_order
#print axioms Pencils.lift_order
#print axioms Pencils.shift
#print axioms Pencils.long_center
#print axioms Pencils.odd_exponent
#print axioms Pencils.short_center
#print axioms Pencils.obstruction
#print axioms Pencils.fifth
#print axioms Pencils.arm_square
