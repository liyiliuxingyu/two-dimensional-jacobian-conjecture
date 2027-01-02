import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Order.Ring.Int

namespace MarkedSphere

theorem loopMatrix {n e a b : ℤ} (h : n*a+e*b=1) (j w : ℤ) :
    b*(e*j-n*w)+n*(a*j+b*w)=j ∧
    -a*(e*j-n*w)+e*(a*j+b*w)=w := by
  constructor
  · linarith [congrArg (fun t => t*j) h]
  · linarith [congrArg (fun t => t*w) h]

theorem twoFibres {F r s rest : ℤ}
    (h : F-1=(F-r)+(F-s)+rest) (hr : 2*r ≤ F)
    (hs : 2*s ≤ F) (hn : 0 ≤ rest) : False := by
  linarith

theorem exceptional {F r c m u v : ℤ}
    (h : F-1=F-r+m*u) (hd : F=c*r+m*v) :
    F=c+m*(c*u+v) := by
  have hr : r=1+m*u := by linarith
  rw [hd,hr]
  ring

theorem residueLift {d₁ d₂ u₁ u₂ e n q z t : ℤ}
    (hn : q ≠ 0) (h₁ : q*d₁=e-n*u₁) (h₂ : q*d₂=e-n*u₂)
    (ht : u₁=u₂+q*z*t) :
    d₁=d₂-n*z*t := by
  apply mul_left_cancel₀ hn
  rw [h₁,ht,mul_sub,h₂]
  ring

theorem signedGap {m b n z q d c u v t : ℤ}
    (hm : m=n*z)
    (hd : d=c+m*t) (hu : n*u=b*(v-q*d)) :
    n*(u+b*z*q*t)=b*(v-q*c) := by
  rw [mul_add,hu,hd,hm]
  ring

theorem representative {m n y z s : ℤ} (hm : m=n*z)
    (hy : y < m) (hs : 1 ≤ s) :
    1+y*s ≤ n*(z*s) := by
  have h : y+1 ≤ m := by linarith
  rw [← mul_assoc,←hm]
  nlinarith

theorem entryGap {n z F y s t : ℤ}
    (h : F = y+n*z*t) :
    1+F*s=1+y*s+n*(z*s*t) := by
  rw [h]
  ring

theorem restoreWidth {b e n z y s M U : ℤ}
    (hM : M=b*e*U) (hU : n*U=1+y*s) :
    n*z*M-y*(s*(b*e*z))=b*e*z := by
  rw [hM]
  have h := congrArg (fun x => x*(b*e*z)) hU
  linarith

#print axioms loopMatrix
#print axioms twoFibres
#print axioms exceptional
#print axioms residueLift
#print axioms signedGap
#print axioms representative
#print axioms entryGap
#print axioms restoreWidth

end MarkedSphere
