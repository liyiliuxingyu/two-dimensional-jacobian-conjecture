import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Nat.GCD.BigOperators
import Mathlib.Tactic.Ring

namespace AxisSplitting

theorem orbitArithmetic (s r g : ℕ) (hg : 0<g) (h : g ∣ s) :
    let d := s.gcd r
    let a := s/d
    let c := g.gcd a
    let j := g/c
    j ∣ d ∧ d/j=d.gcd (s/g) := by
  dsimp only
  set d := s.gcd r
  set a := s/d
  set c := g.gcd a
  set j := g/c
  set u := a/c
  have ha : d*a=s := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have hc : 0<c := Nat.gcd_pos_of_pos_left _ hg
  have h1 : c*j=g := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have h2 : c*u=a := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hj : 0<j := Nat.div_pos (Nat.le_of_dvd hg (Nat.gcd_dvd_left _ _)) hc
  have hup : j.Coprime u := Nat.coprime_div_gcd_div_gcd hc
  have hd : j ∣ d := by
    apply hup.dvd_of_dvd_mul_right
    apply (Nat.mul_dvd_mul_iff_left hc).mp
    rw [h1, ← mul_assoc, mul_comm c d, mul_assoc, h2, ha]
    exact h
  refine ⟨hd,?_⟩
  obtain ⟨l,hl⟩ := hd
  have ht : s = g*(u*l) := calc
    s = d*a := ha.symm
    _ = (c*j)*(u*l) := by rw [hl,←h2]; ring
    _ = _ := by rw [h1]
  rw [ht,Nat.mul_div_cancel_left _ hg,hl,Nat.mul_div_cancel_left _ hj,
      Nat.gcd_mul_right,hup.gcd_eq_one,one_mul]

theorem newFree (s r g e : ℕ) (hs : 0<s) (he : g.Coprime e) :
    (g.gcd (s/s.gcd r)).Coprime (r/s.gcd r*e) := by
  have h := Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_left r hs)
  exact (Nat.Coprime.of_dvd_left (Nat.gcd_dvd_right _ _) h).mul_right
    (Nat.Coprime.of_dvd_left (Nat.gcd_dvd_left _ _) he)

theorem conserved (s r g H e : ℕ) (hg : 0<g) (h : g ∣ s) :
    let d := s.gcd r
    let a := s/d
    let b := r/d
    let c := g.gcd a
    let j := g/c
    let l := d/j
    l*a*(j*H)=s*H ∧ l*(b*e)*(j*H)=r*e*H ∧ c*(j*H)=g*H := by
  dsimp only
  set d := s.gcd r
  set a := s/d
  set b := r/d
  set c := g.gcd a
  set j := g/c
  set l := d/j
  have hl : l*j=d := Nat.div_mul_cancel (orbitArithmetic s r g hg h).1
  have ha : d*a=s := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have hb : d*b=r := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hc : c*j=g := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  refine ⟨?_,?_,?_⟩
  · calc
      _ = l*j*a*H := by ring
      _ = _ := by rw [hl,ha]
  · calc
      _ = l*j*b*e*H := by ring
      _ = _ := by rw [hl,hb]
  · rw [← mul_assoc,hc]

theorem correction (g c b j w e : ℤ) (hg : g=c*j) :
    c*(b*j*w)-b*e=b*(g*w-e) := by rw [hg]; ring

#print axioms orbitArithmetic
#print axioms newFree
#print axioms conserved
#print axioms correction

end AxisSplitting
