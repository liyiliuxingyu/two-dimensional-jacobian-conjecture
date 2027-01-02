import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace LastSign

theorem flags (e m n : ℤ) (he : 0<e) (hm : m=0 ∨ m=1)
    (hn : n=0 ∨ n=1) (hh : e=m+n) :
    (e=1 ∧ m=0 ∧ n=1) ∨ (e=1 ∧ m=1 ∧ n=0) ∨ (e=2 ∧ m=1 ∧ n=1) := by
  omega

theorem originalDegree (q a : ℤ) (hq : 1<q) (ha : 0<a)
    (hv : q*a≤2) : q=2 ∧ a=1 := by
  have h : q≤2 := by nlinarith
  have h' : q=2 := by omega
  rw [h'] at hv
  omega

theorem anti (i j k : ℤ) (ho : i+j=2*k+1) : 6*j-2*i≠0 := by omega

theorem fourth (x : ℤ) (h1 : 3≤x) (h2 : x-1≤1) : False := by omega

theorem degree (q D n : ℤ) (hq : 2≤q) (hd : D≤2*q+1)
    (hn : n*q≤D) : n≤2 := by
  by_contra! h
  have : n≥3 := by omega
  nlinarith

theorem top (q p h : ℤ) (hp : p≤2*q+1) (hh : h≤2*q)
    (hs : p+h=4*q+1) : p=2*q+1 ∧ h=2*q := by omega

variable {K : Type*} [Field K]

theorem forms (T Y a b c d k : K) :
    let H:=T*Y+k
    let u:=Y*a+T*c
    let v:=Y*b+T*d
    u*(2*T*b*H+T^2*v)-v*(2*T*a*H+T^2*u)=2*(T^2*H)*(c*b-d*a) := by
  dsimp only
  ring

theorem orderFlag (Y B w k h c : K) :
    let L:=fun t : K=>w*t^4-k*t^2+h*t+c
    8*(L ((Y+B)/2)+L ((-Y+B)/2))*2^4=
      (w*(B^4+6*B^2*Y^2+Y^4)-4*k*(B^2+Y^2)+8*h*B+16*c)*2^4 := by
  dsimp only
  by_cases ht : (2:K)=0
  · simp [ht]
  · field_simp
    ring

theorem oddJac (Y w p a h : K) :
    (a+Y^2)*(p+3*w*Y^2)-2*w*Y*(h*Y+Y^3)=
    a*p+(p-2*w*h+3*w*a)*Y^2+w*Y^4 := by ring

theorem evenJac (Y w v a h p : K) :
    (a+Y^2)*(2*v*Y)-2*w*Y*(h+p*Y^2)=
    2*Y*(a*v-w*h+(v-w*p)*Y^2) := by ring

theorem firstTerm (x B : K) (h : x-x=2*B) (hu : (2:K)≠0) :
    B=0 := by
  rw [sub_self] at h
  exact (mul_eq_zero.mp h.symm).resolve_left hu

#print axioms flags
#print axioms originalDegree
#print axioms anti
#print axioms fourth
#print axioms degree
#print axioms top
#print axioms forms
#print axioms orderFlag
#print axioms oddJac
#print axioms evenJac
#print axioms firstTerm

end LastSign
