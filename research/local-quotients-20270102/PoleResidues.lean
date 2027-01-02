import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace PoleResidues

theorem recoverMass (A B n a p f : ℤ) (h : f*A-p*B=1) :
    f*(A*n-B*a)-B*(n*p-f*a)=n := by linear_combination n*h

theorem recoverOrder (A B n a p f : ℤ) (h : f*A-p*B=1) :
    p*(A*n-B*a)-A*(n*p-f*a)=a := by linear_combination a*h

theorem originOrder (A B n a p f m k : ℤ)
    (h : f*A-p*B=1) (hm : n=m+f*k) :
    m+B*(n*p-f*a)=f*(A*n-B*a-k) := by
  linear_combination -n*h-hm

theorem orientTree (r η g t w : ℤ) (h : r=1-η+(g-t)+w)
    (he : η=1) (hr : r=0) (ht : t≤g) (hw : 0≤w) :
    t=g := by omega

theorem passDivisor (p m q : ℤ) (a : p ∣ m) (b : m ∣ q) :
    p ∣ q := dvd_trans a b

theorem evenChild (m j k : ℤ) (hd : m ∣ j*(m-2)) (hk : 2 ∣ k) :
    m ∣ j*k := by
  obtain ⟨a,ha⟩ := hd
  obtain ⟨b,hb⟩ := hk
  refine ⟨(j-a)*b,?_⟩
  linear_combination j*hb-b*ha

theorem oddChild (m j t : ℤ) (hd : m ∣ j*(m-2)) (ht : m=2*t+1) :
    m ∣ j := by
  obtain ⟨a,ha⟩ := hd
  refine ⟨t*a+(1-t)*j,?_⟩
  linear_combination t*ha-j*ht

theorem heavyDirection (a j g : ℤ) (h : j=a-2) (hg : 1≤g)
    (ha : 0<a) (hj : g*a<j) : False := by
  linarith [mul_le_mul_of_nonneg_right hg ha.le]

theorem strictBudget (L m b γ q : ℤ)
    (hl : L=m+b*γ-2*b+2*q) (hb : 1≤b) (hg : 2≤γ)
    (hq : 0≤q) (h2 : γ=2 → b≤q) : m+b≤L := by
  by_cases h : γ=2
  · rw [h] at hl
    linarith [h2 h]
  · linarith [mul_le_mul_of_nonneg_left (show 3≤γ by omega) (show 0≤b by omega)]

theorem tightPair (a b r δ : ℤ) (ha : 1≤a) (hb : 1≤b)
    (hr : 0≤r) (h : 2+a+b+r≤2*δ) (hd : δ≤2) :
    δ=2 ∧ a=1 ∧ b=1 ∧ r=0 := by omega

theorem orderThree (p f b : ℤ) (hp : f<p) (hf : 0<f)
    (hb : 0<b) (h : b*p≤3) : b=1 ∧ p≤3 := by
  have h2 := mul_le_mul_of_nonneg_left (show 2≤p by omega) hb.le
  have h3 := mul_le_mul_of_nonneg_right (show 1≤b by omega) (show 0≤p by omega)
  omega

theorem fiveTerminal (s S g Z : ℤ)
    (hS : s+2≤S) (hs : 0<s) (hg : 1≤g) (hZ : 1≤Z)
    (h : (5*S*g-1)*Z=7*s) : g=1 ∧ Z=1 := by
  have he := mul_le_mul_of_nonneg_right hg (show 0≤Z by omega)
  have hb : 0<5*S-1 := by omega
  have hw : g*Z<2 := by
    by_contra! hc
    linarith [mul_le_mul_of_nonneg_left hc hb.le]
  have hn := mul_le_mul_of_nonneg_left hZ (show 0≤g by omega)
  omega

theorem largeDenominator (u v s : ℤ) (hu : v<u) (hv : 1<v)
    (h : 7*s=5*(u+v)-1) : u<2*s ∧ v<s := by omega

theorem ratio (u v : ℤ) (h : 7*u=5*(u+v)-1) : 2*u=5*v-1 := by omega

theorem wedge (Fx Fz Gx Gz t : ℚ) (h : Gx+t*Gz=0) :
    (Fx+t*Fz)*Gz=Fx*Gz-Fz*Gx := by linear_combination Fz*h

theorem inverseSquare (d a b : ℚ) (h : d^2*a=1)
    (hd : d^2*b+2*d*a=0) : d^3*b= -2 := by linear_combination d*hd-2*h

theorem impossibleResidue (C b d : ℚ) (hc : C≠0) (h : d^3*b= -2*C)
    (hb : b=0) : False := by rw [hb] at h; apply hc; linarith

theorem twoSmall (m δ : ℤ) (h : 4≤m) (hδ : δ≤2)
    (hb : m+3≤3*(2*δ-2)) : False := by omega

#print axioms recoverMass
#print axioms recoverOrder
#print axioms originOrder
#print axioms orientTree
#print axioms passDivisor
#print axioms evenChild
#print axioms oddChild
#print axioms heavyDirection
#print axioms strictBudget
#print axioms tightPair
#print axioms orderThree
#print axioms fiveTerminal
#print axioms largeDenominator
#print axioms ratio
#print axioms wedge
#print axioms inverseSquare
#print axioms impossibleResidue
#print axioms twoSmall

end PoleResidues
