import Mathlib.RingTheory.PowerSeries.Order
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

open PowerSeries
namespace FourOrders

variable {K : Type*} [Field K]

def distinct (x y : ℕ∞) := ∀ i : ℕ, x=↑i → y=↑i → False

def slot (f : K⟦X⟧) (r : ℕ) := ∀ i : ℕ, f.order=↑i → i%4=r

theorem fromSupport (f : K⟦X⟧) (h : ∀ i : ℕ, coeff i f≠0 → 4 ∣ i) :
    slot f 0 := by
  intro n hn
  exact Nat.mod_eq_zero_of_dvd (h n (order_eq_nat.mp hn).1)

theorem apart (f g : K⟦X⟧) {r s : ℕ} (hf : slot f r) (hg : slot g s) (e : r≠s) :
    distinct f.order g.order := by
  intro i h1 h2
  exact e ((hf i h1).symm.trans (hg i h2))

theorem join {a b c : ℕ∞} (ha : distinct a c) (hb : distinct b c) :
    distinct (min a b) c := by
  intro n hx hy
  rcases le_total a b with h|h
  · rw [min_eq_left h] at hx
    exact ha n hx hy
  · rw [min_eq_right h] at hx
    exact hb n hx hy

theorem minSum (f g : K⟦X⟧) (h : distinct f.order g.order) :
    (f+g).order=min f.order g.order := by
  by_cases e : f.order=g.order
  · by_cases hh : f.order=⊤
    · rw [order_eq_top.mp hh,zero_add,order_zero,min_eq_right le_top]
    · have H := (ENat.natCast_toNat hh).symm
      exact False.elim (h _ H (e.symm.trans H))
  exact order_add_of_order_ne f g e

theorem four (a b c d : K⟦X⟧)
    (ha : slot a 0) (hb : slot b 1) (hc : slot c 2) (hd : slot d 3) :
    (a+b+c+d).order=min (min (min a.order b.order) c.order) d.order := by
  have h1 := minSum a b (apart a b ha hb (by decide))
  have h2 : distinct (a+b).order c.order := by
    rw [h1]
    exact join (apart a c ha hc (by decide)) (apart b c hb hc (by decide))
  have hh := minSum (a+b) c h2
  rw [h1] at hh
  have h3 : distinct (a+b+c).order d.order := by
    rw [hh]
    exact join (join (apart a d ha hd (by decide)) (apart b d hb hd (by decide)))
      (apart c d hc hd (by decide))
  rw [minSum _ _ h3,hh]

theorem timesPower (f h : K⟦X⟧) (m i : ℕ) (hf : slot f 0) (hh : h.order=↑m)
    (hm : m%4=1) (hi : i<4) : slot (f*h^i) i := by
  intro k hk
  rw [order_mul,order_pow,hh,nsmul_eq_mul,← Nat.cast_mul] at hk
  by_cases e : f.order=⊤
  · simp [e] at hk
  have hc := ENat.natCast_toNat e
  have hc' := hf _ hc.symm
  rw [← hc,← Nat.cast_add,ENat.natCast_inj] at hk
  rw [← hk,Nat.add_mod,Nat.mul_mod,hc',hm,Nat.mod_eq_of_lt hi]
  omega

theorem threshold (a b c d h r : K⟦X⟧) (m : ℕ)
    (ha : slot a 0) (hb : slot b 0) (hc : slot c 0) (hd : slot d 0)
    (hh : h.order=↑m) (hm : m%4=1)
    (e : a+b*h+c*h^2+d*h^3=r*h^4) :
    (↑(4*m) : ℕ∞) ≤ a.order ∧ ↑(4*m) ≤ (b*h).order ∧
      ↑(4*m) ≤ (c*h^2).order ∧ ↑(4*m) ≤ (d*h^3).order := by
  have hb1 : slot (b*h) 1 := by simpa using timesPower b h m 1 hb hh hm (by decide)
  have ht : (↑(4*m) : ℕ∞) ≤ (a+b*h+c*h^2+d*h^3).order := by
    rw [e,order_mul,order_pow,hh,nsmul_eq_mul,← Nat.cast_mul]
    exact le_add_self
  rw [four a _ _ _ ha hb1 (timesPower c h m 2 hc hh hm (by decide))
    (timesPower d h m 3 hd hh hm (by decide)),le_min_iff,le_min_iff,le_min_iff] at ht
  exact ⟨ht.1.1.1,ht.1.1.2,ht.1.2,ht.2⟩

theorem gap (f h : K⟦X⟧) (m i k : ℕ) (hh : h.order=↑m)
    (ht : ↑(4*m) ≤ (f*h^i).order) (hk : 4*k+i*m<4*m) :
    coeff (4*k) f=0 := by
  by_contra he
  have hx := order_le _ he
  rw [order_mul,order_pow,hh,nsmul_eq_mul,← Nat.cast_mul] at ht
  have hu := le_trans ht (add_le_add_left hx (↑(i*m) : ℕ∞))
  rw [← Nat.cast_add,ENat.natCast_le_natCast] at hu
  omega

theorem cutoffs (z i k : ℕ) (hi : i≤3)
    (hk : k<(4-i)*(5*z+1)+1) :
    4*k+i*(20*z+5)<4*(20*z+5) := by
  have hu : i=0 ∨ i=1 ∨ i=2 ∨ i=3 := by omega
  rcases hu with rfl | rfl | rfl | rfl <;> norm_num at * <;> omega

#print axioms fromSupport
#print axioms apart
#print axioms join
#print axioms minSum
#print axioms four
#print axioms timesPower
#print axioms threshold
#print axioms gap
#print axioms cutoffs

end FourOrders
