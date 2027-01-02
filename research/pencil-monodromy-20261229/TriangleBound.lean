import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
namespace TriangleBound

theorem at_most_three (r D s : ℤ) (dp : 1 ≤ D) (few : s ≤ 3)
    (count : r*D ≤ s+2*(2*D-2)) : r ≤ 3 := by
  by_contra! h
  have : 4 ≤ r := by omega
  nlinarith

theorem exactly_three (r D s : ℤ) (dp : 1 ≤ D) (few : s ≤ 3)
    (count : r*D ≤ s+2*(2*D-2)) (noncyclic : 2 < r) : r = 3 := by
  have := at_most_three r D s dp few count
  omega

-- Compare reciprocal sums without rounding at small denominators.
def gap (a b c : ℤ) : ℤ := a*b*c-(a*b+a*c+b*c)

theorem reciprocal_lower (a b c x y z : ℤ)
    (xp : 1≤x) (yp : 1≤y) (zp : 1≤z)
    (xa : x≤a) (yb : y≤b) (zc : z≤c)
    (bound : x*y*z≤42*gap x y z) : a*b*c≤42*gap a b c := by
  have a0 : 0<a := by omega
  have b0 : 0<b := by omega
  have c0 : 0<c := by omega
  have x0 : 0<x := by omega
  have y0 : 0<y := by omega
  have z0 : 0<z := by omega
  have ha := mul_le_mul_of_nonneg_right xa
    (show 0≤b*c*y*z by exact (mul_pos (mul_pos (mul_pos b0 c0) y0) z0).le)
  have hb := mul_le_mul_of_nonneg_right yb
    (show 0≤a*c*x*z by exact (mul_pos (mul_pos (mul_pos a0 c0) x0) z0).le)
  have hc := mul_le_mul_of_nonneg_right zc
    (show 0≤a*b*x*y by exact (mul_pos (mul_pos (mul_pos a0 b0) x0) y0).le)
  have h := mul_le_mul_of_nonneg_right bound (mul_pos (mul_pos a0 b0) c0).le
  apply le_of_mul_le_mul_left _ (mul_pos (mul_pos x0 y0) z0)
  unfold gap at *
  linarith only [ha,hb,hc,h]

theorem triangle (a b c : ℤ) (hp : 2≤a) (ab : a≤b) (bc : b≤c)
    (pos : 0<gap a b c) : a*b*c ≤ 42*gap a b c := by
  by_cases k : 4≤a
  · exact reciprocal_lower a b c 4 4 4 (by omega) (by omega) (by omega)
      k (by omega) (by omega) (by decide)
  by_cases k2 : a=3
  · have k3 : 4≤c := by
      by_contra! h
      have h1 : b=3 := by omega
      have h2 : c=3 := by omega
      subst a b c
      exact (by decide : ¬ (0<gap 3 3 3)) pos
    exact reciprocal_lower a b c 3 3 4 (by omega) (by omega) (by omega)
      (by omega) (by omega) k3 (by decide)
  have eq : a=2 := by omega
  subst a
  by_cases k4 : 5≤b
  · exact reciprocal_lower 2 b c 2 5 5 (by omega) (by omega) (by omega)
      (by omega) k4 (by omega) (by decide)
  by_cases k5 : b=4
  · subst b
    have k6 : 5≤c := by unfold gap at pos; linarith
    exact reciprocal_lower 2 4 c 2 4 5 (by omega) (by omega) (by omega)
      (by omega) (by omega) k6 (by decide)
  by_cases k6 : b=3
  · subst b
    have k7 : 7≤c := by unfold gap at pos; linarith
    exact reciprocal_lower 2 3 c 2 3 7 (by omega) (by omega) (by omega)
      (by omega) (by omega) k7 (by decide)
  have eq2 : b=2 := by omega
  subst b
  unfold gap at pos
  linarith

theorem degree_limit (D a b c : ℤ) (hp : 2≤a) (ab : a≤b) (bc : b≤c)
    (pos : 0<gap a b c) (area : D*gap a b c < a*b*c) : D≤41 := by
  have t := triangle a b c hp ab bc pos
  by_contra! k
  nlinarith [show 42≤D by omega]

#print axioms at_most_three
#print axioms exactly_three
#print axioms reciprocal_lower
#print axioms triangle
#print axioms degree_limit

end TriangleBound
