import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Data.Int.Basic

namespace EvenFace

theorem oddEndpoints (i j lo hi : ℤ) (odd : j % 2 = 1)
    (order : lo ≤ hi) :
    j-2*i ≠ 0 ∧ j ≠ 0 ∧ lo-1 < hi+1 := by omega

theorem exponents (a K N t : ℤ) (h : N=(2*a+1)*K-2*a) :
    N-2*a*(K-1)=K ∧ N%2=K%2 ∧
    K*(a*(1+2*t)+t)-a*(1+2*t) = a*(K-1)+t*N := by
  subst N
  constructor
  · ring
  constructor
  · have j : (2*a+1)*K-2*a = K+2*(a*(K-1)) := by ring
    omega
  · ring

theorem highParity (a k u K : ℤ)
    (h : K=a*k+((2*a+1)*k-2)*u) (odd : K%2=1) :
    k%2=1 := by
  have e : K=k*(a+(2*a+1)*u)-2*u := by nlinarith
  by_contra! bad
  have ke : k=2*(k/2) := by omega
  have ke' : K=2*((k/2)*(a+(2*a+1)*u)-u) := by
    calc
      K = k*(a+(2*a+1)*u)-2*u := e
      _ = (2*(k/2))*(a+(2*a+1)*u)-2*u := by
        exact congrArg (fun z => z*(a+(2*a+1)*u)-2*u) ke
      _ = _ := by ring
  omega

theorem swapParity (k u v K : ℤ) (h : K=1+u+v*(k-1))
    (deg : v=3*u+1) (odd : K%2=1) : k%2=1 := by
  have e : K=k*v-2*u := by nlinarith
  by_contra! bad
  have ke : k=2*(k/2) := by omega
  have ke' : K=2*((k/2)*v-u) := by
    have : k*v=2*(k/2)*v := congrArg (fun z => z*v) ke
    nlinarith
  omega

theorem bigGap (a q k D T : ℤ) (form : D=q-1)
    (scale : T=2*a*q+D) (large : q ≥ 2)
    (ap : a ≥ 1) (kp : k ≥ 1) (either : a ≥ 2 ∨ k ≥ 2) :
    2*q>D+2 ∧ T>2*q ∧ k*T-2*q>D+2 := by
  have t : T ≥ 2*q+D := by nlinarith
  have tp : T>0 := by omega
  refine ⟨by omega, by omega, ?_⟩
  rcases either with hi | hk
  · have : T ≥ 4*q+D := by nlinarith
    have : k*T ≥ T := by nlinarith
    omega
  · have : k*T ≥ 2*T := by nlinarith
    omega

theorem strictRange (q T k : ℤ) (qp : 0 < q) (step : q < T) :
    (k-1)*T < k*T-q ∧ k*T-q < k*T := by constructor <;> nlinarith

theorem uniqueDrop (i j k T q : ℤ) (qp : 0 < q) (step : q < T)
    (kp : 1 ≤ k) (ip : 0 ≤ i) (jp : 1 ≤ j)
    (other : i ≠ 0 ∨ j ≠ 1) :
    k*T-q < i*T+j*(k*T-q) := by
  have t : 0 < T := by omega
  have gap : 0 < k*T-q := by nlinarith
  rcases other with first | second
  · have : i > 0 := by omega
    nlinarith
  · have : 2 ≤ j := by omega
    nlinarith

theorem noTie (i k T q : ℤ) (qp : 0 < q) (step : q < T) :
    i*T ≠ k*T-q := by
  have t : 0 < T := by omega
  by_cases e : i ≤ k-1
  · nlinarith
  · have : i ≥ k := by omega
    nlinarith

#print axioms oddEndpoints
#print axioms exponents
#print axioms highParity
#print axioms swapParity
#print axioms bigGap
#print axioms strictRange
#print axioms uniqueDrop
#print axioms noTie

end EvenFace
