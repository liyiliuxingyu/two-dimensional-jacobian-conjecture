import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace SquaredProfile

theorem firstMoment (k l d s W : ℚ) (hk : 0<k) (hs : 0<s)
    (hd : s≤d) (hw : k^2*l^2≤s*(k*W-k*l)) :
    k*l^2≤d*(W-l) := by
  have h : k*l^2≤s*(W-l) := by
    apply le_of_mul_le_mul_left _ hk
    linarith
  have hn : 0≤W-l := nonneg_of_mul_nonneg_right
    ((show 0≤k*l^2 from mul_nonneg hk.le (sq_nonneg l)).trans h) hs
  exact le_trans h (mul_le_mul_of_nonneg_right hd hn)

theorem degree (l h k W : ℚ) (hk : 0≤k) (hl : h<l)
    (hw : k*l^2≤(l-h)*(W-l)) :
    (4*k+1)*h<W := by
  have ht := mul_nonneg hk (sq_nonneg (l-2*h))
  apply lt_of_mul_lt_mul_left _ (sub_pos.mpr hl).le
  linarith [sq_pos_of_pos (sub_pos.mpr hl)]

theorem integerGap (k d u : ℤ) (hu : 1≤u) :
    u*(4*u*k-2)*d≤u*(k+d)*(u*(k+d)-1) := by
  have hp : 0≤(k-d)*(u*(k-d)-1) := by
    rcases le_or_gt k d with h|h
    · exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by nlinarith)
    · have h' : 1≤k-d := by omega
      exact mul_nonneg (by omega) (by nlinarith)
  linarith [mul_nonneg (show 0≤u by omega) hp]

theorem cubicMinimum (l h : ℚ) (ha : 0<h) (hb : h<l) :
    27*h*(l-h)^2≤4*l^3 := by
  linarith [mul_nonneg (sq_nonneg (l-3*h)) (show 0≤4*l-3*h by linarith)]

theorem linearMinimum (l h : ℚ) : 4*h*(l-h)≤l^2 := by
  nlinarith [sq_nonneg (l-2*h)]

theorem orbitConstraint (b k d M L h z t : ℚ)
    (hz : z*(L-h)=L) (hl : h<L) (ht : 0≤t) (ht' : t≤L-h)
    (hm : M≤b-d) (hm' : 1≤M) (h1 : k*L≤(M-1)*t) :
    d≤b-1-k*z := by
  apply le_of_mul_le_mul_right _ (sub_pos.mpr hl)
  linarith [congrArg (fun x : ℚ => k*x) hz, mul_le_mul_of_nonneg_right hm ht,
    mul_le_mul_of_nonneg_left ht' (show 0≤b-d-1 by linarith)]

theorem multiplyWorst (x b u D : ℚ) (hu : 2≤u) (hx : x≤b-1)
    (hb : 1≤b) (hd : 1≤D) :
    2*((b-1)*D-x)≤u*((b-1)*D-x) := by
  apply mul_le_mul_of_nonneg_right hu
  nlinarith

theorem increaseX (x y : ℚ) (hx : 1≤x) (hy : x≤y) :
    2*x^2-x≤2*y^2-y := by
  nlinarith

theorem leading (t : ℚ) (ht : 0≤t) :
    0<2*t^3+9*t^2-8*t+2 := by
  linarith [sq_nonneg (9*t-4),mul_nonneg ht (sq_nonneg t)]

theorem middle (t : ℚ) (ht : 0≤t) :
    0<16*t^3+77*t^2-74*t+19 := by
  linarith [sq_nonneg (77*t-37),mul_nonneg ht (sq_nonneg t)]

theorem bottom (t : ℚ) (ht : 0≤t) :
    0<32*t^3+164*t^2-172*t+45 := by
  linarith [sq_nonneg (164*t-74),
    mul_nonneg (sq_nonneg (2*t-1)) (show 0≤t+1 by linarith)]

theorem tripleBound (k z : ℚ) (hk : 4≤k) (hz : 1≤z) :
    (z-1)*(2*(2*k+1)^2-(2*k+1)+(3*k+2)*(3*k+2-k*z))
      < z*(1+k*z)*(1+2*k*z) := by
  have ht := sub_nonneg.mpr hz
  have a := mul_nonneg (sq_nonneg (k-4)) (leading (z-1) ht).le
  have b := mul_nonneg (sub_nonneg.mpr hk) (middle (z-1) ht).le
  linarith [bottom (z-1) ht]

theorem combinedLoss (x u k b : ℚ) (hx : x=b-k-2) :
    u*x*(u*x-1)+u*(b-1)*x=u^2*x^2+u*(x^2+k*x) := by
  rw [hx]
  ring

#print axioms firstMoment
#print axioms degree
#print axioms integerGap
#print axioms cubicMinimum
#print axioms linearMinimum
#print axioms orbitConstraint
#print axioms multiplyWorst
#print axioms increaseX
#print axioms leading
#print axioms middle
#print axioms bottom
#print axioms tripleBound
#print axioms combinedLoss

end SquaredProfile
