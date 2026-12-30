import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace SingleSix

theorem onlyFive (h a : ℤ) (ha : 1≤a) (hh : h<6)
    (he : 2+6-h≤h-a) : h=5 ∧ (a=1 ∨ a=2) := by omega

theorem matching (h t : ℤ) (hh : 2≤h) (ht : 2≤t) (hb : h*t≤6) :
    (h=2 ∧ t=2) ∨ (h=3 ∧ t=2) ∨ (h=2 ∧ t=3) := by
  have h1 : h≤3 := by nlinarith
  have h2 : t≤3 := by nlinarith
  by_cases ht1 : t=2
  · omega
  · have hx : t=3 := by omega
    rw [hx] at hb
    omega

theorem positive (h a t : ℤ) (hh : 2≤h) (ht : 2≤t)
    (ha : 1≤a) (hb : h*t≤6) (he : (6-t)*a<h*t) :
    a=1 ∧ ((h=2 ∧ t=3) ∨ (h=3 ∧ t=2)) := by
  rcases matching h t hh ht hb with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> omega

theorem negative (h a t : ℤ) (hh : 2≤h) (ht : 2≤t) (ha : 1≤a)
    (hc : a<h) (hb : h*t<6) : h=2 ∧ a=1 ∧ t=2 := by
  rcases matching h t hh ht hb.le with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩ <;> omega

theorem tails (x y : ℤ) (hs : x+y=2) (hy : y≤x) (hx : 2*x<7) :
    (x=1 ∧ y=1) ∨ (x=2 ∧ y=0) ∨ (x=3 ∧ y= -1) := by omega

theorem doubleHole (m w : ℚ) (hm : 1≤m) (hw : w≤5/2)
    (ho : 2*m+1≤2*(w-1)-1) : False := by linarith

theorem singleHole (m w : ℚ) (hm : 1≤m) (hw : w=2 ∨ w=3+4*(-1/2))
    (ho : m+1≤w-2) : False := by rcases hw with h|h <;> linarith

variable {K : Type*} [CommRing K]

theorem firstSquare (b x a p g : K) :
    (b*(2*a*b^2*x+p))^2 =
      b*(b*p^2-4*a*g+4*a*(a*b^5*x^2+b^3*p*x+g)) := by ring

theorem secondSquare (b x a p g : K) :
    (2*a*b^2*x+p)^2=p^2-4*a*g+4*a*(a*b^4*x^2+b^2*p*x+g) := by ring

theorem exponent (e d u v : ℤ) (he : 1≤e) (hd : 1≤d)
    (h1 : 2*v= -2) (h2 : d*u=2*v) (h3 : u+v= -e-2) : e=1 ∧ d=1 := by
  have hp : (e+1)*d=2 := by
    have hu : u= -e-1 := by omega
    rw [hu] at h2
    linarith
  constructor <;> nlinarith

theorem oldBase (e m r : ℤ) (he : e=1) (hm : 1≤m) (hr : r=3*2-2*2)
    (h : m*r≤e) : False := by nlinarith

theorem distinctLower (m n g r : ℤ) (hm : 1≤m) (hn : 7≤n)
    (hg : m*n≤g) (hr : g≤r-2) : 7*m+2≤r := by nlinarith

#print axioms onlyFive
#print axioms matching
#print axioms positive
#print axioms negative
#print axioms tails
#print axioms doubleHole
#print axioms singleHole
#print axioms firstSquare
#print axioms secondSquare
#print axioms exponent
#print axioms oldBase
#print axioms distinctLower

end SingleSix
