import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace FixedLevels

theorem noMinusOdd (j B e : ℤ) (hj : 1≤j) (hb : 1≤B) (he : 0<e)
    (h : e=1-j*B) : False := by nlinarith

theorem noMinusEven (j B e : ℤ) (hj : 1≤j) (hb : 2≤B) (he : 0<e)
    (h : e=2-j*B) : False := by nlinarith

theorem bounded (k B : ℤ) (hk : 3≤k) (hb : 1≤B)
    (h : (k-1)*B-2≤2+B) : k≤6 ∧ B≤4 := by constructor <;> nlinarith

theorem isolated (k B e : ℤ) (hk : 3≤k) (hb : 1≤B) (he : 0<e)
    (h1 : (k-1)*B-2=e) (h2 : e≤1) : k=4 ∧ B=1 ∧ e=1 := by
  have b1 : B=1 := by
    by_contra h
    have h3 : B≥2 := by omega
    nlinarith
  subst B
  simp at h1
  omega

theorem evenLine (k B : ℤ) (hk : 3≤k) (hb : 2≤B)
    (h : (k-1)*B-2=B) : k=3 ∧ B=2 := by
  have b2 : B=2 := by nlinarith
  subst B
  constructor <;> nlinarith

theorem oddLine (k B : ℤ) (hk : 3≤k) (hb : 1≤B)
    (h : (k-1)*B-2=1+B) : (k=3 ∧ B=3) ∨ (k=5 ∧ B=1) := by
  have bu : B≤3 := by nlinarith
  rcases (show B=1 ∨ B=2 ∨ B=3 by omega) with he|he|he
  · subst B
    right
    constructor <;> nlinarith
  · subst B
    omega
  · subst B
    left
    constructor <;> nlinarith

theorem minOrder (e B m : ℤ) (hm : 1≤m) (hb : 1≤B)
    (he : e<2*B) (h : m*B≤e) : m=1 := by
  by_contra bad
  have h2 : 2≤m := by omega
  nlinarith

theorem lastOrder (m : ℤ) (hm : 1≤m) (h : m*1≤2) :
    m=1 ∨ m=2 := by omega

#print axioms noMinusOdd
#print axioms noMinusEven
#print axioms bounded
#print axioms isolated
#print axioms evenLine
#print axioms oddLine
#print axioms minOrder
#print axioms lastOrder

end FixedLevels
