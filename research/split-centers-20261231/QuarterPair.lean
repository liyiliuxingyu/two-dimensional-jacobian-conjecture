import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace QuarterPair

theorem twoSteps (E M m n i B : ℤ) (h : 5 ≤ E) (hn : n < m)
    (hb : m*E-B-2 ≤ n*E-i*M) : i*M ≤ B+2-E := by
  have he := mul_le_mul_of_nonneg_right (show n+1 ≤ m by omega) (show 0 ≤ E by omega)
  linarith

theorem separate (E M L n r i j B : ℤ)
    (hE : 0 < E) (hM : 0 < M) (hi : 0 ≤ i)
    (hmax : j*M ≤ B+2-E) (hl : B+2 < L)
    (hmin : ∀ w : ℤ, 0 < w → E ∣ w → M ∣ w → L ≤ w)
    (he : n*E-i*M=r*E-j*M) (hij : i < j) : False := by
  have hd : (j-i)*M=(r-n)*E := by linear_combination he
  have hp : 0 < (j-i)*M := mul_pos (by omega) hM
  have hdE : E ∣ (j-i)*M := ⟨r-n, by rw [hd, mul_comm]⟩
  have hdM : M ∣ (j-i)*M := ⟨j-i, mul_comm _ _⟩
  have h := hmin _ hp hdE hdM
  have hu := mul_nonneg hi (le_of_lt hM)
  linarith

theorem adjacent (q : ℤ) (c : ℚ) (hc : c ≠ 0) :
    -((q:ℚ)+1)/(4*c) ≠ -(q:ℚ)/(4*c) := by
  intro he
  have h := (div_left_inj₀ (show 4*c ≠ 0 by positivity)).mp he
  linarith

theorem relation (E M g B x y i j : ℤ) (he : 5*B=20*(g*E)-M-3)
    (h0 : B=x*E+i*M) (h2 : B+2=y*E+j*M) :
    E ∣ (2+7*i+3*j)*M ∧ E ∣ 2-(j-i)*M := by
  constructor
  · exact ⟨40*g-7*x-3*y, by linear_combination 2*he - 7*h0 - 3*h2⟩
  · exact ⟨y-x, by linear_combination h2 - h0⟩

theorem cancel (E M i j r : ℤ) (ho : E%2=1)
    (hr : E ∣ r*M) (he : E ∣ 2-(j-i)*M) : E ∣ r := by
  obtain ⟨u,hu⟩ := hr
  obtain ⟨v,hv⟩ := he
  have hh : 2*r=E*(v*r+(j-i)*u) := by linear_combination r*hv + (j-i)*hu
  refine ⟨((E+1)/2)*(v*r+(j-i)*u)-r, ?_⟩
  have ha : 2*((E+1)/2)=E+1 := by omega
  linear_combination ((E+1)/2)*hh - r*ha

theorem small (E M g B x y i j : ℤ) (hE : 0 < E)
    (hg : 0 < g) (hm : 48*g ≤ M) (hx : 0 < x) (hy : 0 < y)
    (hi : 0 ≤ i) (hj : 0 ≤ j)
    (he : 5*B=20*(g*E)-M-3) (h0 : B=x*E+i*M) (h2 : B+2=y*E+j*M) :
    0 < 2+7*i+3*j ∧ 2+7*i+3*j < E := by
  have h : (2+7*i+3*j)*M < E*M := by
    have h1 := mul_pos hx hE
    have h2' := mul_pos hy hE
    have h3 := mul_le_mul_of_nonneg_left hm (le_of_lt hE)
    have h4 := mul_pos hg hE
    linarith
  exact ⟨by omega,lt_of_mul_lt_mul_right h (by omega)⟩

theorem impossible (E M g B x y i j : ℤ) (hE : 0 < E) (ho : E%2=1)
    (hg : 0 < g) (hm : 48*g ≤ M) (hx : 0 < x) (hy : 0 < y)
    (hi : 0 ≤ i) (hj : 0 ≤ j)
    (he : 5*B=20*(g*E)-M-3) (h0 : B=x*E+i*M) (h2 : B+2=y*E+j*M) : False := by
  obtain ⟨p,q⟩ := relation E M g B x y i j he h0 h2
  have hd := cancel E M i j _ ho p q
  obtain ⟨hp,hlt⟩ := small E M g B x y i j hE hg hm hx hy hi hj he h0 h2
  exact (not_le.mpr hlt) (Int.le_of_dvd hp hd)

#print axioms twoSteps
#print axioms separate
#print axioms adjacent
#print axioms relation
#print axioms cancel
#print axioms small
#print axioms impossible

end QuarterPair
