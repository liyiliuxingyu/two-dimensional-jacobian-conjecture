import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace HeightCount

theorem logPair (l a b : ℝ) :
    l*a*b = l-l*((1-a)+(1-b))+l*(1-a)*(1-b) := by ring

theorem orderBound (l a b q : ℝ) (hl : 0 ≤ l) (ha : 0 ≤ a)
    (hb : 0 ≤ b) (ha1 : a ≤ 1) (hb1 : b ≤ 1)
    (hq : l*min a b ≤ q) : l*a*b ≤ q := by
  apply le_trans _ hq
  rcases le_total a b with h | h
  · rw [min_eq_left h]
    exact mul_le_of_le_one_right (mul_nonneg hl ha) hb1
  · rw [min_eq_right h, mul_assoc]
    exact mul_le_mul_of_nonneg_left (mul_le_of_le_one_left hb ha1) hl

theorem offDiagonal (D u v X Y V Q T W : ℝ)
    (h0 : X+Y=u+v) (h : D+T+Q-X=Y+W-V) :
    W=D-u-v+T+V+Q := by linarith

theorem diagonal (a m : ℤ) :
    (a-1)*(2*m-a)=m*(m-1)-(a-m)*(a-m-1) := by ring

theorem self (n K : ℤ) :
    n*(n-1)-2*(n-1)*(n-1-K)=(n-1)*(2*K-n+2) := by ring

theorem cross (n k N K : ℤ) :
    n*N-N*(n-1-k)-n*(N-1-K)=N*(k+1)+n*(K+1)-n*N := by ring

theorem union (n k s m l r : ℤ) :
    (n-1)*(2*k+2*s-n)+(m-1)*(2*l+2*r-m)
        +2*(m*(k+s)+n*(l+r)-n*m)
      =(n+m-1)*(2*(k+l)+2*(s+r)-(n+m)) := by ring

theorem primary (q : ℤ) :
    (8*q+4-1)*(2*(6*q)-(8*q+4)+2)=32*q^2-4*q-6 := by ring

theorem second (j z K : ℤ) (hk : 2*K=9*j+12*z-4) :
    (8*(j+z)-1)*(2*K-8*(j+z)+2)=(8*(j+z)-1)*(j+4*z-2) := by
  rw [hk]
  ring

theorem fourColumns (a z : ℝ) :
    (a+2*z)+(a-1/2)+(a+z-1/4)+(a+z-3/4)-10=4*a+4*z-23/2 := by ring

theorem excess (a z D : ℝ) (h : D-5/2-5 ≤ 4*a+4*z-23/2) :
    D ≤ 4*a+4*z-4 := by linarith

theorem cluster (r a b R d : ℝ) (hr : 1 ≤ r) (ha : 0 ≤ a)
    (hl : a ≤ 3*r) (hb : 0 ≤ b) (hu : r ≤ R) (hf : 2*r+a+b ≤ d) :
    (r+a+b)*(r+a+b-1) ≤ 16*(r*(r-1))+4*a+(d+3*R-1)*b := by
  have ha1 := mul_nonneg ha (sub_nonneg.mpr hl)
  have ha2 := mul_nonneg (sub_nonneg.mpr hl) (sub_nonneg.mpr hr)
  have ha3 := mul_nonneg (show 0 ≤ d+3*R-(2*r+2*a+b) by linarith) hb
  linarith

open Finset
variable {ι : Type*}

theorem total (S : Finset ι) (r a b : ι → ℝ) (R H K B d : ℝ)
    (hr : ∀ i ∈ S, 1 ≤ r i) (ha : ∀ i ∈ S, 0 ≤ a i)
    (hb : ∀ i ∈ S, 0 ≤ b i) (hl : ∀ i ∈ S, a i ≤ 3*r i)
    (hu : ∀ i ∈ S, r i ≤ R)
    (hf : ∀ i ∈ S, 2*r i+a i+b i ≤ d)
    (he : ∑ i ∈ S, r i*(r i-1)=2*H) (hd : ∑ i ∈ S, b i = B)
    (hk : ∑ i ∈ S, a i = K-B) :
    ∑ i ∈ S, (r i+a i+b i)*(r i+a i+b i-1)
      ≤ 32*H+4*K+(d+3*R-5)*B := by
  have h := sum_le_sum (s:=S) fun i hi =>
    cluster (r i) (a i) (b i) R d (hr i hi) (ha i hi) (hl i hi) (hb i hi)
      (hu i hi) (hf i hi)
  simp only [sum_add_distrib,←mul_sum,he,hd,hk] at h
  linarith

theorem oneBound (q B R H Z : ℝ) (hq : 0 ≤ q) (hb : B ≤ 4*q)
    (hr : 1 ≤ R) (hz : 0 ≤ Z) (he : 2*H=Z*(Z+1)) (hR : R*(R-1) ≤ 2*H)
    (h : 32*q^2-4*q-6 ≤ 32*H+4*(6*q)+(6*q+3+3*R-5)*B) :
    41*q^2-104*q-8 ≤ (8*Z+4+3*q)^2 := by
  have hl : R ≤ Z+1 := by
    by_contra! hc
    have hRpos : 0 < R := lt_of_lt_of_le zero_lt_one hr
    linarith [mul_pos (sub_pos.mpr hc) (show 0 < R+Z by linarith)]
  have ha := mul_le_mul_of_nonneg_left hb (show 0 ≤ 6*q+3+3*R-5 by linarith)
  have hy := mul_le_mul_of_nonneg_left hl hq
  linarith

theorem evenDifference (j z : ℝ) :
    8*(j+z)*(j+4*z)-(8*j+4*z)^2=8*(2*z^2-3*j*z-7*j^2) := by ring

theorem secondSquare (H Z R T K U : ℝ)
    (hu : 0 ≤ U) (hz : 0 ≤ Z) (he : 2*H=Z*(Z+1))
    (hR : R*(R-1) ≤ 2*H) (bound : T ≤ 32*H+4*K+(8*R-5)*U+U^2) :
    T-4*K+U+4 ≤ (4*Z+2+U)^2 := by
  have hl : R ≤ Z+1 := by
    by_contra! hc
    linarith [mul_pos (sub_pos.mpr hc) (show 0 < R+Z by linarith)]
  linarith [mul_le_mul_of_nonneg_right hl hu]

theorem smallRatio (x : ℝ) (h0 : 0 ≤ x) (h1 : 3*x ≤ 1) :
    16/9 ≤ 8*(2-3*x-7*x^2) := by
  linarith [mul_nonneg (show 0 ≤ 1-3*x by linarith)
    (show 0 ≤ 7*x+16/3 by linarith)]

#print axioms logPair
#print axioms orderBound
#print axioms offDiagonal
#print axioms diagonal
#print axioms self
#print axioms cross
#print axioms union
#print axioms primary
#print axioms second
#print axioms fourColumns
#print axioms excess
#print axioms cluster
#print axioms total
#print axioms oneBound
#print axioms evenDifference
#print axioms secondSquare
#print axioms smallRatio

end HeightCount
