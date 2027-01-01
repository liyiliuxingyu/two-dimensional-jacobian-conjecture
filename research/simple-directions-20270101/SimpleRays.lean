import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace SimpleRays

theorem signedJacobian (n d p h f g : ℚ)
    (h1 : n*f=p) (h2 : g=d*h*f) :
    n*(f+g)=p+d*h*p := by rw [h2];linear_combination (1+d*h)*h1

theorem cutoff (w b j p c : ℚ)
    (hw : 0<w) (hb : 0<b) (hc : c≤0) (hj : 1-p*b<j) :
    b*(c-p*w)<w*j := by
  linarith [mul_lt_mul_of_pos_left hj hw, mul_nonpos_of_nonneg_of_nonpos hb.le hc]

theorem tight (b t w j : ℚ) (h : b*t ≤ w*j) (k : w*j ≤ b*t) :
    b*t=w*j := le_antisymm h k

theorem gcdStep (b a c m : ℕ) (ha : b ∣ a*m) (hc : b ∣ c*m) :
    b ∣ Nat.gcd a c * m := by
  rw [Nat.mul_comm,← Nat.gcd_mul_left, Nat.mul_comm m a, Nat.mul_comm m c]
  exact Nat.dvd_gcd ha hc

theorem factorOut (b h t m : ℕ) (hb : b=h*t) (hh : 0<h)
    (hd : b ∣ h*m) : t ∣ m := by
  obtain ⟨q,hq⟩ := hd
  rw [hb, mul_assoc] at hq
  exact ⟨q,Nat.eq_of_mul_eq_mul_left hh hq⟩

theorem orbit (e t h : ℕ) (ht : 0<t)
    (hb : t+e*t≤h*t) : e+1≤h := by
  by_contra! hn
  have hm := Nat.mul_le_mul_right t (show h≤e by omega)
  omega

theorem lowRatio (b a r : ℚ) (h : a<b) : b*(r-1)<b*r-a := by linarith

theorem weightCode (n i j b c : ℕ) (hi : i<n) (hj : j<n)
    (he : i+n*b=j+n*c) : i=j ∧ b=c := by
  have ht := congrArg (fun k => k%n) he
  rw [Nat.add_mul_mod_self_left, Nat.add_mul_mod_self_left,
    Nat.mod_eq_of_lt hi, Nat.mod_eq_of_lt hj] at ht
  rw [ht] at he
  exact ⟨ht,Nat.eq_of_mul_eq_mul_left (by omega) (Nat.add_left_cancel he)⟩

theorem errorProduct (j b h : ℤ) :
    j-b+(h-j)=h-b ∧ j+(h-j-b)=h-b := by constructor <;> ring

theorem sufficient (b e j l : ℚ) (hl : 0<l) (he : e*l≥b-e) (hj : e≤j) :
    -j*l ≤ j-b := by nlinarith

theorem degreeCut (i n b : ℕ) (hb : 1≤b) (h : i+n*b<n) : False := by
  have hm := Nat.mul_le_mul_left n hb
  omega

theorem simultaneous (n d k : ℤ)
    (hp : n≤k) (hq : n≤n+d-2-k) : n+2≤d := by linarith

theorem equalityCase (n k : ℤ)
    (hp : n≤k) (hq : n≤2*n-k) : k=n := by linarith

#print axioms signedJacobian
#print axioms cutoff
#print axioms tight
#print axioms gcdStep
#print axioms factorOut
#print axioms orbit
#print axioms lowRatio
#print axioms weightCode
#print axioms errorProduct
#print axioms sufficient
#print axioms degreeCut
#print axioms simultaneous
#print axioms equalityCase

end SimpleRays
