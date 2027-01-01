import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace LineOrders

theorem longPole (A : ℤ) : 1-A-1 = -A := by omega

theorem shortPole (R s c A : ℤ) (hc : s*c=R*A-1) :
    R*(1-A)-(R-1)-s = s*(-1-c) := by
  linear_combination hc

theorem shortSum (R s U V f g : ℤ) (hf : s*f=R*U) (hg : s*g=R*V-1) :
    s*(f+g)=R*(U+V)-1 := by linear_combination hf+hg

theorem phase (R s m l A c w : ℤ) (hc : R*A-1=s*c) (hw : l+A*m=s*w) :
    R*l+m = s*(R*w-c*m) := by
  linear_combination R*hw-m*hc

theorem nextLayer (R s h d l m : ℤ) (hs : s=d*R+h)
    (hm : R*l+m=s) : m=h+(d-l)*R := by
  linear_combination hs+hm

theorem horizontalCorrection (R s h d c A : ℤ) (hs : s=d*R+h)
    (hc : s*c=R*A-1) :
    R*(A-1-d*c+1)=h*c+1 := by
  linear_combination c*hs-hc

theorem exponentNonneg (R h c k : ℤ) (hr : 0<R) (hh : 0≤h)
    (hc : 0≤c) (hk : R*(k+1)=h*c+1) : 0≤k := by
  by_contra hk'
  have hx : k+1≤0 := by omega
  linarith [mul_nonpos_of_nonneg_of_nonpos hr.le hx, mul_nonneg hh hc]

theorem leadingWronskian (a b f g D t : ℚ) :
    f*(b*D+g*t)-g*(a*D+f*t)=(f*b-g*a)*D := by ring

theorem survivingTerm (R h f g a b : ℚ) (ha : R*a=h*f)
    (hb : R*b=h*g+1) : R*(f*b-g*a)=f := by
  linear_combination f*hb-g*ha

theorem rowBound (p a b t m : ℤ) (hp : p=b-a)
    (hj : t+m-1≤p) (ht : 1≤t) : a+m≤b := by omega

theorem incidenceCount (a b x y d h : ℤ) (hxy : a+b≤x*d+y*h)
    (he : b=x+y) : a≤x*(d-1)+y*(h-1) := by
  linarith

theorem horizontalDefect (A c d n k T M : ℤ) (hk : k=d-n)
    (hm : M=c*n+(A-1-d*c)+T) :
    A-1+T-M=k*c := by linear_combination -hm-c*hk

theorem commonDrop (s R d h n r : ℤ) (hs : s=d*R+h) :
    r*(h+R*n)=r*(s-R*(d-n)) := by
  linear_combination -r*hs

theorem vanishImplies (r h R n : ℤ) (hr : 0<r) (hh : 0≤h)
    (hR : 0<R) (hn : 0≤n) (he : r*(h+R*n)=0) : h=0 ∧ n=0 := by
  have hx := (mul_eq_zero.mp he).resolve_left hr.ne'
  have hi := mul_nonneg hR.le hn
  have hz : R*n=0 := by omega
  exact ⟨by omega, (mul_eq_zero.mp hz).resolve_left hR.ne'⟩

theorem unitRemainder (s R d c A : ℤ) (he : s=d*R)
    (hc : R*A-s*c=1) (hr : 0<R) : R=1 := by
  have hd : R ∣ (1 : ℤ) := by
    refine ⟨A-d*c, ?_⟩
    linear_combination -hc-c*he
  exact le_antisymm (Int.le_of_dvd (by decide) hd) (by omega)

#print axioms longPole
#print axioms shortPole
#print axioms shortSum
#print axioms phase
#print axioms nextLayer
#print axioms horizontalCorrection
#print axioms exponentNonneg
#print axioms leadingWronskian
#print axioms survivingTerm
#print axioms rowBound
#print axioms incidenceCount
#print axioms horizontalDefect
#print axioms commonDrop
#print axioms vanishImplies
#print axioms unitRemainder

end LineOrders
