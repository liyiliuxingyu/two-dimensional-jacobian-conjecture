import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace OrdinaryIndex

section Dual
variable {M E R : Type*} [Zero E] [AddZeroClass R]

theorem blockKernel (pair : M → M → R) (rest : E → E → R)
    (B A : M × E → Prop) (integral : R → Prop)
    (per : ∀ x : M × E, A x ↔
        ∀ y : M × E, B y → integral (pair x.1 y.1 + rest x.2 y.2))
    (orth : ∀ v, rest 0 v = 0) (x : M) :
    A (x,0) ↔ ∀ y, (∃ v, B (y,v)) → integral (pair x y) := by
  rw [per]
  constructor
  · rintro h y ⟨v,hv⟩
    simpa [orth] using h (y,v) hv
  · rintro h ⟨y,v⟩ hv
    simpa [orth] using h y ⟨v,hv⟩

theorem composeTest {K : Type*} [CommRing K]
    (A W : K → Prop) (p : K → K) (test : K → Prop)
    (criterion : ∀ x, A x ↔ ∀ a, A a → test (x*a))
    (stable : ∀ x a, W x → A a → W (x*a))
    (lin : ∀ x a, p (x*a)=p x*a)
    (one : A 1) : (∀ x, W x → A (p x)) ↔ ∀ x, W x → test (p x) := by
  constructor
  · intro h x hx
    simpa using (criterion _).mp (h x hx) 1 one
  · intro h x hx
    apply (criterion _).mpr
    intro a ha
    rw [← lin]
    exact h _ (stable x a hx ha)
end Dual

variable {D d e k m b δ lamL lamR ν Δ T U P L eps : ℤ}

theorem gain (h : T+L=D*δ) (hk : L+lamL=2*e*k*δ) :
    T=(D-2*e*k)*δ+lamL := by linarith

theorem thick (n τ σ α : ℤ) (hh : σ=e*k*(2*δ-1)+n)
    (hb : τ=σ+α+T-D*δ) (ht : T=(D-2*e*k)*δ+lamL) :
    τ=α+lamL-e*k+n := by linarith

theorem trace (h : d=D-e*k)
    (hp : P=d*(2*δ+m-1)-k*(2*δ-1)-eps)
    (hl : T=(D-2*e*k)*δ+lamL) (hr : U=(D-2*e*k)*δ+lamR)
    (ht : P=T+U+L+d*(m-1)) :
    L=2*k*(e-1)*δ+k-eps-lamL-lamR := by
  rw [show D=d+e*k by linarith] at hl hr
  linarith

theorem original (hp : P=d*(2*δ+m-1)-k*(2*δ-1)-1)
    (h : P=m*d-b+2*ν) :
    2*ν=(2*δ-1)*(d-k)+b-1 := by linarith

theorem direction (j : ℤ) (νr F : ℕ → ℤ) (a : ℕ)
    (zero : F 0=0) (step : ∀ i<a,
    j*(νr (i+1)-νr i)=1+F i-F (i+1)) :
    j*(νr a-νr 0)=(a:ℤ)-F a := by
  induction a with
  | zero => simp [zero]
  | succ a ih =>
    have h := step a (by omega)
    have hi := ih (fun i hk => step i (by omega))
    push_cast
    linarith

theorem directionGraph (j a F Δ₀ ν₀ : ℤ)
    (ho : j*(ν-ν₀)=a-F) (hn : ν=Δ+T) (hn0 : ν₀=Δ₀+U)
    (hl : T=(D-2*e*k)*δ+lamL) (hr : U=(D-2*e*k)*δ+lamR) :
    j*(Δ-Δ₀+lamL-lamR)=a-F := by
  rw [hn,hn0,hl,hr] at ho
  linarith

theorem maxAtZero (j a F ν₀ : ℤ) (h : j*(ν-ν₀)=a-F)
    (ha : a<j) (hj : 0<j) (hf : 0≤F) : ν≤ν₀ := by
  by_contra hi
  have := mul_le_mul_of_nonneg_left (show 1≤ν-ν₀ by omega) hj.le
  linarith

theorem degreeBound (hδ : 1≤δ) (hb : 1≤b) (hn : b-1≤ν)
    (h : 2*ν=(2*δ-1)*(d-k)+b-1) : k≤d := by
  by_contra hneg
  have := mul_neg_of_pos_of_neg (show 0<2*δ-1 by omega) (show d-k<0 by omega)
  linarith

theorem equalDegree (h : 2*ν=(2*δ-1)*(d-k)+b-1) (hb : 1≤b)
    (hn : b-1≤ν) (hd : d=k) : ν=0 ∧ b=1 := by
  rw [hd,sub_self,mul_zero] at h
  omega

theorem zeroWeight (h : d-b+2*Δ=2*k*(e-1)*δ+k-1-2*lamL)
    (hΔ : b-1≤Δ) :
    2*lamL≤2*k*(e-1)*δ-(d-k)-(b-1) := by linarith

theorem otherWeight (s x y : ℤ) (h : d-b+s+x+y=2*k*(e-1)*δ+k-lamL-lamR)
    (hx : b-s≤x) (hy : b-s≤y) :
    lamL+lamR≤2*k*(e-1)*δ+k-d-(b-s) := by linarith

#print axioms blockKernel
#print axioms composeTest
#print axioms gain
#print axioms thick
#print axioms trace
#print axioms original
#print axioms direction
#print axioms directionGraph
#print axioms maxAtZero
#print axioms degreeBound
#print axioms equalDegree
#print axioms zeroWeight
#print axioms otherWeight

end OrdinaryIndex
