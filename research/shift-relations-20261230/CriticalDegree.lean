import Mathlib.RingTheory.AdjoinRoot
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CriticalDegree

open Polynomial

theorem degreeBound {K : Type*} [Field K] (P M R : K[X])
    (hp : P ≠ 0) (hm : M ≠ 0) (b : AdjoinRoot P)
    (hb : aeval b R = AdjoinRoot.root P)
    (hz : aeval b M = 0) : P.natDegree ≤ M.natDegree := by
  let i := Algebra.ofId K (AdjoinRoot P)
  have h : eval₂ (i : K →+* AdjoinRoot P) b M = 0 := hz
  let f := AdjoinRoot.liftAlgHom M i b h
  have hf : Function.Surjective f.toLinearMap := by
    intro x
    obtain ⟨q,hq⟩ := AdjoinRoot.mk_surjective x
    refine ⟨AdjoinRoot.mk M (q.comp R),?_⟩
    change f (AdjoinRoot.mk M (q.comp R)) = x
    rw [show f (AdjoinRoot.mk M (q.comp R)) = aeval b (q.comp R) from
      AdjoinRoot.liftAlgHom_mk M i b h _,aeval_comp,hb,AdjoinRoot.aeval_eq,hq]
  let _ := (AdjoinRoot.powerBasis hm).finite
  have hg := LinearMap.finrank_le_finrank_of_surjective hf
  rw [(AdjoinRoot.powerBasis hp).finrank,(AdjoinRoot.powerBasis hm).finrank] at hg
  exact hg

theorem quartic {S : Type*} [CommRing S] (inv : S) (hi : inv*16=1)
    (w c b B : S) (hb : b*B=2) (hl : w*B^4-4*B^2+16*c=0) :
    b^2-c*b^4=w := by
  have hc : 16*(b^2-c*b^4-w) = 0 := by
    linear_combination -b^4 * hl + (w*(b*B+2)*((b*B)^2+4)-4*b^2*(b*B+2))*hb
  linear_combination inv*hc - (b^2-c*b^4-w)*hi

theorem quarticDegree {K : Type*} [Field K] [CharZero K] (P M : K[X])
    (hp : P ≠ 0) (hm : M ≠ 0) (b B : AdjoinRoot P) (c : K)
    (hb : b*B=2)
    (hl : AdjoinRoot.root P * B^4 - 4*B^2 + 16*algebraMap K (AdjoinRoot P) c = 0)
    (hz : aeval b M = 0) : P.natDegree ≤ M.natDegree := by
  apply degreeBound P M (X^2-C c*X^4) hp hm b _ hz
  simp only [map_sub,map_mul,map_pow,aeval_X,aeval_C]
  apply quartic (algebraMap K (AdjoinRoot P) (16:K)⁻¹) _ _ _ _ _ hb hl
  have e := congrArg (algebraMap K (AdjoinRoot P))
    (inv_mul_cancel₀ (show (16:K)≠0 by norm_num))
  simpa only [map_mul,map_ofNat,map_one] using e

theorem criticalUnit {S : Type*} [CommRing S] (w c B k : S)
    (hc : k*(16*c)=1) (hl : w*B^4-4*B^2+16*c=0) :
    (k*(4*B-w*B^3))*B=1 := by
  linear_combination hc - k*hl

theorem movingCenter {S : Type*} [CommRing S] (X A D G h r k l B Y F v p e : S)
    (hx : X=Y+B) (hd : D=A*B) (hf : G=F+A*B^2)
    (hv : v=r+3*h*B) (hp : p=k+2*r*B+3*h*B^2)
    (he : e=l+k*B+r*B^2+h*B^3) :
    2*(A*X^2-2*D*X+G)*(3*h*X^2+2*r*X+k)-
        3*(2*A*X-2*D)*(h*X^3+r*X^2+k*X+l) =
      -2*A*v*Y^3 + (6*h*F-4*A*p)*Y^2 + (4*F*v-6*A*e)*Y + 2*F*p := by
  rw [hx,hd,hf,hv,hp,he]
  ring

theorem criticalBound {K : Type*} [Field K] [CharZero K] (P M : K[X])
    (hp : P ≠ 0) (hm : M ≠ 0) (c : K) (hc : c≠0)
    (B A D G h r k l : AdjoinRoot P) (hd : D=A*B)
    (hu : k+2*r*B+3*h*B^2=0)
    (hl : AdjoinRoot.root P * B^4 - 4*B^2 + 16*algebraMap K (AdjoinRoot P) c = 0)
    (hz : ∀ b : AdjoinRoot P, b*B=2 →
        b^2-algebraMap K (AdjoinRoot P) c * b^4=AdjoinRoot.root P →
        aeval b M = 2*(A*B^2-2*D*B+G)*(3*h*B^2+2*r*B+k)-
          3*(2*A*B-2*D)*(h*B^3+r*B^2+k*B+l)) :
    P.natDegree ≤ M.natDegree := by
  let i := algebraMap K (AdjoinRoot P)
  have hi : i ((16*c)⁻¹)*(16*i c)=1 := by
    have hu1 := congrArg i (inv_mul_cancel₀ (show (16:K)*c ≠ 0 by
      exact mul_ne_zero (by norm_num) hc))
    simpa only [map_mul,map_ofNat,map_one] using hu1
  have he := criticalUnit _ _ _ _ hi hl
  let b := 2*(i ((16*c)⁻¹)*(4*B-AdjoinRoot.root P*B^3))
  have hb : b*B=2 := by unfold b; rw [mul_assoc,he,mul_one]
  have hq : b^2-i c*b^4=AdjoinRoot.root P := by
    apply quartic (i ((16:K)⁻¹)) _ _ _ _ _ hb hl
    have hq1 := congrArg i (inv_mul_cancel₀ (show (16:K)≠0 by norm_num))
    simpa only [map_mul,map_ofNat,map_one] using hq1
  apply quarticDegree P M hp hm b B c hb hl
  rw [hz b hb hq,hd]
  linear_combination 2*(A*B^2-2*(A*B)*B+G)*hu

#print axioms degreeBound
#print axioms quartic
#print axioms quarticDegree
#print axioms criticalUnit
#print axioms movingCenter
#print axioms criticalBound

end CriticalDegree
