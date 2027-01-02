import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace FirstSlope

theorem step (p u h i s v D : ℤ) :
    (p-s*(h+D))*u+h*(i+s*(u-1-v)) =
    p*u+h*i-s*(D*u+h*(1+v)) := by ring

theorem noJump (start step s : ℤ)
    (hs : 0 ≤ s) (h : 0 < start) (h' : start < step) :
    start - s*step ≠ 0 := by
  by_cases z : s=0
  · subst s
    omega
  · have hs1 : 1 ≤ s := by omega
    have hw := mul_le_mul_of_nonneg_right hs1 (show 0 ≤ step by omega)
    omega

theorem fourthInput (m N k c u h v : ℤ) (hk : 0<k) (hc : 0<c)
    (hu : 0<u) (hh : 0<h) (hv : 0≤v) (hn : m≤N) :
    m*c*u < (k+(N+1)*c)*u + h*(1+v) := by
  have h1 : m*c<k+(N+1)*c := by nlinarith
  have h2 := mul_lt_mul_of_pos_right h1 hu
  have h3 := mul_pos hh (show 0<1+v by omega)
  omega

theorem zeroLessTwice (N k c u h v : ℤ)
    (hk : 0<k) (hc : 0<c) (hu : 0<u) (hh : 0<h)
    (hv : 0≤v) (hn : 0<N) :
    (k+2*c)*u+2*h < 2*((k+(N+1)*c)*u+h*(1+v)) := by
  have p := mul_pos (show 0<k+2*N*c by nlinarith) hu
  have q := mul_nonneg hh.le hv
  nlinarith

theorem mustHitOne (s b d : ℤ)
    (hit : s*d=b) (hb : 0<b) (small : b<2*d) : s=1 := by
  have hd : 0<d := by omega
  by_cases z : s≤0
  · have h := mul_nonpos_of_nonpos_of_nonneg z hd.le
    omega
  by_cases w : 2≤s
  · have h := mul_le_mul_of_nonneg_right w hd.le
    omega
  omega

theorem zeroAxis (N k c u h v : ℤ)
    (hc : 0<c) (hu : 0<u) (hh : 0<h) (hv : 0≤v) (hn : 1<N)
    (hit : (k+2*c)*u+2*h=(k+(N+1)*c)*u+h*(1+v)) :
    v=0 ∧ h=(N-1)*c*u := by
  have p := mul_pos (mul_pos (show 0<N-1 by omega) hc) hu
  have id : (N-1)*c*u=h*(1-v) := by nlinarith
  have z : v=0 := by
    by_contra bad
    have w := mul_nonpos_of_nonneg_of_nonpos hh.le (show 1-v≤0 by omega)
    omega
  exact ⟨z, by rw [id, z]; ring⟩

theorem zeroBound (m N k c u s : ℤ)
    (hk : 0<k) (hc : 0<c) (hu : 0<u) (hn : 0<N) (hs : 1≤s)
    (hit : m*k*u=s*((k+(N+1)*c)*u+(N-1)*c*u)) :
    k+2*N*c≤m*k := by
  have p := mul_pos (show 0<k+2*N*c by nlinarith) hu
  have w := mul_le_mul_of_nonneg_right hs p.le
  have eq : m*k*u=s*((k+2*N*c)*u) := by rw [hit]; ring
  by_contra bad
  have ww := mul_lt_mul_of_pos_right (show m*k<k+2*N*c by omega) hu
  nlinarith

theorem noZeroPole (k c : ℤ) (hk : 2≤k) (hc : 0<c)
    (h : c*(k-1)<k) : c=1 := by
  by_contra bad
  have w := mul_le_mul_of_nonneg_right (show 2≤c by omega) (show 0≤k-1 by omega)
  omega

theorem withZeroPole (m N k c : ℤ) (hk : 0<k) (hc : 0<c)
    (hn : m<N) (hm : 1≤m)
    (w : k+2*N*c≤m*k) (h : (N-1)*c*k < N*k+2*N*c) : c=1 := by
  by_contra bad
  have p := mul_pos (show 0<N-1 by omega) hk
  have h1 := mul_le_mul_of_nonneg_left (show 2≤c by omega) p.le
  have h2 := mul_le_mul_of_nonneg_right (show m≤N-1 by omega) hk.le
  nlinarith

theorem slopeEdge (a k v : ℤ) (rel : a*k-(2*a+1)*v=1) :
    (2*a+1)*(k-2*v)=k+2 := by
  linear_combination 2*rel

theorem exponent (a e : ℤ) :
    (2*a+1)*e+1+2*a=(2*a+1)*(e+1) := by ring

#print axioms step
#print axioms noJump
#print axioms fourthInput
#print axioms zeroLessTwice
#print axioms mustHitOne
#print axioms zeroAxis
#print axioms zeroBound
#print axioms noZeroPole
#print axioms withZeroPole
#print axioms slopeEdge
#print axioms exponent

end FirstSlope
