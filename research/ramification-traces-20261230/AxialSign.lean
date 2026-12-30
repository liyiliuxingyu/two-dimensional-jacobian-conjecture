import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

namespace AxialSign

theorem cycles (j e k m a L : ℕ) (hc : Nat.Coprime j e)
    (h : j*L = (j*k*m-1)+e*a) :
    Nat.gcd e L = Nat.gcd e (j*k*m-1) := by
  rw [Nat.gcd_comm,←Nat.Coprime.gcd_mul_left_cancel L hc,h,Nat.gcd_comm,
      Nat.gcd_add_mul_left_right]

theorem gcdParity (a b : ℕ) :
    Nat.gcd a b % 2 = 0 ↔ a % 2 = 0 ∧ b % 2 = 0 := by
  simp only [← Nat.dvd_iff_mod_eq_zero]
  constructor
  · intro hd
    exact ⟨Nat.dvd_trans hd (Nat.gcd_dvd_left _ _),
      Nat.dvd_trans hd (Nat.gcd_dvd_right _ _)⟩
  · rintro ⟨u,v⟩
    exact Nat.dvd_gcd u v

theorem coprimeParity (j e : ℕ) (hc : Nat.Coprime j e) (he : e%2=0) :
    j%2=1 := by
  have h := gcdParity j e
  rw [hc.gcd_eq_one] at h
  omega

theorem normalParity (j e k m a L : ℕ) (hc : Nat.Coprime j e)
    (h : j*L = (j*k*m-1)+e*a) (hj : j>0) (hk : k>0) (hm : m>0)
    (he : e%2=0) : L%2=(k*m-1)%2 := by
  have hjm := coprimeParity j e hc he
  have ht : j*L+1=j*(k*m)+e*a := by
    rw [h,← Nat.mul_assoc]
    have hb := Nat.mul_pos (Nat.mul_pos hj hk) hm
    omega
  have hx := congrArg (fun x => x%2) ht
  rw [Nat.add_mod,Nat.add_mod (j*(k*m)),Nat.mul_mod j L,
      Nat.mul_mod j (k*m),Nat.mul_mod e a,he,hjm] at hx
  have := Nat.mul_pos hk hm
  omega

theorem towerParity (e k m L : ℕ) (hk : k>0) (hm : m>0) (he : e>0)
    (hL : e%2=0 → L%2=(k*m-1)%2) :
    ((k-1)*e+(e-1)*L)%2=((k-1)+k*(e-1)*(m-1))%2 := by
  have hb : ((e-1)*L)%2 = ((e-1)*(k*m-1))%2 := by
    rw [Nat.mul_mod,Nat.mul_mod (e-1) (k*m-1)]
    rcases Nat.mod_two_eq_zero_or_one e with h|h
    · rw [hL h]
    · rw [show (e-1)%2=0 by omega]
      simp
  have heq : (k-1)*e+(e-1)*(k*m-1)=
      ((k-1)+k*(e-1)*(m-1))+2*((k-1)*(e-1)) := by
    cases k with
    | zero => omega
    | succ k =>
      cases e with
      | zero => omega
      | succ e =>
        cases m with
        | zero => omega
        | succ m =>
          rw [show (k+1)*(m+1)-1=k*m+k+m by
            rw [show (k+1)*(m+1)=k*m+k+m+1 by ring]
            omega]
          simp only [Nat.add_sub_cancel]
          ring
  omega

theorem blockParity (e k L : ℕ) (he : e>0) (hk : k>0) :
    (k*e-Nat.gcd e L)%2=((k-1)*e+(e-1)*L)%2 := by
  have h1 := Nat.gcd_le_left L he
  have h2 := gcdParity e L
  have h3 := Nat.le_mul_of_pos_left e hk
  have hh : (k-1)*e=k*e-e := Nat.sub_mul k 1 e |>.trans (by rw [one_mul])
  have ht : (e-1)%2=(e%2+1)%2 := by omega
  rw [hh,Nat.add_mod,Nat.mul_mod (e-1), ht]
  rcases Nat.mod_two_eq_zero_or_one e with h|h <;>
    rcases Nat.mod_two_eq_zero_or_one L with h'|h' <;>
    rw [h,h'] <;> omega

theorem ordinary (j e k m a L R : ℕ) (hc : Nat.Coprime j e)
    (h : j*L = (j*k*m-1)+e*a) (hj : j>0) (he : e>0) (hk : k>0) (hm : m>0)
    (hR : (R+(k*e-Nat.gcd e (j*k*m-1)))%2=(k*(e-1)*(m-1))%2) :
    R%2=(k-1)%2 := by
  have hN := normalParity j e k m a L hc h hj hk hm
  have ht := towerParity e k m L hk hm he hN
  have hb := blockParity e k L he hk
  rw [←cycles j e k m a L hc h] at hR
  omega

#print axioms cycles
#print axioms gcdParity
#print axioms coprimeParity
#print axioms normalParity
#print axioms towerParity
#print axioms blockParity
#print axioms ordinary

end AxialSign
