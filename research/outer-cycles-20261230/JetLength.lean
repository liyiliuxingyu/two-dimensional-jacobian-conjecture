import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace JetLength

theorem inversePair (j a b q : ℤ) (hj : 2 ≤ j)
    (ha : 0 ≤ a ∧ a < j) (hb : 0 ≤ b ∧ b < j) (hq : a+b=1+j*q) :
    (a+b=1 ∧ (a=0 ∨ b=0)) ∨ (a+b=j+1 ∧ a≠0 ∧ b≠0) := by
  have h1 : 0 ≤ q := by
    by_contra! h
    nlinarith
  have h2 : q ≤ 1 := by
    by_contra! h
    nlinarith
  rcases (show q=0 ∨ q=1 by omega) with h|h <;> rw [h] at hq <;> omega

theorem oppositeWeights (j a b q : ℤ) (hj : 1 ≤ j)
    (ha : 0 ≤ a ∧ a < j) (hb : 0 ≤ b ∧ b < j) (hq : a+b=j*q) :
    (a=0 ∧ b=0) ∨ (a+b=j ∧ a≠0 ∧ b≠0) := by
  have h1 : 0 ≤ q := by
    by_contra! h
    nlinarith
  have h2 : q ≤ 1 := by
    by_contra! h
    nlinarith
  rcases (show q=0 ∨ q=1 by omega) with h|h <;> rw [h] at hq <;> omega

theorem pairedCorrection (e n small large : ℤ)
    (hs : small=2*(n-1)) (hl : small+large=e-1) :
    large=e+1-2*n := by omega

theorem jetDet (e k m n : ℤ) :
    (k-1)+2*(n-1)*(k-1+k*m)+(e+1-2*n)*(k-1+k*m+1)
       = e*(k-1)+(e-1)*k*m+e+1-2*n := by ring

theorem trivialDet (e k m : ℤ) :
    e*(k-1)+(e-1)*(k*m-1)
       = e*(k-1)+(e-1)*k*m+e+1-2*e := by ring

theorem glue (k e n l r tau : ℤ)
    (h : e*(k-1)+(e-n)-l-r = -tau) :
    tau=l+r-e*k+n := by linarith

theorem totalGlue (j k e ell tau : ℤ)
    (h : tau=2*ell-j*(e*k)+e) :
    tau=2*ell-e*(j*k-1) := by rw [h]; ring

theorem ordinary (k e m d n l r tau A P D : ℤ)
    (ha : A=e*(k-1)+(e-1)*k*m+e+1-2*n)
    (ht : tau=l+r-e*k+n)
    (hp : P=k*(e-1)*(2*d+m-1))
    (hd : P=A+D+2*(tau-l)) :
    D=2*k*(e-1)*d+k-1-2*r := by
  linear_combination -hd -ha -2*ht +hp

theorem parity (k b l R delta : ℤ) (h : R+2*delta=2*b+k-1-2*l) :
    R%2=(k-1)%2 := by omega

theorem room (k b l R delta branches : ℤ) (h : R+2*delta=2*b+k-1-2*l)
    (hd : branches-1 ≤ delta) (hr : 0 ≤ R) :
    2*l+2*branches ≤ 2*b+k+1 := by omega

theorem tangentPair (a b I m r : ℤ) :
    I-a*b+(a-m)*b+(b-r)*a=I-m*r+(a-m)*(b-r) := by ring

theorem tangentDiagonal (a m d : ℤ) :
    2*d+a-1-a*(a-1)+2*(a-m)*(a-1)-(a-1)
      = 2*d-m*(m-1)+(a-m)*(a-m-1) := by ring

theorem cuspFamily (s : ℤ) :
    2*(3*s-1)-2*(2*s) = 2*s-2 := by ring

theorem cuspQuotient (s : ℤ) (ho : s%2=1) :
    2*(2*s)-3*s+(3*s+1)/2=(5*s+1)/2 ∧
    2*(2*s)-3*s+(3*s-1)/2=(5*s-1)/2 := by omega

#print axioms inversePair
#print axioms oppositeWeights
#print axioms pairedCorrection
#print axioms jetDet
#print axioms trivialDet
#print axioms glue
#print axioms totalGlue
#print axioms ordinary
#print axioms parity
#print axioms room
#print axioms tangentPair
#print axioms tangentDiagonal
#print axioms cuspFamily
#print axioms cuspQuotient

end JetLength
