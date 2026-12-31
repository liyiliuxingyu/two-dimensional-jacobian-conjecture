import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace OrderDigits

theorem truncation (B M E g I : ℤ) (h : 5*B=20*g*E-M-3)
    (hb : I*M ≤ B+2-E) (hm : 48*g ≤ M)
    (hg : 0 < g) (he : 0 < E) (hi : 0 ≤ I) :
    12*I < E := by
  have h1 := mul_le_mul_of_nonneg_left hm hi
  by_contra! hc
  have h2 := mul_le_mul_of_nonneg_left hc (le_of_lt hg)
  linarith

theorem shortDigit (E h d I j : ℤ) (hd : 0 < d) (he : E=d*h)
    (hi : 12*I < E) (hj : j*d ≤ I) : 12*j < h := by
  apply lt_of_mul_lt_mul_right _ (le_of_lt hd)
  rw [mul_comm h d]
  linarith

theorem digitsDifferent (h L u v j k : ℤ) (hh : 1 < h)
    (hc : u*L+v*h=1) (hj : 0 ≤ j) (hk : 0 ≤ k)
    (hl : 12*j < h) (hr : 12*k < h)
    (hw : h ∣ (j-k)*L) : j=k := by
  rcases hw with ⟨w, hw⟩
  have hd : h ∣ j-k := by
    refine ⟨u*w+v*(j-k), ?_⟩
    linear_combination u*hw - (j-k)*hc
  by_cases h1 : k < j
  · have h2 := Int.le_of_dvd (by omega : 0 < j-k) hd
    omega
  by_cases h3 : j < k
  · have h4 : h ∣ k-j := by
      obtain ⟨m, hm⟩ := hd
      exact ⟨-m, by rw [mul_neg]; omega⟩
    have h5 := Int.le_of_dvd (by omega : 0 < k-j) h4
    omega
  omega

theorem twoResidues (h L u v j k B : ℤ) (hh : 1 < h)
    (ho : h%2=1) (hc : u*(4*L)+v*h=1)
    (hj : 0 ≤ j) (hk : 0 ≤ k)
    (hl : 12*j < h) (hr : 12*k < h)
    (hx : h ∣ B-4*j*L) (hy : h ∣ B+2-4*k*L)
    (hb : h ∣ 10*B+6) : False := by
  rcases hx with ⟨x, hx⟩
  rcases hy with ⟨y, hy⟩
  rcases hb with ⟨z, hb⟩
  have ht : 4*L*(7*j+3*k)=h*(z-7*x-3*y) := by
    linear_combination hb - 7*hx - 3*hy
  have hd : h ∣ 7*j+3*k := by
    refine ⟨u*(z-7*x-3*y)+v*(7*j+3*k), ?_⟩
    linear_combination u*ht - (7*j+3*k)*hc
  by_cases hp : 0 < 7*j+3*k
  · have he := Int.le_of_dvd hp hd
    omega
  have hj' : j=0 := by omega
  have hk' : k=0 := by omega
  have hd' : h ∣ 2 := by
    refine ⟨y-x, ?_⟩
    rw [hj'] at hx
    rw [hk'] at hy
    linear_combination hy-hx
  have hu := Int.le_of_dvd (by decide : (0:ℤ) < 2) hd'
  omega

theorem interpolationGap (s t d₁ d₂ L i : ℤ) (he : d₁=d₂)
    (hv : s=d₁) (hl : i < L) :
    t+s-d₁ < t+(s-i+L)-d₂ ∧ t+s-d₁=t := by
  omega

#print axioms truncation
#print axioms shortDigit
#print axioms digitsDifferent
#print axioms twoResidues
#print axioms interpolationGap

end OrderDigits
