import Mathlib.Data.ZMod.Basic
import Mathlib.Logic.Equiv.Defs

namespace FourBlocks
abbrev Bit := ZMod 2
theorem transport {S T : Type*} (f : S → Bit) (g : T → Bit)
    (P : S → S) (Q : T → T) (h : S → T) (x : S) (a b c : Bit)
    (ht : ∀ y, g (h y)=f y+c) (hc : Q (h x)=h (P x))
    (hp : f (P x)=f x+a) (hq : g (Q (h x))=g (h x)+b) : a=b := by
  rw [hc,ht,hp,ht] at hq
  rw [add_right_comm] at hq
  exact add_left_cancel hq

section
variable {S : Type*} (A B : S → S) (U V : S → Prop)
variable (au : ∀ x, U x → U (A x)) (bv : ∀ x, V x → V (B x))
         (av : ∀ x, V (A x) ↔ ¬V x) (bu : ∀ x, U (B x) ↔ ¬U x)
         (aba : ∀ x, U x → A (B (A x))=B x)
         (bab : ∀ x, V x → B (A (B x))=A x)
         (ai : Function.Injective A) (bi : Function.Injective B)

include au aba in
theorem gridOne (x : S) (hu : U x) : A (B (A (A x)))=B (A x) :=
  aba _ (au x hu)

include bv bab in
theorem gridTwo (x : S) (hv : V x) : B (A (B (B x)))=A (B x) :=
  bab _ (bv x hv)

include av in
theorem doubleA (x : S) (hv : V x) : V (A (A x)) := by
  exact (av _).mpr (fun h => ((av _).mp h) hv)

include bu in
theorem doubleB (x : S) (hu : U x) : U (B (B x)) := by
  exact (bu _).mpr (fun h => ((bu _).mp h) hu)

include ai bi au bv av aba bab in
theorem inverseSquare (x : S) (hu : U x) (hv : V x) :
    B (B (A (A x)))=x := by
  apply ai
  apply bi
  rw [bab _ (bv _ (doubleA A V av x hv)),aba _ (au x hu)]

include ai bi au bv bu aba bab in
theorem otherSquare (x : S) (hu : U x) (hv : V x) :
    A (A (B (B x)))=x := by
  apply bi
  apply ai
  rw [aba _ (au _ (doubleB B U bu x hu)),bab _ (bv x hv)]

include bv aba bab bu in
theorem lastRow (x : S) (hu : U x) (hv : V x) :
    A (A (B x))=B (B (B x)) ∧ B (A (B x))=A x := by
  constructor
  · rw [← bab _ (bv x hv),aba _ (doubleB B U bu x hu)]
  · exact bab x hv
end

inductive Row | r0 | r1 | r2 | r3
open Row
variable {I : Type*}
def left (P : I ≃ I) : Row × I → Row × I
  | (r0,x) => (r1,x)
  | (r1,x) => (r0,P x)
  | (r2,x) => (r3,x)
  | (r3,x) => (r2,P.symm x)
def right (P : I ≃ I) : Row × I → Row × I
  | (r0,x) => (r2,x)
  | (r1,x) => (r3,P x)
  | (r2,x) => (r0,P.symm x)
  | (r3,x) => (r1,x)

theorem invariant (P : I ≃ I) (D : I → Prop)
    (hp : ∀ x, D x ↔ D (P x)) (p : Row × I) :
    (D p.2 ↔ D (left P p).2) ∧ (D p.2 ↔ D (right P p).2) := by
  obtain ⟨r,x⟩ := p
  have hs : D x ↔ D (P.symm x) := by simpa using (hp (P.symm x)).symm
  cases r <;> simp only [left, right] <;> constructor <;> first | exact hs | exact hp x | trivial

theorem fullOrbit (P : I ≃ I) (D : I → Prop)
    (hp : ∀ x, D x ↔ D (P x)) (i : I) (hi : D i)
    (tr : ∀ f : Row × I → Prop,
      (∀ p, (f p ↔ f (left P p)) ∧ (f p ↔ f (right P p))) →
        f (r0,i) → ∀ q, f q) : ∀ j, D j := by
  intro j
  exact tr (fun p => D p.2) (invariant P D hp) hi (r0,j)

#print axioms transport
#print axioms gridOne
#print axioms gridTwo
#print axioms doubleA
#print axioms doubleB
#print axioms inverseSquare
#print axioms otherSquare
#print axioms lastRow
#print axioms invariant
#print axioms fullOrbit

end FourBlocks
