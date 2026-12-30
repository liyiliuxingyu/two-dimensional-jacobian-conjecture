import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace SevenCases

theorem sameOrder (S R a b d e : ℤ) (hr : R≠0) (ha : R*a=S*d)
    (hb : R*b=S*e) : e*a=d*b := by
  apply mul_left_cancel₀ hr
  linear_combination e*ha-d*hb

theorem orbit (h t : ℤ) (hh : 2≤h) (ht : 2≤t) (hn : h*t≤7) :
    (h=2 ∧ t=2) ∨ (h=2 ∧ t=3) ∨ (h=3 ∧ t=2) := by
  have hu : h≤3 := by nlinarith
  have hv : t≤3 := by nlinarith
  have hx : h=3 → t≤2 := by intro h3; rw [h3] at hn; omega
  omega

theorem firstMatch (h a : ℤ) (ha : 1≤a) (hh : h<7)
    (hq : h-a≥2+7-h) (hc : h=6 → a≠2 ∧ a≠3) :
    a=1 ∧ (h=5 ∨ h=6) := by omega

theorem positive (h t a : ℤ) (hh : 2≤h) (ht : 2≤t) (hn : h*t≤7)
    (ha : 1≤a) (hp : (7-t)*a<t*h) :
    (h=2 ∧ t=3 ∧ a=1) ∨ (h=3 ∧ t=2 ∧ a=1) := by
  rcases orbit h t hh ht hn with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> omega

theorem sixDiff (w j : ℤ) (hw : w-7= -6) (hj : w=6+9+2*j) :
    j= -7 := by omega

theorem starBound (d e : ℤ) (hd : 3≤d) (he : e≤2) (hx : d≤e) : False := by omega

theorem negative (h t a J : ℤ) (hh : 2≤h) (ht : 2≤t) (hn : h*t≤7)
    (ha : 1≤a) (hq : t*a≤J) (hs : h*(J-t*a)<t*(h-a)) :
    (h=2 ∧ t=2 ∧ a=1 ∧ J=2) ∨
    (h=2 ∧ t=3 ∧ a=1 ∧ (J=3 ∨ J=4)) ∨
    (h=3 ∧ t=2 ∧ a=1 ∧ (J=2 ∨ J=3)) ∨
    (h=3 ∧ t=2 ∧ a=2 ∧ J=4) := by
  rcases orbit h t hh ht hn with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> omega

theorem allThree (u v : ℤ) (hu : 0<u) (hv : 2*u=3*v) (hb : u≤3) :
    u=3 ∧ v=2 := by omega

theorem diffOrder (q n H : ℤ) (hq : 2≤q) (hn : 3≤n) (hh : 1≤H) :
    0<H*q+(q-1)*n-q-1 := by nlinarith

theorem pullback (n k : ℤ) (hn : 3≤n) (he : n*k= -2) : False := by
  by_cases h : 0≤k
  · nlinarith
  · have : k≤ -1 := by omega
    nlinarith

#print axioms sameOrder
#print axioms orbit
#print axioms firstMatch
#print axioms positive
#print axioms sixDiff
#print axioms starBound
#print axioms negative
#print axioms allThree
#print axioms diffOrder
#print axioms pullback

end SevenCases
