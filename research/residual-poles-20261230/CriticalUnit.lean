import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace CriticalUnit

theorem smallFactor (d q i j : ℤ) (hq : 0<q) (hd : q<d)
    (hj : 0<j) (he : d*j≤i*q) : j<i := by
  by_contra! h
  nlinarith

theorem multiplicity (t a q : ℤ) (he : q=a*t) :
    (t-1)*a=q-a ∧ 2*((t-1)*a)+(a-1)=2*q-a-1 := by
  constructor <;> nlinarith

theorem determinant (K d q e a : ℤ)
    (he : K*d-q*(K+e+2)= -(2*q-a-1)) :
    K*d=q*(K+e)+a+1 := by nlinarith

theorem divisibility (K d q e a t : ℤ)
    (he : K*d=q*(K+e)+a+1) (hd : t ∣ d) (hq : t ∣ q) : t ∣ a+1 := by
  have h : a+1=K*d-q*(K+e) := by linarith
  rw [h]
  obtain ⟨w,rfl⟩ := hd
  obtain ⟨u,rfl⟩ := hq
  exact ⟨K*w-u*(K+e),by ring⟩

theorem envelope (a q i j K : ℤ) (ha : a≤q) (hi : i≤q-2)
    (hx : K*j+i≤2*q-a-1) : K*j≤(q-a+1)*(q-1-i) := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (show 0≤q-2-i by omega)]

theorem drop (K e d q a : ℤ) (hk : 1≤K) (he : 1≤e)
    (hq : 0<q) (ha : 0<a) (hd : K*d=q*(K+e)+a+1) :
    q-a+1<K*d := by nlinarith

theorem strip (K M d q i j : ℤ) (hk : 0<K) (hq : 0<q)
    (hd : K*d=q*M+1) (h1 : 0≤q*i-d*j) (h2 : K*(q*i-d*j)≤q-j) :
    j≤q*(K*i-M*j) ∧ K*i-M*j≤1 := by
  have h : q*(K*i-M*j)=K*(q*i-d*j)+j := by
    linear_combination j*hd
  constructor
  · nlinarith
  · by_contra! hh
    have := mul_lt_mul_of_pos_left hh hq
    nlinarith

theorem line (K M d q i j : ℤ) (hk : 0<K) (hq : 0<q) (hj : 0<j)
    (hd : K*d=q*M+1) (h1 : 0≤q*i-d*j) (h2 : K*(q*i-d*j)≤q-j) :
    K*i-M*j=1 := by
  obtain ⟨ha,hb⟩ := strip K M d q i j hk hq hd h1 h2
  have : 0 < K*i-M*j := by
    by_contra! hh
    have := mul_nonpos_of_nonneg_of_nonpos hq.le hh
    omega
  omega

theorem primitive (K d q M : ℤ) (hd : K*d=q*M+1) :
    K*d-M*q=1 := by linarith

theorem lowerPower (K d q M p : ℤ) (hq : 1<q) (hk : 1<K)
    (hd : K*d=q*M+1) (hp : p*q≤d) : M-p*K>0 := by
  have h : p*K≤M := by
    by_contra! h
    have h0 : M+1≤p*K := by omega
    have h1 := mul_le_mul_of_nonneg_left h0 (show 0≤q by omega)
    have h2 := mul_le_mul_of_nonneg_right hp (show 0≤K by omega)
    nlinarith
  by_contra! hu
  have he : M=p*K := by omega
  have ha : K*(d-q*p)=1 := by
    linear_combination hd+q*he
  by_cases hs : d-q*p≤0
  · nlinarith
  · have := mul_le_mul_of_nonneg_left (show 1≤d-q*p by omega) (show 0≤K by omega)
    nlinarith

theorem upper (K e u a b c : ℤ) (hk : 0<K) (hu : 0<u)
    (ha : a≤1) (hb : 0≤b) (hc : c≤1)
    (he : e=K*a-u*b+c) : e≤K+1 := by nlinarith

theorem coverExponent (Sx Ty S T M K : ℤ) (hs : Sx= -K-1)
    (ht : Ty=M) (he : M=K+S+1) (hd : T=Sx+Ty) : T=S := by omega

theorem noCover (K e m R : ℤ) (hu : e≤K+1) (hk : K≤R)
    (hr : 0<R) (hm : 1≤m) (hl : 2≤e-m*R) : False := by nlinarith

#print axioms smallFactor
#print axioms multiplicity
#print axioms determinant
#print axioms divisibility
#print axioms envelope
#print axioms drop
#print axioms strip
#print axioms line
#print axioms primitive
#print axioms lowerPower
#print axioms upper
#print axioms coverExponent
#print axioms noCover

end CriticalUnit
