import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace CycleRange

theorem firstError (j z s N mu rho : ℤ) (hs : s=j+z)
    (hn : N=2*s) (hm : mu=5*j-2) (hr : rho=3*s-mu) :
    3-4*N-4*rho= -20*z-5 ∧ 3-4*N-12*s=3-20*s := by omega

theorem cutoff (j z s theta k : ℤ) (hj : 2 ≤ j) (hs : s=j+z)
    (hz : 2*j-1 ≤ z) (ht : 2*theta=5*j-2) (hk : 1 ≤ k ∧ k ≤ theta) :
    1-6*j-8*z ≤ 4*(s-k)-3*(4*z+1) ∧ 4*(s-k)-2*(4*z+1)<0 ∧
    3-12*s < 1-6*j-8*z := by omega

theorem evenT (j s t : ℤ) (ht : 2*t=4*s-5*j+2)
    (he : t%2=0) : j%4=2 ∧ (5*j-2)%4=0 := by omega

theorem two (j z s d l : ℤ) (hj : 2 ≤ j) (hz : 2*j-1 ≤ z)
    (hs : s=j+z) (hd : 4*d=5*j-2) (hl : l=s-d) :
    1 < l ∧ l<s ∧ s<2*l ∧ 11-20*s < -4*z ∧
    4*l-20*z-5<1-6*j-8*z ∧ 3-16*s<1-6*j-8*z := by omega

theorem four (j z s d l : ℤ) (hj : 2 ≤ j) (hz : 2*j-1 ≤ z)
    (hs : s=j+z) (hd : 4*d=5*j-2) (hl : 2*l=s-d) :
    2*s-4*z-1<0 ∧ 4*l-4*z-1 < 2*s-4*z-1 ∧
    3-18*s < 2*s-4*z-1 := by omega

theorem eight (j z s d l : ℤ) (hj : 2 ≤ j) (ho : s%2=1)
    (hs : s=j+z) (hd : 4*d=5*j-2) (hl : 4*l=s-d) :
    j%8=6 ∧ 7 ≤ d ∧ d%2=1 ∧ j<d ∧ 4*l<z := by omega

theorem evenChoice (s z ep : ℤ) (h : (s%4=3 ∧ ep=0) ∨ (s%4=1 ∧ ep=2)) :
    (s-4*z-1-ep)%4=2 := by omega

theorem small (j z s mu d l L ep : ℤ) (hj : 6 ≤ j) (hz : 2*j-1 ≤ z)
    (hs : s=j+z) (hd : 4*d=5*j-2) (hl : 4*l=s-d)
    (hL : L=s-4*z-1) (he : 0 ≤ ep ∧ ep ≤ 2) (hu : s<2*mu) :
    L<0 ∧ -4*z-1<L-ep ∧ 4*l-4*z-1<L-ep ∧ 3-19*s<L-ep ∧
    -6*s<L-ep ∧ -2*s-4*mu<L-ep := by omega

theorem borderline (j z s mu d l ep : ℤ) (hj : 6 ≤ j) (hs : s=j+z)
    (hm : mu=5*j-2) (hd : 4*d=mu) (hl : 4*l=s-d)
    (he : ep=0 ∨ ep=2) (h : s-4*z-1-ep= -2*s) :
    s=4*j-1-ep ∧ s-4*mu < -s-2 ∧ -3*s < -s-2 ∧
    8*l-4*z-1 < -s-2 ∧ 3-18*s < -s-2 ∧ s-4*z-1 < -s-2 ∧
    2*s-4*z-1 = -s+ep ∧ -s+ep < 0 := by omega

theorem adjacent (s z : ℤ) (h : 4*z+1=3*s) :
    4*z-2*s ≠ s := by omega

theorem large (j z s mu d l : ℤ) (hj : 6 ≤ j) (hs : s=j+z)
    (hm : mu=5*j-2) (hd : 4*d=mu) (hl : 4*l=s-d) (hu : 2*mu<s) (ho : s%2=1) :
    d<l ∧ 4*(l+d)-4*z-1 < -s ∧ s-4*z-1 < -s ∧ 3-18*s < -s ∧
    -s < s-4*mu ∧ s-4*mu < s ∧ (s-4*mu)%2=1 := by omega

theorem outerExponents (s mu d t : ℤ) (hm : mu=4*d) (ht : t=2*(s-d)) :
    2*(3*s-mu)-3*t= -2*d ∧ 2*(s-mu)-t= -6*d ∧ 2*s-mu-t= -2*d := by omega

theorem mixed (s d l : ℤ) (hl : s=4*l+d) :
    3*s-4*d=12*l-d ∧ (l+d)+(12*l-d)=13*l ∧ 13%8=(5:ℤ) := by omega

theorem central {K : Type*} [Field K] (C X Y : K)
    (hc : C ≠ 0) (hx : X ≠ 0) (h : C*X*Y=0) : Y=0 :=
  (mul_eq_zero.mp h).resolve_left (mul_ne_zero hc hx)

#print axioms firstError
#print axioms cutoff
#print axioms evenT
#print axioms two
#print axioms four
#print axioms eight
#print axioms evenChoice
#print axioms small
#print axioms borderline
#print axioms adjacent
#print axioms large
#print axioms outerExponents
#print axioms mixed
#print axioms central

end CycleRange
