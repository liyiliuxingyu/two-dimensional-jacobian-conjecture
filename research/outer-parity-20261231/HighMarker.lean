import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace HighMarker

theorem fifthStep (E g c w s : ℤ) (he : 9 ≤ E) (hg : 2 ≤ g)
    (ht : s=g*E) (hc : 5*c=16*g+3)
    (ha : c < w) (hb : w ≤ 5*c) :
    2*s < 4*s-w ∧ 4*s-w < 4*s-c ∧ (4*s-c)-(4*s-w) < 16*g := by
  have h := mul_le_mul_of_nonneg_left he (show 0 ≤ g by omega)
  omega

theorem evenQuotient (g q : ℤ) (hg : 0 < g) (he : 2 ∣ g)
    (ho : ¬2 ∣ q) (hq : 0 < q) (hd : q ∣ g) :
    3*g ≤ 4*g-2*q := by
  obtain ⟨k,hk⟩ := hd
  have hkpos : 0 < k := pos_of_mul_pos_right (show 0 < q*k by omega) (by omega)
  have hn : k ≠ 1 := by intro ha; rw [ha,mul_one] at hk; omega
  have h := mul_le_mul_of_nonneg_left (show 2 ≤ k by omega) (le_of_lt hq)
  omega

theorem shortInterval (E g B M R I : ℤ) (he : 9 ≤ E)
    (hg : 2 ≤ g) (hb : 5*B=20*(g*E)-M-3) (hm : M=16*g)
    (hr : 3*(g*E) ≤ R)
    (hi : I*M ≤ B-R+2-E) : 16*I < E ∧ 2+10*I < E := by
  rw [hm] at hi
  have hu : 16*I < E := by
    by_contra! hl
    have hh := mul_le_mul_of_nonneg_right hl (show 0 ≤ g by omega)
    linarith
  omega

theorem smallGrid (E M B s : ℤ) (he : 9 ≤ E) (hs : E ∣ s)
    (hm : E ∣ M) (hb : 5*B=20*s-M-3) :
    ¬ E ∣ B ∧ ¬ E ∣ B+2 := by
  rcases hs with ⟨v,hv⟩
  rcases hm with ⟨u,hu⟩
  constructor
  · rintro ⟨k,hk⟩
    have hd : E ∣ 3 := ⟨20*v-u-5*k,by linear_combination 20*hv-hu-5*hk+hb⟩
    have h := Int.le_of_dvd (by decide : (0:ℤ) < 3) hd
    omega
  · rintro ⟨k,hk⟩
    have hd : E ∣ 7 := ⟨5*k-20*v+u,by linear_combination 5*hk-20*hv+hu-hb⟩
    have h := Int.le_of_dvd (by decide : (0:ℤ) < 7) hd
    omega

theorem above (E M B s U : ℤ) (he : 9 ≤ E) (hs : E ∣ s)
    (hu : E ∣ U) (hb : 5*B=20*s-M-3)
    (hc : U-B=2-M) (hd : E ∣ U-B) : False := by
  rcases hs with ⟨v,hv⟩
  rcases hu with ⟨r,hr⟩
  rcases hd with ⟨k,hk⟩
  have h : E ∣ 5 := ⟨20*v-5*r+6*k,by
    linear_combination 20*hv - 5*hr + 6*hk + hb - hc⟩
  have h' := Int.le_of_dvd (by decide : (0:ℤ) < 5) h
  omega

theorem equal (E M B s U : ℤ) (he : 9 ≤ E) (hs : E ∣ s)
    (hu : E ∣ U) (hb : 5*B=20*s-M-3)
    (hc : U-B= -M) (hd : E ∣ U-B-2) : E=9 := by
  rcases hs with ⟨v,hv⟩
  rcases hu with ⟨r,hr⟩
  rcases hd with ⟨k,hk⟩
  have h : E ∣ 9 := ⟨5*r-20*v-6*k,by
    linear_combination 5*hr - 20*hv - 6*hk - hb + hc⟩
  have h' := Int.le_of_dvd (by decide : (0:ℤ) < 9) h
  omega

theorem nextTerm (M : ℤ) (h : 9 ∣ M+2) : ¬9 ∣ M+4 := by omega

theorem coefficient (w A z : ℚ) (hw : w= -2) (ha : 5*A=w) (hz : z=1+A) :
    z=3/5 ∧ z ≠ 0 := by constructor <;> linarith

#print axioms fifthStep
#print axioms evenQuotient
#print axioms shortInterval
#print axioms smallGrid
#print axioms above
#print axioms equal
#print axioms nextTerm
#print axioms coefficient

end HighMarker
