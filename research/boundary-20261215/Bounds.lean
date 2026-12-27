import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Algebra.Field.Basic

namespace Bounds

/- A66. The evaluated monomial vector is tested against a functional
   that kills the common kernel. -/
theorem evalPower {K : Type} [Field K] {I J : Type}
    (row : I → (J → K) → K) (c : J) (x : K) (d : ℕ)
    (cert : ∀ v : J → K, (∀ i, row i v = 0) → v c = 0)
    (vals : J → K) (hv : ∀ i, row i vals = 0)
    (hc : vals c = x^d) : x = 0 := by
  by_contra h
  exact pow_ne_zero d h (hc.symm.trans (cert vals hv))

/- A67. Bound the actual multiply-add input and prove both integer shifts. -/
theorem word (k : ℕ) (hk : k ≤ 1024) :
    36 + k * 36 * 36 ≤ 37*37*1024 ∧
    (36 + k * 36 * 36) * 36 < 2^32 ∧
    37*37*1024*1771 < (2:ℕ)^32 := by omega

theorem firstShift (a : ℕ) (ha : a ≤ 37*37*1024) :
    let q := a * 1771 / 65536
    37*q ≤ a ∧ a - 37*q < 259 := by
  dsimp
  omega

theorem secondShift (b : ℕ) (hb : b < 259) :
    b - 37 * (b*7085 / 262144) = b % 37 := by omega

theorem mod37 (a : ℕ) (ha : a ≤ 37*37*1024) :
    let b := a - 37 * (a*1771 / 65536)
    b - 37 * (b*7085 / 262144) = a % 37 := by
  have h := firstShift a ha
  dsimp at h ⊢
  rw [secondShift _ h.2]
  omega

/- G79. The first-separation bound, with A = a/r, B = b/r. -/
theorem sep (A B : ℤ) (ha : A > B) (hb : B ≥ 2) :
    (A-1)*B ≥ A+1 := by nlinarith

theorem firstDiff (A B r : ℤ) (ha : A > B) (hb : B ≥ 2) :
    (r*A-r)*(r*B)-(r-1)*(r*A+2) ≥ r*A+1+(r-1)^2 := by
  have h := mul_le_mul_of_nonneg_left (sep A B ha hb) (sq_nonneg r)
  linarith only [h]

theorem equalityCase (A B r η : ℤ) (ha : A > B) (hb : B ≥ 2) (hr : r ≥ 1)
    (hp : η ≥ 1) (h : (r*A-r)*(r*B)-(r-1)*(r*A+2) ≤ r*A+2-η) :
    η = 1 ∧ r = 1 ∧ A = 3 ∧ B = 2 := by
  have f := firstDiff A B r ha hb
  have eq : r = 1 := by nlinarith only [f, h, hp, hr]
  subst r
  have e : η = 1 := by linarith
  have a : A = 3 := by nlinarith
  exact ⟨e,rfl,a,by omega⟩

/- G82. Graph and Riemann-Hurwitz contributions are hypotheses here. -/
theorem graphBound (g p k e b outer inner : ℤ)
    (hi : inner ≥ 0) (hg : g = outer + inner + e - b - k + 1)
    (he : e-b ≥ p*(k-1)) : g ≥ outer+(p-1)*(k-1) := by
  linarith

theorem ends (g p k a s outer N m : ℤ)
    (hg : g ≥ outer+(p-1)*(k-1))
    (ho : 2*outer ≥ (p-1)*(a-2*k+s)) (hn : N=m+2*g+a-2) :
    2*g ≥ (p-1)*(a-2+s) ∧ N ≥ m+p*(a-2)+(p-1)*s := by
  constructor <;> linarith

theorem positive (g p a : ℤ) (hp : p ≥ 2) (hg : g ≥ 0)
    (h : 2*g ≥ (p-1)*(a-2)) (hv : g = 0 → a ≥ 3) : g ≥ 1 := by
  by_contra hf
  have e : g = 0 := by omega
  have he := hv e
  nlinarith

theorem single (g p k outer : ℤ) (ho : outer ≥ 0) (hk : k ≥ 1)
    (h : g ≥ outer+(p-1)*(k-1)) (hp : p > g+1)
    (hg : g ≥ 0) : k = 1 := by
  by_contra bad
  have : k ≥ 2 := by omega
  nlinarith

/- G83. Single fixed pole with two further branch orbits. -/
theorem smallSum (A B r : ℤ) (ha : A ≥ 1) (hb : B ≥ 1)
    (hma : 2*A ≤ r) (hmb : 2*B ≤ r) (hm : A*B ≤ r) :
    2*(A+B) ≤ r+4 := by
  by_cases a : A = 1
  · omega
  by_cases b : B = 1
  · omega
  have aa : A ≥ 2 := by omega
  have bb : B ≥ 2 := by omega
  nlinarith

theorem orderBound (A B r g : ℤ) (ha : A ≥ 1) (hb : B ≥ 1)
    (hma : 2*A ≤ r) (hmb : 2*B ≤ r) (hm : A*B ≤ r)
    (rh : 2*g-1 = r-A-B) : r ≤ 4*g+2 := by
  have := smallSum A B r ha hb hma hmb hm
  omega

#print axioms evalPower
#print axioms word
#print axioms firstShift
#print axioms secondShift
#print axioms mod37
#print axioms sep
#print axioms firstDiff
#print axioms equalityCase
#print axioms graphBound
#print axioms ends
#print axioms positive
#print axioms single
#print axioms smallSum
#print axioms orderBound
/- G99. The one extra jet is forced; G102. Last two equations. -/
theorem extraJet {K : Type} [Field K] (z B dz dh : K)
    (hz : z ≠ 0) (hb : B ≠ 0) (h2 : (2:K) ≠ 0)
    (a : dh = 4*B*z*dz) (b : z*dh-2*B*z^2*dz = 0) :
    dz = 0 ∧ dh = 0 := by
  have h : (2:K)*B*z^2*dz = 0 := by linear_combination b-z*a
  have hd : dz = 0 := (mul_eq_zero.mp h).resolve_left
      (mul_ne_zero (mul_ne_zero h2 hb) (pow_ne_zero 2 hz))
  exact ⟨hd,by rw [a,hd,mul_zero]⟩

theorem finalPair {K : Type} [Field K] (b : K)
    (h : b+1 ≠ 0) (f : 3*b^2+8*b+2 = 0) (g : b^2+3*b+1 = 0) : False := by
  apply h
  linear_combination 3*g-f

#print axioms extraJet
#print axioms finalPair
/- G116. An effective divisor in |f-H| would give integral chain multiplicities. -/
theorem chainSeven (a b c d e f g : ℤ)
    (h1 : b ≤ 2*a) (h2 : a+c ≤ 2*b) (h3 : b+d ≤ 2*c)
    (h4 : c+e+1 ≤ 2*d) (h5 : d+f ≤ 2*e)
    (h6 : e+g ≤ 2*f) (h7 : f ≤ 2*g) (hH : d ≤ 2) : False := by
  have hl : 3*d ≤ 4*c := by omega
  have hr : 3*d ≤ 4*e := by omega
  have hd : d = 2 := by omega
  rw [hd] at hl hr h4
  omega

theorem branchTwo (I delta : ℤ) (hI : I ≥ 4) (hd : delta ≥ 0)
    (ha : delta + I = 7) (he : 2 ∣ I) (hs : 14-I+2*delta < 16) :
    I = 6 ∧ delta = 1 := by omega

theorem mixedTriple (a b I : ℤ) (ha : 3*a+I=6)
    (hb : 2*b+2*I=6) (ht : 4*a+b+4*I=17) : False := by omega

#print axioms chainSeven
#print axioms branchTwo
#print axioms mixedTriple
end Bounds
