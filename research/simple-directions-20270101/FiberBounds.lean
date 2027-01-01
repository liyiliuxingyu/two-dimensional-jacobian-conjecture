import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace FiberBounds

theorem firstDegree (e c l j : ℤ) (he : 3≤e)
    (hc : 1≤c) (hj : 1≤j) (hv : l=(e+1)*j)
    (h : l*c<2*e+2) : c=1 ∧ j=1 := by
  have h1 : e+1≤l := by nlinarith
  have h2 : c=1 := by
    by_contra! hn
    have h3 : 2≤c := by omega
    nlinarith
  rw [h2] at h
  exact ⟨h2, by nlinarith⟩

theorem thirdImpossible (d e l a j : ℤ) (he : e=2*j+1)
    (hd : d=e+2) (ha : a=2*(d-1)) (h : d ∣ e*a*l) : d ∣ l := by
  obtain ⟨b,hb⟩ := h
  refine ⟨(j+1)^2*b-(4*j^3+8*j^2+6*j+1)*l, ?_⟩
  rw [ha,hd,he] at hb
  rw [hd,he]
  linear_combination (j+1)^2*hb

theorem outer (e t b a : ℤ) (ht : t=e+2) (hb : b=2*e+2)
    (ha : a=b*t-2) : -a+(1-t)+(b-1)*(t+1)=0 := by
  rw [ha,hb,ht];ring

theorem inner (e t b a : ℤ) (ht : t=e+2) (hb : b=2*e+2)
    (ha : a=b*t-2) : -a+e*(t+1)+(e+1)*t=0 := by
  rw [ha,hb,ht];ring

theorem center (e t b a s u : ℚ) (ht : t=e+2) (hb : b=2*e+2)
    (ha : a=b*t-2) (h : (2*s-1)*u=e) :
    -a+e*(t+1)+e*t+2*(1+s*u)=u := by
  rw [ha,hb,ht];linarith

theorem cross (e t s u : ℚ) (ht : t=e+2) (he : 3≤e)
    (hu : u<1) (h : (2*s-1)*u=e) :
    u+1+s*u-t<0 := by linarith

theorem sumBound (e p q u a b : ℚ)
    (ha : a≤2*p*u) (hb : b≤2*q*u)
    (hu : u<1) (he : (2*(p+q)-1)*u=e) :
    a+b<e+1 := by linarith

theorem smaller (x y n : ℤ) (h : x+y<2*n+2) : x≤n ∨ y≤n := by omega

theorem factor (r e n : ℕ) (he : e=2*n+1)
    (h1 : r ∣ 2) (h2 : r ∣ e+2) : r=1 := by
  have h3 : r ∣ 1 := by
    have hd : r ∣ (e+2)-2*(n+1) := Nat.dvd_sub h2 (dvd_mul_of_dvd_left h1 (n+1))
    rw [show e+2-2*(n+1)=1 by omega] at hd
    exact hd
  exact Nat.eq_one_of_dvd_one h3

theorem rr (n d g k : ℤ)
    (h : d*(k+1)≤(d-1)*n+k*d+1-g) : g≤(d-1)*(n-1) := by linarith

theorem clash (e b u g : ℤ) (he : 3≤e) (hu : 1≤u)
    (hb : b=2*e+2)
    (h1 : 2+u*(e*b-4-e)<2*g) (h2 : 2*g≤(e-3)*(u*b-1)) :
    False := by
  rw [hb] at h1 h2
  nlinarith

#print axioms firstDegree
#print axioms thirdImpossible
#print axioms outer
#print axioms inner
#print axioms center
#print axioms cross
#print axioms sumBound
#print axioms smaller
#print axioms factor
#print axioms rr
#print axioms clash

end FiberBounds
