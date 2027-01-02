import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace ChartWeights

theorem xindex (i K h m : ℤ) (hK : K=11 ∨ K=7) (hi : 0≤i ∧ i≤6)
    (hm : 0≤m) (he : 11*h-4*m=K-i) : h≥1 ∧ (h-i-1)%4=0 := by
  omega

theorem indexBack (i K h : ℤ) (hK : K=11 ∨ K=7) (hi : 0≤i ∧ i≤6)
    (hh : 1≤h) (hc : (h-i-1)%4=0) :
    ∃ m : ℤ, 0≤m ∧ 11*h-4*m=K-i := by
  refine ⟨(11*h-K+i)/4,?_⟩
  omega

theorem jacSlot (h m i j : ℤ) (a : (h-j-1)%4=0) (b : (m-(i-j)-1)%4=0)
    (c : 1≤h ∧ h≤33) (d : 1≤m ∧ m≤21) :
    1≤h+m-1 ∧ h+m-1≤53 ∧ (h+m-1-i-1)%4=0 := by omega

theorem jacFactor (h m i j s t : ℤ) (a : 11*h-4*s=11-j)
    (b : 11*m-4*t=7-(i-j)) :
    4*(h*t-s*m)=(11-j)*m-(7-i+j)*h := by
  linear_combination m*a-h*b

theorem inverseColumn (r m d h : ℤ) (a : r+m=d) (b : 3*r-m=h) :
    4*r=d+h ∧ 4*m=3*d-h := by omega

theorem columnExists (d h : ℤ) (b : 0≤h)
    (c : h≤3*d) (e : (d+h)%4=0) :
    ∃ r m : ℤ, 0≤r ∧ 0≤m ∧ r+m=d ∧ 3*r-m=h := by
  refine ⟨(d+h)/4,(3*d-h)/4,?_⟩
  omega

theorem negativeStays (h a b : ℤ) (ha : 0≤a) (hb : 0≤b)
    (hh : h<0) : h-2*a-b<0 := by omega

theorem forwardStep (i j h a b c : ℤ)
    (hs : (11-j+h)%4=0) (hw : i=j+2*a+3*b+4*c) :
    (11-i+(h-2*a-b))%4=0 := by omega

theorem directStep (h l j v r a e c i : ℤ)
    (hs : 11*h-4*l=11-j) (hz : 3*h-l-v=r+a+e+c)
    (ht : 3*r+e+2*a-h+v=11-i-r) :
    i=j+3*v+4*c+2*a+3*e := by omega

theorem noHidden (j v f a e c i : ℤ)
    (hj : 0≤j) (hv : 0≤v) (hf : 0≤f) (ha : 0≤a)
    (he : 0≤e) (hc : 0≤c) (hi : i≤6)
    (hw : i=j+3*v+11*f+4*c+2*a+3*e) : f=0 ∧ j≤i := by omega

theorem aboveLine (i h r : ℤ) (hr : 4*r=11-i+h) :
    (h>3*(11-i) ↔ 11-i-r<0) := by omega

theorem sharpColumn (i h r : ℤ) (hr : 4*r=11-i+h) (hh : h≤33)
    (hi : 0≤i) : r≤11 := by omega

theorem anyLoss (u v i j a b n m : ℤ)
    (h : u*a-n*m=u-i) (g : u*b-n*j=v-i) :
    n*(a*j-m*b)=(u-i)*b-(v-i)*a := by
  linear_combination b*h-a*g

variable {K : Type*} [Field K]

theorem translateJac (fx fy gx gy c : K) :
    (fx+c*gx)*gy-(fy+c*gy)*gx=fx*gy-fy*gx := by ring

theorem scaleP (a z q d B : K) :
    (1-z)*(a*q)^3-(a*d)*(a*q)^2+a^2*B*(a*q)=
      a^3*((1-z)*q^3-d*q^2+B*q) := by ring

theorem scaleX (a z q b e : K) :
    z^3*(a*q)+(a*b)*z^2-a*e = a*(z^3*q+b*z^2-e) := by ring

theorem recoverZ (z C d B P t q : K) (h : q*t=1)
    (hp : P=(C-z)*q^3-d*q^2+B*q) :
    z=C-d*t+B*t^2-P*t^3 := by
  rw [hp]
  linear_combination ((C-z)*(q^2*t^2+q*t+1)-d*t*(q*t+1)+B*t^2)*h

#print axioms xindex
#print axioms indexBack
#print axioms jacSlot
#print axioms jacFactor
#print axioms inverseColumn
#print axioms columnExists
#print axioms negativeStays
#print axioms forwardStep
#print axioms directStep
#print axioms noHidden
#print axioms aboveLine
#print axioms sharpColumn
#print axioms anyLoss
#print axioms translateJac
#print axioms scaleP
#print axioms scaleX
#print axioms recoverZ

end ChartWeights
