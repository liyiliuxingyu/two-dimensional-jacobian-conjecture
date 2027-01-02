import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ClusterMass

theorem heavier (M b d r e : ℚ) (hr : 0<r) (hd : r<d)
    (hb : 1≤b) (he : e<r) (h : b*d-M*(d-r)≤e) :
    b<M := by
  by_contra! hw
  have h₁ := mul_le_mul_of_nonneg_right hw (sub_nonneg.mpr hd.le)
  have h₂ := mul_le_mul_of_nonneg_right hb hr.le
  linarith

theorem half (m M b : ℤ) (hh : b<M) (hs : b+M≤m) (hb : 1≤b) :
    2*b<m ∧ 3≤m := by omega

theorem distance (M b d r e p : ℚ) (hr : r=1+p)
    (h : b*d-M*(d-r)≤e) : M+M*p-e≤(M-b)*d := by
  rw [hr] at h
  linarith

theorem divisorThird (m a t : ℤ) (ha : 0<a)
    (h : m=a*t) (hh : 2*a<m) : 3*a≤m := by
  have ht : 3≤t := by
    by_contra! he
    have he2 : t≤2 := by omega
    linarith [mul_le_mul_of_nonneg_left he2 ha.le]
  linarith [mul_le_mul_of_nonneg_left ht ha.le]

theorem lowThird (m a d h b : ℤ) (ha : 0≤a) (hd : 2≤d) (hh : a≤h)
    (hb : a≤b) (hm : b+d*h≤m) : 3*a≤m := by
  have h0 : 0≤h := by omega
  linarith [mul_le_mul_of_nonneg_right hd h0]

theorem improved (m a g : ℤ) (ha : 3*a≤m) (hg : a≤g) :
    2*m≤3*(m+g-2*a) := by omega

theorem equalityThird (m a g : ℤ) (ha : 3*a≤m) (hg : a≤g)
    (h : 2*m=3*(m+g-2*a)) : a=g ∧ 3*a=m := by omega

theorem rootCount (m R d a : ℤ) (hr : 2*R*m≤3*a)
    (hd : 2-2*m+a≤2*d) : 3+(R-3)*m≤3*d := by linarith

theorem infinityCost (A m x w : ℤ) (ha : A≤x)
    (hw : w≤m) : A-2*m≤x-m-w := by omega

theorem highExponent (r g S Z s d : ℤ)
    (hg : 1≤g) (hS : s+2≤S) (hs : 0<s)
    (hZ : 1≤Z) (hd : (2*S*g-1)*Z ≤ (d-2)*r*s) :
    2*g < (d-2)*r := by
  have h₀ : 0 < 2*S*g-1 := by
    linarith [mul_le_mul_of_nonneg_left hg (show 0≤S by omega)]
  have he := mul_le_mul_of_nonneg_right hS (show 0≤g by omega)
  have hp := mul_le_mul_of_nonneg_left hZ h₀.le
  by_contra! hh
  linarith [mul_le_mul_of_nonneg_right hh hs.le]

theorem highCost (r g d c : ℤ) (hr : 1≤r) (hr2 : r≤2) (hg : 1≤g)
    (hd : 2*g<(d-2)*r) (hc : d≤c) (ht : r=2 → d<c)
    (hp : 2 ∣ c) : g+4≤c ∧ 6≤c := by
  rcases (show r=1 ∨ r=2 by omega) with hs|hs
  · rw [hs] at hd
    omega
  · rw [hs] at hd
    omega

theorem threeUnits (d R p l : ℤ) (h : 2*d-2=l-6)
    (hp : 1≤p) (hl : 2*R+4*p≤l) : R≤d := by omega

theorem lastDistance (d : ℤ) (h₁ : 3<d) (h₂ : d≤6)
    (h₃ : 3 ∣ 2*d) : d=6 := by omega

theorem finalEquation (S g Z a s : ℤ)
    (h : Z=2*a-6*s) (e : a=s+S*g*Z) :
    (2*S*g-1)*Z=4*s := by
  linear_combination -h-2*e

theorem oddFactor (b z : ℤ) (hb : 2<b) (hz : 1≤z)
    (he : b*z=4) (ho : b%2=1) : False := by
  have h4 : b≤4 := by
    linarith [mul_le_mul_of_nonneg_left hz (show 0≤b by omega)]
  have : b=3 := by omega
  rw [this] at he
  omega

theorem localTree (m g b h w s l p q r : ℤ)
    (hh : 2*q=2*h+s-2*w-g)
    (hc : r=b+w-h) (hl : l=m+s) (hp : p=q+r) :
    l=m+g-2*b+2*p := by omega

theorem costScaling (m g a b d : ℤ)
    (ha : 3*a=m) (hb : 6*a≤b) (hg : g=m+2*d)
    (h : g=b) : m≤2*d := by omega

#print axioms heavier
#print axioms half
#print axioms distance
#print axioms divisorThird
#print axioms lowThird
#print axioms improved
#print axioms equalityThird
#print axioms rootCount
#print axioms infinityCost
#print axioms highExponent
#print axioms highCost
#print axioms threeUnits
#print axioms lastDistance
#print axioms finalEquation
#print axioms oddFactor
#print axioms localTree
#print axioms costScaling

end ClusterMass
