import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace MarkedFibers

/- A vertex is fixed at birth. l and r name its (at most two) initial directions.
A new leaf at this vertex starts with its weight m. Subdivision next to it adds m.
Inside a direction one may duplicate a weight or subdivide an edge. -/
inductive Weight (m l r : ℕ) : ℕ → ℕ → Prop where
  | initialLeft (w : ℕ) : Weight m l r l w
  | initialRight (w : ℕ) : Weight m l r r w
  | sprout (i : ℕ) : Weight m l r i m
  | duplicate {i w : ℕ} : Weight m l r i w → Weight m l r i w
  | incident {i w : ℕ} : Weight m l r i w → Weight m l r i (m+w)
  | interior {i a b : ℕ} : Weight m l r i a → Weight m l r i b →
      Weight m l r i (a+b)

theorem sumMultiples {m a b : ℕ} (ha : m ∣ a) (hb : m ∣ b) : m ∣ a+b := by
  obtain ⟨u,rfl⟩ := ha
  obtain ⟨v,rfl⟩ := hb
  exact ⟨u+v, (Nat.mul_add m u v).symm⟩

theorem branchMultiples {m l r i w : ℕ} (h : Weight m l r i w)
    (hl : i ≠ l) (hr : i ≠ r) : m ∣ w := by
  induction h with
  | initialLeft _ => exact False.elim (hl rfl)
  | initialRight _ => exact False.elim (hr rfl)
  | sprout _ => exact dvd_refl m
  | duplicate _ ih => exact ih hl hr
  | incident _ ih => exact sumMultiples (dvd_refl m) (ih hl hr)
  | interior _ _ ih ig => exact sumMultiples (ih hl hr) (ig hl hr)

theorem oldDirection {m l r i w : ℕ} (h : Weight m l r i w)
    (hnd : ¬m ∣ w) : i=l ∨ i=r := by
  by_cases hl : i=l
  · exact Or.inl hl
  by_cases hr : i=r
  · exact Or.inr hr
  exact False.elim (hnd (branchMultiples h hl hr))

theorem medianDivisor {m l r i j k a b c : ℕ}
    (hi : Weight m l r i a) (hj : Weight m l r j b) (hk : Weight m l r k c)
    (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) :
    m ∣ a ∨ m ∣ b ∨ m ∣ c := by
  by_cases ha : m ∣ a
  · exact Or.inl ha
  by_cases hb : m ∣ b
  · exact Or.inr (Or.inl hb)
  by_cases hc : m ∣ c
  · exact Or.inr (Or.inr hc)
  have h1 := oldDirection hi ha
  have h2 := oldDirection hj hb
  have h3 := oldDirection hk hc
  omega

theorem threeSmallImpossible {m l r i j k a b c : ℕ}
    (hi : Weight m l r i a) (hj : Weight m l r j b) (hk : Weight m l r k c)
    (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i)
    (ha : 0<a ∧ a<m) (hb : 0<b ∧ b<m) (hc : 0<c ∧ c<m) : False := by
  rcases medianDivisor hi hj hk hij hjk hki with h|h|h
  · exact ha.2.not_ge (Nat.le_of_dvd ha.1 h)
  · exact hb.2.not_ge (Nat.le_of_dvd hb.1 h)
  · exact hc.2.not_ge (Nat.le_of_dvd hc.1 h)

theorem threeUnits {m l r i j k : ℕ}
    (hi : Weight m l r i 1) (hj : Weight m l r j 1) (hk : Weight m l r k 1)
    (hij : i ≠ j) (hjk : j ≠ k) (hki : k ≠ i) (hm : 0<m) : m=1 := by
  by_contra h
  have hu : 0<1 ∧ 1<m := by omega
  exact threeSmallImpossible hi hj hk hij hjk hki hu hu hu

theorem straightPhase (A N Z n j s k t : ℤ)
    (hs : A*N-1=s*k) (he : n-A*Z*j=s*t) :
    n*N-Z*j=s*(N*t+k*Z*j) := by
  linear_combination Z*j*hs + N*he

theorem strictPosition (n N Z j s k : ℤ) (hs : 0<s)
    (ha : n*N-Z*j=s*k) (hb : Z*j<n*N) : 0<k := by
  by_contra h
  linarith [mul_nonpos_of_nonneg_of_nonpos hs.le (le_of_not_gt h)]

theorem unchangedAbove (a b c d : ℚ) (hab : a<b) (hc : c≤a) (hd : d=b) :
    c<d := by linarith

theorem commonShift (N r b Z s A : ℤ) (h : s*b=A*N-1) :
    s*(N*r+b*Z)=N*(s*r+A*Z)-Z := by linear_combination Z*h

theorem markCongruence (N L a t f k : ℤ) (hm : N*a-L*t=f) :
    N*(a+L*k)-L*(t+N*k)=f := by linear_combination hm

theorem markPrimitive (u v a h z : ℤ) (he : u*a-v*h=1)
    (ha : z ∣ a) (hh : z ∣ h) : z ∣ (1 : ℤ) := by
  rw [← he]
  obtain ⟨t,ht⟩ := ha
  obtain ⟨w,hw⟩ := hh
  refine ⟨u*t-v*w, ?_⟩
  rw [ht,hw]
  ring

theorem markSmaller (f N b c : ℕ) (hf : f≤N) (hc : 1≤c)
    (h : N+c≤b) : f<b := by omega

theorem medianCap (h a b c B : ℕ) (ha : 0<a) (hb : 0<b) (hc : 0<c)
    (hd : h ∣ a ∨ h ∣ b ∨ h ∣ c) (hm : a+b+c≤B) : h+2≤B := by
  rcases hd with k|k|k
  · have := Nat.le_of_dvd ha k
    omega
  · have := Nat.le_of_dvd hb k
    omega
  · have := Nat.le_of_dvd hc k
    omega

theorem forbidIntegral (h W f N : ℤ) (he : ¬h ∣ W*N) (hd : f ∣ N) :
    ¬h ∣ f := by
  intro H
  exact he (dvd_mul_of_dvd_right (dvd_trans H hd) W)

theorem deficit (H J G g delta : ℤ) (he : 2*delta=H-J-G+2*g)
    (hn : 0≤delta) (hz : delta ≠ 0) : J+G-2*g+2≤H := by omega

#print axioms sumMultiples
#print axioms branchMultiples
#print axioms oldDirection
#print axioms medianDivisor
#print axioms threeSmallImpossible
#print axioms threeUnits
#print axioms straightPhase
#print axioms strictPosition
#print axioms unchangedAbove
#print axioms commonShift
#print axioms markCongruence
#print axioms markPrimitive
#print axioms markSmaller
#print axioms medianCap
#print axioms forbidIntegral
#print axioms deficit

end MarkedFibers
