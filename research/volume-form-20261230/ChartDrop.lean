import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace ChartDrop

theorem pairTest (m b n d R v s : ℤ)
    (balance : m*(d+1)=1+b*(n+1))
    (hit : s*(R*(1+d)+(n+1)*v)=R) :
    (n+1)*s*(b*R+m*v)=(m-s)*R := by
  linear_combination m*hit - s*R*balance

theorem largeTest (n m s h : ℤ)
    (hm : 0<m) (hn : m≤n) (hp : 0<s) (hh : 0≤h) (rel : (n+1)*h=m-s) :
    s=m := by
  by_cases z : h=0
  · subst h
    omega
  · have h1 : 1 ≤ h := by omega
    nlinarith

theorem smallTest (a s h : ℤ) (ha : 0<a) (hp : 0<s) (hh : 0≤h)
    (rel : (a+1)*h=2*a+1-s) : s=2*a+1 ∨ s=a := by
  have ht : h<2 := by nlinarith
  have split : h=0 ∨ h=1 := by omega
  rcases split with e | e <;> subst h <;> omega

theorem oppositeWeight (a k c : ℤ) :
    (2*a+1)*c≤k+(a+1)*c ∨ 2*k+c≤k+(a+1)*c := by
  by_cases h : a*c≤k
  · left; nlinarith
  · right; nlinarith

theorem ratioBelowTwo (n k c u h v : ℤ)
    (hc : 0<c) (hn : 0<n) (hu : 0<u) (hh : 0<h) (hv : 0≤v) :
    (2*k+c)*u+h < 2*((k+(n+1)*c)*u+h*(1+v)) := by
  have p := mul_pos (show 0<(2*n+1)*c by nlinarith) hu
  have q := mul_nonneg hh.le hv
  nlinarith

theorem zeroSlot (n k c u h v : ℤ) (hu : 0<u) (hh : 0<h)
    (hk : 0<k) (hc : 0<c) (hn : k≤n) (hv : 0≤v)
    (eq : (k-n*c)*u=h*v) : c=1 ∧ k=n ∧ v=0 := by
  have p := mul_nonneg hh.le hv
  have z : n*c≤k := by
    by_contra bad
    have h1 := mul_neg_of_neg_of_pos (show k-n*c<0 by omega) hu
    omega
  have c1 : c=1 := by nlinarith
  subst c
  have kn : k=n := by nlinarith
  subst n
  have hz : h*v=0 := by nlinarith
  exact ⟨rfl, rfl, (mul_eq_zero.mp hz).resolve_left (ne_of_gt hh)⟩

theorem residueChange (a l c : ℤ) :
    (2*a+1)*(-2-2*l+1)=1+(-2)*(a+(2*a+1)*l+1) ∧
    (2*a+1)*(a*c+1)=1+a*((2*a+1)*c+2) := by
  constructor <;> ring

theorem exceptional (a k r L d : ℤ) (rel : k*d=a*L) :
    a*((k+(a+1)*r)*d-(a*r-k)*L) - (a*r-k)*d*a =
    d*(2*a*k+k*k-a*(k-1)*r) := by
  linear_combination (a*r-k)*rel

theorem squareObstruction (k : ℤ) (hk : 2≤k) :
    5*k ≤ 2*(k-1)*(2*k+1) ∧ 3*k ≤ (k-1)*(2*k+2) := by
  constructor <;> nlinarith

theorem coefficientDrop (m n k : ℤ) (hm : 0<m) (hk : 1<k)
    (h : n=k*m) : m<n := by nlinarith

#print axioms pairTest
#print axioms largeTest
#print axioms smallTest
#print axioms oppositeWeight
#print axioms ratioBelowTwo
#print axioms zeroSlot
#print axioms residueChange
#print axioms exceptional
#print axioms squareObstruction
#print axioms coefficientDrop

end ChartDrop
