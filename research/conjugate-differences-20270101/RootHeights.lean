import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace RootHeights

theorem pairCardinality (n x : ℤ) :
    n*(n-1)-(n-x)*(n-x-1)=x*(2*n-x-1) := by ring

theorem pairMonotone (n a b : ℤ) (hab : a≤b) (hb : b≤n) :
    a*(2*n-a-1)≤b*(2*n-b-1) := by
  rcases eq_or_lt_of_le hab with he|he
  · rw [he]
  have h : 0≤2*n-b-a-1 := by omega
  nlinarith [mul_nonneg (sub_nonneg.mpr hab) h]

theorem withinOrbit (e p : ℚ) (he : 1≤e) (hp : 1≤e*p) :
    e-1≤e*(e-1)*p := by
  linarith [mul_le_mul_of_nonneg_left hp (sub_nonneg.mpr he)]

theorem displaced (e a s d r : ℚ) (he : a<e) (hs : 1≤s)
    (hr : r≤1+s*a) (hd : 1+s*e<d) : e-(d-r)<a := by
  nlinarith

theorem cost (k E h d M : ℚ) (hk : 2<k) (he : 0<d)
    (hh : d<E-h) (hp : (k-2)*(E-h)≤(M-1)*d) :
    k-1<M := by
  nlinarith [mul_lt_mul_of_pos_left hh (show 0<k-2 by linarith)]

theorem peak (b k D M x y z delta d : ℚ)
    (hm : 1≤M) (hb : M≤b-D)
    (h : (k-2)*(x-y)≤(M-1)*d) (hd : d≤delta)
    (he : x=z+delta) (hn : 0≤delta) :
    (k-2)*(z-y)≤(b-D-k+1)*delta := by
  rw [he] at h
  linarith [mul_le_mul_of_nonneg_left hd (sub_nonneg.mpr hm),
    mul_le_mul_of_nonneg_right hb hn]

theorem layer (m k : ℚ) :
    4*(m-1)*(k-m)≤(k-1)^2 := by
  nlinarith [sq_nonneg (2*m-k-1)]

theorem average (k : ℚ) (hk : 6≤k) :
    15*(k-1)^2≤16*k*(k-2) := by nlinarith

theorem heightLower (k z x : ℚ) (hk : 6≤k) (hz : 0≤z)
    (h : 4*(k-2)*(k*z-x)≤(k-1)^2*z) :
    11*k*z≤15*x := by
  have h1 := mul_le_mul_of_nonneg_right (average k hk) hz
  apply le_of_mul_le_mul_left _ (show 0<4*(k-2) by linarith)
  linarith

theorem averagePairs (t z a : ℚ) (h0 : 1≤a) (ha : a≤t)
    (hv : t^2≤z) : a*(a-1)≤z-t := by
  nlinarith

theorem payPeak (k b D h e t : ℚ) (hk : 6≤k)
    (hb : b≤2*k) (hd : 0≤D) (ht : 0≤t) (hi : 1≤D*h)
    (h1 : (k-2)*(h-e)≤(b-D-k+1)*t) :
    4*(k-2)*(1-D*e)≤(k+1)^2*t := by
  have h2 : 4*D*(b-D-k+1)≤(k+1)^2 := by
    nlinarith [sq_nonneg (2*D-k-1)]
  linarith [mul_le_mul_of_nonneg_left h1 hd, mul_le_mul_of_nonneg_right h2 ht,
    mul_le_mul_of_nonneg_left hi (show 0≤k-2 by linarith)]

theorem positivePolynomial (k : ℚ) (hk : 6≤k) :
    225*(2*k-1)*(k+1)^2<4*(k-2)*(11*k)*(22*k-15) := by
  have hz := sub_nonneg.mpr hk
  linarith [sq_nonneg (k-6),mul_nonneg (sq_nonneg (k-6)) hz]

theorem payHigh (k u L : ℚ) (hk : 6≤k) (hu : 2≤u)
    (hl : 15*L=11*u*k) :
    (k+1)^2*(u*(2*k-1))<4*(k-2)*L*(L-1) := by
  have h0 : 0<k := by linarith
  have h1 : 22*k-15≤15*L-15 := by nlinarith
  have h2 := mul_le_mul_of_nonneg_left h1
    (show 0≤4*(k-2)*(11*k) by nlinarith)
  have h3 := mul_lt_mul_of_pos_left (lt_of_lt_of_le (positivePolynomial k hk) h2)
    (show 0<u by linarith)
  linarith [congrArg (fun z : ℚ => 4*(k-2)*z*(15*L-15)) hl]

theorem combine (d t r a b c : ℚ) (ht : 0<t) (hr : 0≤r)
    (hd : 1≤d+c*t) (ha : r*d≤a) (hb : r*c<b) :
    r<a+b*t := by
  linarith [mul_lt_mul_of_pos_right hb ht,mul_le_mul_of_nonneg_left hd hr]

theorem relaxed (X n u k b : ℚ) (hx : 2*X*u*k=u*b+b-k) (hn : n=u*b) :
    2*X*u*k-n=b-k := by linarith

#print axioms pairCardinality
#print axioms pairMonotone
#print axioms withinOrbit
#print axioms displaced
#print axioms cost
#print axioms peak
#print axioms layer
#print axioms average
#print axioms heightLower
#print axioms averagePairs
#print axioms payPeak
#print axioms positivePolynomial
#print axioms payHigh
#print axioms combine
#print axioms relaxed

end RootHeights
