import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace ResidueRank

variable {R : Type*} [CommRing R]

def vol (a b c d e f g h i : R) : R :=
  a*(e*i-f*h) + b*(f*g-d*i) + c*(d*h-e*g)

theorem vandermonde (a b c : R) :
    vol 1 1 1 a b c (a^2) (b^2) (c^2) = (b-a)*(c-a)*(c-b) := by
  unfold vol
  ring

theorem distinct {K : Type*} [Field K] (a b c : K) (h : b ≠ a) (k : c ≠ a) (l : c ≠ b) :
    vol 1 1 1 a b c (a^2) (b^2) (c^2) ≠ 0 := by
  rw [vandermonde]
  exact mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr h) (sub_ne_zero.mpr k))
    (sub_ne_zero.mpr l)

theorem fullImage (a b c d e f x y z p q r : R) :
    vol (a*x+b*p) (a*y+b*q) (a*z+b*r)
        (c*x+d*p) (c*y+d*q) (c*z+d*r)
        (e*x+f*p) (e*y+f*q) (e*z+f*r) = 0 := by
  unfold vol
  ring

theorem missingMinor (a b p q c A B C D E F : R)
    (ha : a*B+b*C = c*(a*A+b*B)) (hp : p*B+q*C = c*(p*A+q*B))
    (ha' : a*E+b*F = c*(a*D+b*E)) (hp' : p*E+q*F = c*(p*D+q*E)) :
    (a*A+b*B)*(p*D+q*E) - (a*D+b*E)*(p*A+q*B) = 0 := by
  linear_combination A*q*ha' - A*b*hp' - D*q*ha + D*b*hp

theorem oneMoreColumn (a b c d e f g h i p q u r s t : R)
    (h1 : e*i-f*h = 0) (h2 : f*g-d*i = 0) (h3 : d*h-e*g = 0)
    (h4 : c*h-b*i = 0) (h5 : a*i-c*g = 0) (h6 : b*g-a*h = 0)
    (h7 : b*f-c*e = 0) (h8 : c*d-a*f = 0) (h9 : a*e-b*d = 0) :
    vol (a+p*r) (b+p*s) (c+p*t)
        (d+q*r) (e+q*s) (f+q*t)
        (g+u*r) (h+u*s) (i+u*t) = 0 := by
  unfold vol
  linear_combination (a+p*r)*h1 + (b+p*s)*h2 + (c+p*t)*h3 +
    q*r*h4 + q*s*h5 + q*t*h6 + u*r*h7 + u*s*h8 + u*t*h9

theorem fieldShort (d e : ℕ) (he : 1≤e) (hd : 2*e≤d) (hl : d-e+1 < 3) :
    d = 2 ∧ e = 1 := by omega

theorem tailDegrees (d e i n m : ℕ) (he : 1 ≤ e) (hd : 2*e ≤ d)
    :
    (i+n/m)*e+2*e ≤ i*e+n*d+2*e := by
  have h : n/m ≤ n := Nat.div_le_self n m
  have ha := Nat.mul_le_mul_right e h
  have hb := Nat.mul_le_mul_left n (show e≤d by omega)
  rw [Nat.add_mul]
  omega

theorem squareSplit (R0 x a b U : R) :
    (a*U+b)^2*R0^2 = (a^2*R0*U^2 + a^2*x*U^2 + 2*a*b*R0*U)*(R0-x)
                         + (b*R0+a*x*U)^2 := by ring

theorem missingImage {K : Type*} [Field K] (c : K)
    (a b p A B C r : ℕ → K)
    (hc : ∀ i j, a i*B j + b i*C j = c*(a i*A j + b i*B j))
    (x y z : K) (hxy : y ≠ x) (hxz : z ≠ x) (hyz : z ≠ y)
    (m : ℕ → ℕ → K)
    (hm : ∀ i j, m i j = a i*A j + b i*B j + p i*r j)
    (ht : ∀ j, j<3 → m 0 j = 1)
    (h1 : m 1 0 = x) (h2 : m 1 1 = y) (h3 : m 1 2 = z)
    (h4 : m 2 0 = x^2) (h5 : m 2 1 = y^2) (h6 : m 2 2 = z^2) : False := by
  let L (i j : ℕ) := a i*A j + b i*B j
  have minor (i k j t : ℕ) : L i j * L k t - L i t * L k j = 0 :=
    missingMinor (a i) (b i) (a k) (b k) c (A j) (B j) (C j)
      (A t) (B t) (C t) (hc i j) (hc k j) (hc i t) (hc k t)
  have zero : vol (m 0 0) (m 0 1) (m 0 2) (m 1 0) (m 1 1) (m 1 2)
                  (m 2 0) (m 2 1) (m 2 2) = 0 := by
    simp only [hm]
    exact oneMoreColumn (L 0 0) (L 0 1) (L 0 2) (L 1 0) (L 1 1) (L 1 2)
      (L 2 0) (L 2 1) (L 2 2) (p 0) (p 1) (p 2) (r 0) (r 1) (r 2)
      (minor 1 2 1 2) (minor 1 2 2 0) (minor 1 2 0 1)
      (minor 0 2 2 1) (minor 0 2 0 2) (minor 0 2 1 0)
      (minor 0 1 1 2) (minor 0 1 2 0) (minor 0 1 0 1)
  rw [ht 0 (by decide), ht 1 (by decide), ht 2 (by decide), h1, h2, h3, h4, h5, h6] at zero
  exact distinct x y z hxy hxz hyz zero

#print axioms vandermonde
#print axioms distinct
#print axioms fullImage
#print axioms missingMinor
#print axioms oneMoreColumn
#print axioms fieldShort
#print axioms tailDegrees
#print axioms squareSplit
#print axioms missingImage

end ResidueRank
