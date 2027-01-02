import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace ThirdRow

theorem forceDvd (D e l m a : ℕ)
    (hc : Nat.Coprime D e) (h : D*a + D*m = e*l) : D ∣ l := by
  apply hc.dvd_of_dvd_mul_left
  rw [←h]
  exact ⟨a+m,by ring⟩

theorem prohibit (D e l m n : ℤ)
    (h : D*m*n=e*(2*D-l)) : D ∣ e*l := by
  exact ⟨2*e-m*n,by linarith⟩

theorem solveWeight (e D s a l : ℚ)
    (hd : D=e+2) (h1 : a=e-D*l) (h2 : s*a=2*e-l) :
    (D*s-1)*a=e*(2*e+3) := by
  linear_combination D*h2 - h1 + (2*e)*hd

theorem noTwo (m e : ℤ)
    (h : 2*e*(m+2)=2*((e+2)*m+1)) : False := by
  have he : 2*m+1=2*e := by linarith
  omega

theorem moment (x a b : ℚ) :
    2*(x^2-a*x+(a^2-b)/2)=(x-a)^2+(x^2-b) := by ring

theorem distance (x a s c : ℚ) :
    (x^2+a*x+c) - (s^2+a*s+c)=(x-s)*(x+s+a) := by ring

theorem squeeze (k e i j b d : ℤ)
    (hi : 0≤i) (hj : 0≤j) (hb : 1≤b) (hd : 1≤d) (he : 0<e)
    (h1 : i+e*b=k) (h2 : j+e*d=2*e-k) :
    k=e := by nlinarith

theorem exponentIdentity (e u h : ℤ) (h0 : (e+2)*h=e*u-1) :
    e*u-(e+2)*h=1 := by linarith

theorem atLeastHalf (e r u h : ℚ)
    (he : 3≤e) (hr : 0≤r)
    (hu : 2*u=e+1+2*(e+2)*r) (hh : 2*h=e-1+2*e*r) : u≤2*h := by
  linarith [mul_nonneg (sub_nonneg.mpr he) hr]

theorem negative (i b e t c : ℚ) (hi : 0≤i) (hb : 0≤b)
    (he : 0<e) (hc : 1<c) (ht : 1≤2*t)
    (h : i+c*b+2*e*t≤e) : i=0 ∧ b=0 := by
  have hu : e ≤ 2*e*t := by nlinarith
  constructor <;> nlinarith

theorem one (i b c : ℚ) (hi : 0≤i) (hc : 1<c)
    (hb : 1≤b) (h : i+c*b≤c) : i=0 ∧ b=1 := by
  constructor <;> nlinarith

theorem determinant (a f g t x y e s : ℚ) :
    (a+f*x)*(t+e*s*(1+g*y))-e*s*(1+f*y)*(a+g*x)
      =(a+f*x)*t+e*s*(g-f)*(a*y-x) := by ring

theorem quadraticRemainder (a f g d x e s h : ℚ) (h0 : s*d= -h) :
    (a+f*(a*s+x))*d+e*s*(g-f)*(a*d-x)
    =(a+f*x)*d-a*h*(f+e*(g-f))-e*s*(g-f)*x := by
  linear_combination (a*(f+e*(g-f)))*h0

theorem impossible (e c f : ℚ) (he : 3≤e)
    (h1 : e+c*((e+1)*f)=0) (h2 : c*f+e*c*(e-1)*f=0) : False := by
  have hh : 0<1+e*(e-1) := by nlinarith
  have heq : c*f*(1+e*(e-1))=0 := by linarith
  have h := (mul_eq_zero.mp heq).resolve_right hh.ne'
  linarith [congrArg (fun x : ℚ => e*x) h]


theorem oddWidth (e D l j : ℤ) (he : e=2*j+1) (hd : D=e+2)
    (h : D ∣ e*l) : D ∣ l := by
  obtain ⟨b,hb⟩ := h
  refine ⟨(j+1)*b-j*l, ?_⟩
  rw [hd,he] at hb ⊢
  linear_combination (j+1)*hb

theorem cubicLimit (f g : ℚ)
    (h : 3+4*f=0) (hg : g=3+7*f) : g= -9/4 := by linarith

theorem boundedDegree (e i r : ℕ)
    (he : 3≤e) (h : i+e*r≤2) : r=0 ∧ i≤2 := by
  have h0 : r=0 := by
    by_contra! hn
    have h1 : 1 ≤ r := by omega
    nlinarith
  constructor
  · exact h0
  · omega

theorem tied (e m : ℤ) (he : 3 ≤ e) (hm : 3 ≤ m)
    (h : 2*e*(m+2)=3*((e+2)*m+1)) : e=21 ∧ m=3 := by
  have h0 : m<4 := by
    by_contra! hn
    nlinarith
  have h1 : m=3 := by omega
  rw [h1] at h
  constructor <;> omega

theorem tiedP (i b r : ℤ) (hi : 0≤i) (hb : 0≤b) (hr : r<0)
    (h : i+3*b-18*r≤27) :
    r= -1 ∧ i+3*b≤9 := by omega

theorem tiedR (i b r : ℤ) (hi : 0≤i) (hb : 0≤b)
    (h : i+3*b-18*r≤15) (ht : i+21*r≤2*b-1) :
    0≤r ∧ 1≤b ∧ (b=1 → r=0 ∧ i≤1) := by omega

theorem tiedRemainder (s a ap c cp f fp : ℚ)
    (h : s*(s+a)= -c) :
    s*((fp*(s+a)+f*ap)*(2*s+a)-f*(s*ap+cp))
    = -(2*c*fp+cp*f)*s-c*(a*fp+ap*f) := by
  linear_combination (fp*(2*s+a)+ap*f)*h

theorem tiedDegree (i b : ℤ) (h : i+3*b≤9) :
    1+3+21+i+3*(b-1)-1<41 := by omega

#print axioms forceDvd
#print axioms prohibit
#print axioms solveWeight
#print axioms noTwo
#print axioms moment
#print axioms distance
#print axioms squeeze
#print axioms exponentIdentity
#print axioms atLeastHalf
#print axioms negative
#print axioms one
#print axioms determinant
#print axioms quadraticRemainder
#print axioms impossible
#print axioms oddWidth
#print axioms cubicLimit
#print axioms boundedDegree
#print axioms tied
#print axioms tiedP
#print axioms tiedR
#print axioms tiedRemainder
#print axioms tiedDegree

end ThirdRow
