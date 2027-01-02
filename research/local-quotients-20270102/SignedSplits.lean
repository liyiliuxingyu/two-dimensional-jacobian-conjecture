import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace SignedSplits

theorem zeroDirection (D f a M W H J : ℤ) (h : H=D*W-f*J)
    (hd : D=a+f*M) :
    a*W-H=f*(J-W*M) := by linear_combination -h-W*hd

theorem omittedZero (H f J G : ℤ) (ha : H=f*G)
    (hf : 0<f) (h : f*J= -H) : J+G=0 := by
  have hp : f*(J+G)=0 := by linear_combination h-ha
  exact (mul_eq_zero.mp hp).resolve_left hf.ne'

theorem segmentDifference (J J₀ E H W M t : ℤ) (h : J₀=J-W*M)
    (he : E=W*M-t*H) : J-J₀-E=t*H := by omega

theorem newBasis (a b D J H M W f : ℤ)
    (hu : f*a-W*b=1) (hh : H=D*W-f*J) (hm : M=a*D-b*J) :
    f*M=D+b*H := by linear_combination D*hu+f*hm-b*hh

theorem genusContribution (J J₀ E H t G Gs η Q : ℤ)
    (hd : J-J₀-E=t*H) (hq : 2*Q=2*η+t*H-G-Gs) :
    J+G-(J₀+E+Gs)=2*(Q+G-η) := by omega

theorem threeCycles (a b c : ℤ) (ha : 1≤a) (hb : 1≤b) (hc : 1≤c) :
    a+b+c≤a*b*c+2 := by
  have h := mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb)
  have h1 : 1≤a*b := by nlinarith
  linarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr hc)]

theorem strictCycles (a b c : ℤ) (ha : 2≤a) (hb : 2≤b) (hc : 1≤c) :
    a+b+c<a*b*c+2 := by
  have h := mul_pos (show 0<a-1 by omega) (show 0<b-1 by omega)
  have h1 : 1≤a*b := by nlinarith
  linarith [mul_nonneg (sub_nonneg.mpr h1) (sub_nonneg.mpr hc)]

theorem strictCost (e a b g : ℤ) (he : 2*a≤e) (hb : 2*b≤e)
    (hg : 0<g) : a-g<e-b := by omega

theorem multipleDrops (a b c g : ℤ) (hb : 2*b≤a) (hc : 2*c≤a)
    (hg : 0<g) : a-g<(a-b)+(a-c) := by omega

theorem subtreeCost (g e d t b : ℤ) (h : t=g-e+d) (h₁ : e-b≤d) :
    g-b≤t := by omega

theorem costAtRoot (L B G Q T : ℤ)
    (hq : 0≤Q) (ht : G-1≤T) (hl : L=B-G+2*(Q+T)) :
    B+G-2≤L ∧ (L=B+G-2 → Q=0 ∧ T=G-1) := by omega

theorem noRegularOrbit (m W H g J : ℤ) (h : W<H)
    (hm : 0<m) (hg : 1≤g) (hp : 0<H)
    (hj : J=m*W-H) (he : g*m*H<J) : False := by
  linarith [mul_lt_mul_of_pos_left h hm,
    mul_le_mul_of_nonneg_right hg (mul_pos hm hp).le]

theorem positiveWidth (m W g H : ℤ) (hm : 0<m) (hp : 0<H)
    (he : g*m<m*W-H) : g+1≤W := by
  by_contra! h
  linarith [mul_le_mul_of_nonneg_left (show W≤g by omega) hm.le]

theorem tripleParameters (k μ u v a : ℤ) (hm : μ=3*k-1)
    (hu : u=k+a*μ) (hv : v=k-1+a*(μ-3)) :
    (μ-3)*u=μ*v-1 := by linear_combination (μ-3)*hu-μ*hv+hm

theorem recoverK (k μ : ℤ) (h : μ=3*k-1) : μ ∣ 3*k-1 := by
  exact ⟨1,by omega⟩

theorem lowRoot (k r ρ : ℚ) (h : 3*r*ρ+(3*k-3)=3*r) :
    r*(1-ρ)=k-1 := by linarith

theorem localLow (k B L : ℤ) (h : B=3*k)
    (hl : L=3+3*(k-2)) : L=B-3 := by omega

theorem zeroDefect (B L M δ : ℤ)
    (hl : L=B+1) (hm : M=B-3) (h : 2*δ-2=L+M-2*B) :
    δ=0 := by omega

#print axioms zeroDirection
#print axioms omittedZero
#print axioms segmentDifference
#print axioms newBasis
#print axioms genusContribution
#print axioms threeCycles
#print axioms strictCycles
#print axioms strictCost
#print axioms multipleDrops
#print axioms subtreeCost
#print axioms costAtRoot
#print axioms noRegularOrbit
#print axioms positiveWidth
#print axioms tripleParameters
#print axioms recoverK
#print axioms lowRoot
#print axioms localLow
#print axioms zeroDefect

end SignedSplits
