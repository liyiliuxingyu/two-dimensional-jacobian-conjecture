import Mathlib.Data.Set.Image
import Mathlib.Data.Fintype.Card
namespace FiveColumns

variable {Ω : Type*}

def word (T V : Equiv.Perm Ω) (x : Ω) := T.symm (V (T (V.symm x)))

theorem hit (T V : Equiv.Perm Ω) (a b c d y : Ω)
    (ta : T a=c) (tc : T c=b) (tb : T b=a) (td : T d=d) (ty : T y=y)
    (va : V a=d) (vd : V d=y) (vy : V y=a) (vb : V b=b) (vc : V c=c) :
    word T V a=b ∧ word T V b=d ∧ word T V d=a ∧
    word T V c=c ∧ word T V y=y := by
  have inv (f : Equiv.Perm Ω) (x z : Ω) (h : f x=z) : f.symm z=x :=
    f.symm_apply_eq.mpr h.symm
  have ia := inv V _ _ vy
  have ib := inv V _ _ vb
  have idd := inv V _ _ va
  have ic := inv V _ _ vc
  have iy := inv V _ _ vd
  unfold word
  refine ⟨?_,?_,?_,?_,?_⟩
  · rw [ia,ty,vy,inv T _ _ tb]
  · rw [ib,tb,va,inv T _ _ td]
  · rw [idd,ta,vc,inv T _ _ ta]
  · rw [ic,tc,vb,inv T _ _ tc]
  · rw [iy,td,vd,inv T _ _ ty]

theorem miss (T V : Equiv.Perm Ω) (x : Ω)
    (tx : T x=x) (prev : T (V.symm x)=V.symm x) :
    word T V x=x := by
  unfold word
  rw [prev,V.apply_symm_apply]
  exact T.symm_apply_eq.mpr tx.symm

theorem fixed_target (T V : Equiv.Perm Ω) (x : Ω)
    (vx : V x=x) (next : V (T x)=T x) :
    word T V x=x := by
  have inv : V.symm x=x := V.symm_apply_eq.mpr vx.symm
  unfold word
  rw [inv,next,T.symm_apply_apply]

theorem detected (P Q : Equiv.Perm Ω) (a b c y v : Ω)
    (pv : P v=a) (pb : P b=c) (qy : Q y=b) :
    P (Q (P.symm a))=c ↔ v=y := by
  rw [← pv,P.symm_apply_apply,← pb, P.apply_eq_iff_eq,← qy,Q.apply_eq_iff_eq]

theorem all_hits {I : Type*} [Finite I] (x y : I → Ω)
    (g : Equiv.Perm Ω) (ix : Function.Injective x)
    (hits : ∀ i, ∃ j, g (x i)=y j) :
    g '' Set.range x = Set.range y := by
  choose f hf using hits
  have inj : Function.Injective f := by
    intro i j e
    apply ix
    apply g.injective
    rw [hf,hf,e]
  have sur := (Finite.injective_iff_surjective).mp inj
  refine Set.Subset.antisymm ?_ ?_
  · rintro _ ⟨_,⟨i,rfl⟩,rfl⟩
    exact ⟨f i,(hf i).symm⟩
  · rintro _ ⟨j,rfl⟩
    obtain ⟨i,rfl⟩ := sur j
    exact ⟨_,⟨i,rfl⟩,hf i⟩

section Coarsest
variable {I X B : Type*}
  (pos : I → X → Ω) (block : Ω → B)
  (G S : Set (Ω → Ω))

def Stable (P : Ω → Prop) (S' : Set (Ω → Ω)) : Prop :=
  ∀ g ∈ S', ∀ u, P u → P (g u)

def Compatible (b : Ω → B) (A : Set (Ω → Ω)) : Prop :=
  ∀ g ∈ A, ∀ x y, b x=b y → b (g x)=b (g y)

theorem row
    (diag : ∀ (x y z : X), x≠y → z≠y → ∃ g ∈ G,
      (∀ i, g (pos i x)=pos i z) ∧ ∀ i, g (pos i y)=pos i y)
    (extra : ∀ x y, x≠y → ∃ z : X, z≠x ∧ z≠y)
    (closed : Compatible block G)
    (i j : I) (x y : X) (diff : x≠y)
    (same : block (pos i x)=block (pos j y)) :
    ∀ z, block (pos i z)=block (pos j y) := by
  have part (z : X) (h : z≠y) : block (pos i z)=block (pos j y) := by
    obtain ⟨g,hg,mv,fix⟩ := diag x y z diff h
    have r := closed g hg _ _ same
    rwa [mv,fix] at r
  intro z
  by_cases he : z=y
  · subst z
    obtain ⟨w,wx,wy⟩ := extra x y diff
    obtain ⟨g,hg,mv,fix⟩ := diag w x y wx diff.symm
    have r := closed g hg _ _ ((part w wy).trans same.symm)
    rw [mv,fix] at r
    exact r.trans same
  · exact part z he

theorem collapse
    (trans : ∀ P : Ω → Prop, Stable P S → (∃ x, P x) → ∀ x, P x)
    (fixed : ∀ g ∈ S, ∃ x, ∀ i, g (pos i x)=pos i x)
    (closed : Compatible block S)
    (i : I) (u : Ω) (full : ∀ z, block (pos i z)=block u) :
    ∀ v, block v=block u := by
  refine trans (fun v => block v=block u) ?_ ⟨u,rfl⟩
  intro g hg v hv
  obtain ⟨x,hx⟩ := fixed g hg
  have r := closed g hg v (pos i x) (hv.trans (full x).symm)
  rw [hx,full] at r
  exact r

end Coarsest

#print axioms hit
#print axioms miss
#print axioms fixed_target
#print axioms detected
#print axioms all_hits
#print axioms row
#print axioms collapse

end FiveColumns
