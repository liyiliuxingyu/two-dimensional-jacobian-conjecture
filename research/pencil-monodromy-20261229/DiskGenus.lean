import Mathlib.Tactic.Linarith
namespace DiskGenus

theorem planar (b c d g : ℤ) (dp : 1≤d) (gp : 0≤g)
    (bd : c≤d*b) (rh : 2-c≤d*(2-2*g-b)) : g=0 := by
  by_contra! h
  have k : 1≤g := by omega
  nlinarith

theorem third (f u : ℤ) (fp : 3≤f) (up : 2≤u) :
    0 ≤ -2*(u+f-2)+f*(f-1)*(u-1) := by
  have hf : 0 ≤ f-3 := by omega
  have hfu : 0 ≤ (f+2)*(u-1)-2 := by nlinarith
  nlinarith [mul_nonneg hf hfu]

theorem second (u r : ℤ) (rp : 4≤r) :
    0 ≤ -2*((u+2)-1)+2*(u-1)+r := by omega

theorem small_axes (p q : ℤ) (qp : 2≤q) (pq : q<p)
    (small : p*(q-1)<3*q) (notBoth : ¬(p=4 ∧ q=2)) :
    (p=3 ∧ q=2) ∨ (p=5 ∧ q=2) ∨ (p=4 ∧ q=3) := by
  have qmax : q≤3 := by
    by_contra! h
    have qp' : 4≤q := by omega
    have pp' : 5≤p := by omega
    nlinarith
  have d : q=2 ∨ q=3 := by omega
  rcases d with h|h
  · subst q
    omega
  · subst q
    omega

theorem repeated_too_long (m J q h : ℤ) (qpos : 2≤q) (mp : 1≤m)
    (two : J*m+1=2*h) (small : h≤q ∨ h≤q*m-1) : J<2*q := by
  by_contra! bad
  rcases small with hh|hh
  · nlinarith
  · nlinarith

#print axioms planar
#print axioms third
#print axioms second
#print axioms small_axes
#print axioms repeated_too_long

end DiskGenus
