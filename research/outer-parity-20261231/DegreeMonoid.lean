import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace DegreeMonoid

def Rep (p q n : ℕ) : Prop := ∃ a b : ℕ, n=p*a+q*b

theorem addRep (p q m n : ℕ) (hm : Rep p q m) (hn : Rep p q n) :
    Rep p q (m+n) := by
  obtain ⟨a,b,h⟩ := hm
  obtain ⟨c,d,k⟩ := hn
  exact ⟨a+c,b+d,by rw [h,k]; ring⟩

theorem scaleRep (p q m n : ℕ) (hm : Rep p q m) :
    Rep p q (m*n) := by
  obtain ⟨a,b,h⟩ := hm
  exact ⟨a*n,b*n,by rw [h]; ring⟩

theorem firstColumn (p q n : ℕ) : Rep p q (p*n) :=
  ⟨n,0,by simp⟩

theorem belowLarge (p q m : ℕ) (hm : Rep p q m) (hl : m < p) :
    q ∣ m := by
  obtain ⟨a,b,h⟩ := hm
  by_cases ha : a=0
  · exact ⟨b,by simpa [ha] using h⟩
  · have h0 := Nat.mul_le_mul_left p (show 1 ≤ a by omega)
    omega

theorem indecomposable (p q m n : ℕ) (h : ¬q ∣ p) (hm : Rep p q m)
    (hn : Rep p q n) (he : m+n=p) : m=0 ∨ n=0 := by
  by_contra bad
  have a := belowLarge p q m hm (by omega)
  have b := belowLarge p q n hn (by omega)
  obtain ⟨u,hu⟩ := a
  obtain ⟨v,hv⟩ := b
  exact h ⟨u+v,by rw [← he,hu,hv,mul_add]⟩

theorem onlyOnce (p q n k : ℕ) (hn : Rep p q n) (hp : ¬q ∣ p) (h : n*k=p) :
    k=1 := by
  have hp0 : p ≠ 0 := by intro a; apply hp; rw [a]; exact dvd_zero _
  have hn0 : n ≠ 0 := by intro a; rw [a,zero_mul] at h; omega
  have hk : k ≠ 0 := by intro a; rw [a,mul_zero] at h; omega
  by_contra hn1
  have b := Nat.mul_le_mul_left n (show 2 ≤ k by omega)
  have c := belowLarge p q n hn (by omega)
  exact hp (h ▸ dvd_mul_of_dvd_left c k)

theorem gapFour : ¬Rep 5 3 4 := by
  intro h
  have := belowLarge 5 3 4 h (by decide)
  omega

theorem thirdFive (m : ℕ) (h : Rep 5 3 m) (hp : m > 0)
    (he : m ≠ 3) : 5 ≤ m := by
  by_contra ht
  have := belowLarge 5 3 m h (by omega)
  omega

#print axioms addRep
#print axioms scaleRep
#print axioms firstColumn
#print axioms belowLarge
#print axioms indecomposable
#print axioms onlyOnce
#print axioms gapFour
#print axioms thirdFive

end DegreeMonoid
