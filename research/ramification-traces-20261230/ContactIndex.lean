import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace ContactIndex

def defect (a b : ℕ) := a - Nat.gcd a b

theorem defectBound {a : ℕ} (b : ℕ) (ha : 0 < a) :
    defect a b ≤ a-1 := by
  unfold defect
  have h := Nat.gcd_pos_of_pos_left b ha
  omega

theorem defectParity {a : ℕ} (b : ℕ) (ha : 0 < a) :
    defect a b % 2 = (a-1)*b % 2 := by
  have hg := Nat.gcd_le_left b ha
  have h : Nat.gcd a b % 2 = 0 ↔ a % 2 = 0 ∧ b % 2 = 0 := by
    simp only [← Nat.dvd_iff_mod_eq_zero]
    constructor
    · intro hd
      exact ⟨Nat.dvd_trans hd (Nat.gcd_dvd_left _ _),
        Nat.dvd_trans hd (Nat.gcd_dvd_right _ _)⟩
    · rintro ⟨u,v⟩
      exact Nat.dvd_gcd u v
  unfold defect
  rw [Nat.mul_mod]
  rcases Nat.mod_two_eq_zero_or_one a with he | he <;>
    rcases Nat.mod_two_eq_zero_or_one b with hf | hf <;>
    have : (a-1)%2 = (a%2+1)%2 := by omega
  all_goals rw [this,he,hf]; omega

theorem evenConsecutive (x : ℕ) : x*(x+1)%2 = 0 := by
  rw [Nat.mul_mod, Nat.add_mod]
  rcases Nat.mod_two_eq_zero_or_one x with h|h <;> rw [h]

theorem lowParity (p m L : ℕ) :
    defect (p*m+1) L % 2 = p*(m*L)%2 := by
  rw [defectParity L (by omega),Nat.add_sub_cancel,Nat.mul_assoc]

theorem edgeParity (p m r : ℕ) (hm : 0 < m) :
    p*defect m r % 2 = p*(r*(p*m+1))%2 := by
  rw [Nat.mul_mod p,defectParity r hm,Nat.mul_mod p (r*(p*m+1)),
    Nat.mul_mod (m-1),Nat.mul_mod r,Nat.add_mod,Nat.mul_mod p m]
  have hh : (m-1)%2=(m%2+1)%2 := by omega
  rw [hh]
  rcases Nat.mod_two_eq_zero_or_one p with a|a <;>
    rcases Nat.mod_two_eq_zero_or_one m with b|b <;>
    rcases Nat.mod_two_eq_zero_or_one r with c|c <;>
    rw [a,b,c]

theorem highParity (p m k h : ℕ) :
    defect (p+1) h % 2 = p*(m*k*(p*m+1)+h)%2 := by
  rw [defectParity h (by omega),Nat.add_sub_cancel,
    show p*(m*k*(p*m+1)+h)=(p*m*(p*m+1))*k+p*h by ring,
    Nat.add_mod,Nat.mul_mod (p*m*(p*m+1)),evenConsecutive]
  simp

def ram (p m r I : ℕ) :=
  if I < r*(p*m+1) then defect (p*m+1) (I/m)
  else if I = r*(p*m+1) then p*defect m r
  else defect (p+1) (I-r*(p*m+1))

theorem ramBound (p m r I : ℕ) (hm : 0 < m) :
    ram p m r I ≤ p*m := by
  unfold ram
  split
  · simpa using defectBound (I/m) (a:=p*m+1) (by omega)
  split
  · exact Nat.mul_le_mul_left p (Nat.sub_le _ _)
  · have h := defectBound (I-r*(p*m+1)) (a:=p+1) (by omega)
    have hp := Nat.mul_le_mul_left p (show 1 ≤ m by omega)
    omega

theorem ramParity (p m r I : ℕ) (hm : 0 < m)
    (hl : I < r*(p*m+1) → m ∣ I) (hh : r*(p*m+1)<I → m ∣ r) :
    ram p m r I % 2 = p*I%2 := by
  unfold ram
  split
  · next he => rw [lowParity,Nat.mul_div_cancel' (hl he)]
  split
  · next he => rw [he,edgeParity _ _ _ hm]
  · obtain ⟨k,hk⟩ := hh (by omega)
    subst r
    rw [highParity p m k, Nat.add_sub_of_le (by omega : m*k*(p*m+1) ≤ I)]

theorem smooth (p r I : ℕ) : ram p 1 r I = defect (p+1) I := by
  unfold ram
  rw [Nat.mul_one]
  split
  · simp
  split
  · next h =>
      rw [h]
      simp [defect]
  · have h : I-r*(p+1)+r*(p+1) = I := by omega
    have hd := Nat.gcd_add_mul_right_right (p+1) (I-r*(p+1)) r
    rw [h] at hd
    unfold defect
    rw [hd]

theorem defectZero (a b : ℕ) (ha : 0 < a) :
    defect a b = 0 ↔ a ∣ b := by
  have hl := Nat.gcd_le_left b ha
  unfold defect
  have he := Nat.gcd_dvd_right a b
  constructor
  · intro h
    have h' : a.gcd b = a := by omega
    rw [h'] at he
    exact he
  · intro h
    have hb := Nat.dvd_gcd (Nat.dvd_refl a) h
    have := Nat.le_of_dvd (Nat.gcd_pos_of_pos_left b ha) hb
    omega

theorem ramZero (p m r I : ℕ) (hm : 0 < m) (hp : 0 < p) :
    ram p m r I = 0 ↔
      if I < r*(p*m+1) then p*m+1 ∣ I/m
      else if I = r*(p*m+1) then m ∣ r
      else p+1 ∣ I-r*(p*m+1) := by
  unfold ram
  split
  · exact defectZero _ _ (by omega)
  split
  · rw [Nat.mul_eq_zero,or_iff_right (by omega : p ≠ 0),defectZero _ _ hm]
  · exact defectZero _ _ (by omega)

#print axioms defectBound
#print axioms defectParity
#print axioms evenConsecutive
#print axioms lowParity
#print axioms edgeParity
#print axioms highParity
#print axioms ramBound
#print axioms ramParity
#print axioms smooth
#print axioms defectZero
#print axioms ramZero

end ContactIndex
