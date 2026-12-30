import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace DigitEdges

theorem cost (p K L N c z n k y : ℚ)
    (h : 2*K+L-N=(p-1)*c) (hn : 2*k+y=n) :
    2*(K+L-N-z*k)=(p-1)*c+L-N+z*(y-n) := by
  linear_combination h - z*hn

theorem positiveCarry (p w k c : ℚ)
    (hp : 5≤p) (hw : w<1) (hk : 0≤k) (hb : k≤p-1) (hc : 1≤c) :
    0<(p-1)*c-w*k := by
  have h : p-1≤(p-1)*c := by nlinarith
  by_cases h0 : k=0
  · rw [h0,mul_zero]
    linarith
  · have : 0<k := by exact lt_of_le_of_ne hk (Ne.symm h0)
    nlinarith

theorem centralCarry (p k c n r s t : ℤ) (hp : 5≤p) (hk : k≤p-1)
    (hc : 1≤c) (hr : 0≤r) (hs : 0≤s) (hb : 0≤t) (ht : n≤2*t+1)
    (h : 2*k+r+s=n+p*c) : -t<(p-1)*c-k := by
  by_contra! hh
  have hy : p-1≤(p-1)*c := by nlinarith
  have hx : c=1 := by nlinarith only [hp,hc,hh,hk,hb,hy]
  subst c
  omega

theorem disjoint (p r : ℚ) (hp : 5≤p) (h : (p+1)*r=p-3) : 1<p*r := by
  have hx : 0<r := by nlinarith
  have hy : (p+1)<p*(p-3) := by nlinarith
  have hz : (p+1)<(p+1)*(p*r) := by rwa [show (p+1)*(p*r)=p*(p-3) by
    linear_combination p*h]
  nlinarith

theorem low (p x : ℚ) (h : (p+1)*x<p-3) : (1+x)+(1+p*x)<p-1 := by linarith

theorem high (p x : ℚ) (hp : 5≤p) (h : 1<x) : (1+x)+(p-1)<1+p*x := by nlinarith

theorem oddAbove (p x : ℚ) :
    p-1+(1+x)-(1+p*x)=(p-1)*(1-x) ∧
    p-1-(1+x)-(1+p*x)=(p-3)-(p+1)*x := by constructor <;> ring

theorem valid (p n k r s y : ℤ) (hp : 5≤p) (hn : 0≤n) (hu : n<p)
    (hr : 0≤r) (hs : 0≤s) (ht : s≤1) (hy : 0≤y)
    (hc : r+y≤1) (hk : 2*k=n+p*s-r-y) : 0≤k ∧ k<p := by
  have h : 0≤p*s ∧ p*s≤p := by constructor <;> nlinarith
  omega

theorem change (p g d k l u v n m a b : ℤ) (hp : p=2*g+1)
    (hk : 2*k=n-d) (hl : 2*l=n+p-(1-d))
    (hu : 2*u=m+p*a-1) (hv : 2*v=m+p*b-1) (hab : a=b) :
    l-k=g+d ∧ v=u := by subst b; omega

theorem smallestDigit (p g c d y : ℤ) (hp : p=2*g+1) (hc : 0≤c)
    (hd : 0≤d) (hy : d≤1) (he : 2*c+d<p) (h : y=0 ∨ y=1) :
    0≤c+y*(g+d) ∧ c+y*(g+d)<p := by rcases h with rfl|rfl <;> simp <;> omega

theorem denominator (p g h : ℤ) (hp : p=2*g+1) (hb : 5≤p)
    (hh : h=g ∨ h=g+1) : 0<h+1 ∧ h+1<p := by omega

theorem steps (d e x y : ℤ) (h : d*x=e*y) (a b : ℤ)
    (he : a*d+b*e=1) : e ∣ x := by
  refine ⟨a*y+b*x, ?_⟩
  linear_combination a*h - x*he

#print axioms cost
#print axioms positiveCarry
#print axioms centralCarry
#print axioms disjoint
#print axioms low
#print axioms high
#print axioms oddAbove
#print axioms valid
#print axioms change
#print axioms smallestDigit
#print axioms denominator
#print axioms steps

end DigitEdges
