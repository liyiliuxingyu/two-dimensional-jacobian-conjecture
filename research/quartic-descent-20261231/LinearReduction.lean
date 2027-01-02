import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace LinearReduction
variable {R : Type*} [CommRing R]

theorem substituteQuad (a b c v u : R) :
    a+b*v+c*v^2-(b+2*c*v)*(v+u)+c*(v+u)^2=a+b*(-u)+c*(-u)^2 := by
  ring

theorem replacePower {K : Type*} [AddCommGroup K] (S : ℕ → Set R)
    (hm : ∀ {i j : ℕ} {x y : R}, x ∈ S i → y ∈ S j → x*y ∈ S (i+j))
    (v u : R) (hv : v ∈ S 2) (hu : -u ∈ S 2)
    (ψ : R →+ K) (k : ℕ)
    (he : ∀ i : ℕ, i+2=k → ∀ q ∈ S i, ψ ((v+u)*q)=0)
    (n i : ℕ) (h : 2*n+i=k) (m : R) (h0 : m ∈ S i) :
    ψ (v^n*m)=ψ ((-u)^n*m) := by
  have hp (j : ℕ) : v^j ∈ S (2*j) ∨ j=0 := by
    induction j with
    | zero => exact Or.inr rfl
    | succ j ih =>
      left
      rcases ih with hj|rfl
      · rw [pow_succ,show 2*(j+1)=2*j+2 by omega]
        exact hm hj hv
      · simpa using hv
  induction n generalizing i m with
  | zero => rw [pow_zero,pow_zero]
  | succ n ih =>
    have hx : v^n*m ∈ S (2*n+i) := by
      rcases hp n with h1|e
      · exact hm h1 h0
      · simpa [e] using h0
    calc
      ψ (v^(n+1)*m) = ψ (v^n*(-u*m)) := by
        apply sub_eq_zero.mp
        rw [← map_sub,show v^(n+1)*m-v^n*(-u*m)=(v+u)*(v^n*m) by ring]
        exact he _ (by omega) _ hx
      _ = ψ ((-u)^n*(-u*m)) := ih (2+i) (by omega) _ (hm hu h0)
      _ = ψ ((-u)^(n+1)*m) := by rw [pow_succ,mul_assoc]

theorem vanishingAfter {V W : Type*} [Zero V] [Zero W] (r : V → W)
    (hr : ∀ v, r v=0 → v=0) (P : W → W → Prop)
    (hp : ∀ x y, P x y → x=0 ∧ y=0) (a b : V) (h : P (r a) (r b)) :
    a=0 ∧ b=0 := by
  obtain ⟨ha,hb⟩ := hp _ _ h
  exact ⟨hr a ha,hr b hb⟩

theorem threeBlocks {V W Y : Type*} [Zero V] [Zero W] [Zero Y]
    (f g h : V → W) (p : W → V) (r : W → Y)
    (e : ∀ x, p (f x)=x) (pg : p (g 0)=0) (ph : p (h 0)=0)
    (inj : ∀ x, r (f (p (g x)))=r (g x) → r (f (p (h x)))=r (h x) →
                  g (p (h x))=h (p (g x)) → x=0)
    (x y z : V) (h1 : g x=f y) (h2 : h x=f z) (h3 : g z=h y) :
    x=0 ∧ y=0 ∧ z=0 := by
  have hy : p (g x)=y := by rw [h1,e]
  have hz : p (h x)=z := by rw [h2,e]
  have hx := inj x (by rw [hy,h1]) (by rw [hz,h2]) (by rw [hy,hz,h3])
  exact ⟨hx,by rw [← hy,hx,pg],by rw [← hz,hx,ph]⟩

theorem lastWitness (x : R) [IsDomain R] (h : x≠0) :
    x*x^6≠0 ∧ x*x^7≠0 :=
  ⟨mul_ne_zero h (pow_ne_zero 6 h),mul_ne_zero h (pow_ne_zero 7 h)⟩

#print axioms substituteQuad
#print axioms replacePower
#print axioms vanishingAfter
#print axioms threeBlocks
#print axioms lastWitness

end LinearReduction
