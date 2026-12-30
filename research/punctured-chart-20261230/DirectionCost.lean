import Mathlib.Tactic.Linarith
import Mathlib.Data.Int.Basic

namespace DirectionCost

theorem formAfterRoot (k B e m : ℤ) (he : e=(k-1)*B-2) :
    k*B-B-2-m*B=e-m*B := by nlinarith

theorem cannotBeThree (k B e m : ℤ) (hk : k=3) (hb : 1≤B) (hm : 1≤m)
    (he : e=(k-1)*B-2) (h0 : 2*B-2≤e-m*B) : False := by
  subst k
  nlinarith

theorem bothPoles (R m l r : ℤ) (hr : 1≤R) (hm : 1≤m) (hl : 0≤l)
    (hf : r≤1) (h0 : l=0 → r=0) : r-m*R-l<0 := by
  by_cases h : l=0
  · have hh := h0 h
    nlinarith
  · have h1 : 1≤l := by omega
    nlinarith

theorem costSubstitution (k i h j D : ℤ) (hdeg : i+h≤D) :
    k*j-D ≤ (k-1)*j-(h-j)-i := by nlinarith

theorem largeDegree (k D l : ℤ) (hk : 4≤k) (hl : 2≤l)
    (hc : k*l≤D) : 2*k≤D := by nlinarith

theorem fifth (d : ℤ) (h : 2*5≤d) (hu : d≤2+1+2*2) : False := by omega

theorem fourth (d j : ℤ) (h : 2*4≤d) (hu : d≤1+1+2*j) (hj : j≤3) :
    d=8 ∧ j=3 := by omega

theorem third (d : ℤ) (hd : d≤3) (hb : 4-d≤1) : d=3 := by omega

theorem logGap (d w : ℤ) (hd : 3<d) : 1+w<d+w-2 := by omega

theorem oddFactor (q b t : ℤ) (hq : 1<q) (hh : q=2*t+1)
    (hb : 1≤b) (h : q*b=8) : False := by
  have h3 : 3≤q := by omega
  have h2 : b≤2 := by
    by_contra hn
    have ht : 3≤b := by omega
    nlinarith
  rcases (show b=1 ∨ b=2 by omega) with he|he <;> subst b <;> omega

#print axioms formAfterRoot
#print axioms cannotBeThree
#print axioms bothPoles
#print axioms costSubstitution
#print axioms largeDegree
#print axioms fifth
#print axioms fourth
#print axioms third
#print axioms logGap
#print axioms oddFactor

end DirectionCost
