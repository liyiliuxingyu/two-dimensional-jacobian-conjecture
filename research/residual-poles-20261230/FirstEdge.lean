import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace FirstEdge
open Polynomial

variable {K : Type*} [Field K]

theorem wronskian (F G u c m : K[X])
    (hf : X*derivative (derivative F)+(c+u*X)*derivative F=m*u*F)
    (hg : X*derivative (derivative G)+(c-u*X)*derivative G= -m*u*G)
    (hu : derivative u=0) :
    let W:=X*(derivative F*G-F*derivative G+u*F*G)
    X*derivative W+(c-1)*W=u*X*(2*m+c)*F*G := by
  dsimp only
  simp only [derivative_mul,map_add,map_sub,hu,derivative_X]
  linear_combination X*G*hf - X*F*hg

theorem coefficient (a : K) (W p q U J : K[X])
    (ha : a≠0)
    (he : X*derivative ((X-C a)^3*W)+J*((X-C a)^3*W)=
      X*U*((X-C a)*p)*((X-C a)*q)) :
    3*eval a W=eval a U*eval a p*eval a q := by
  have h1 : (X-C a)^2 * (X*(3*W+(X-C a)*derivative W)+J*(X-C a)*W)=
      (X-C a)^2*(X*U*p*q) := by
    rw [derivative_mul,derivative_pow] at he
    simp only [map_sub,derivative_X,derivative_C,Nat.cast_ofNat] at he
    norm_num at he
    rw [map_ofNat] at he
    linear_combination he
  have h2 := mul_left_cancel₀ (pow_ne_zero 2 (X_sub_C_ne_zero a)) h1
  have h3:=congrArg (eval a) h2
  simp at h3
  apply mul_left_cancel₀ ha
  linear_combination h3

theorem regularPart (a u c f g : K) (ha : 2*a≠0)
    (hf : 2*a*f= -(c+u*a)) (hg : 2*a*g= -(c-u*a)) : f-g= -u := by
  apply mul_left_cancel₀ ha
  linear_combination hf-hg

theorem force (a b u t : K) (ha : a≠0)
    (h : t*a*(-u)+b*a=0) : b=t*u := by
  apply mul_left_cancel₀ ha
  linear_combination h

theorem strict (P m k : ℤ) (hp : 0<P) (hm : m=3*P)
    (hk : k=0) (he : 4*P≤m+k) : False := by omega

theorem transfer (P r s b k y : ℤ) (ha : y+2*s*r=P*b)
    (ht : y=P*k+r) : P ∣ (2*s+1)*r := by
  exact ⟨b-k,by linear_combination ha-ht⟩

theorem small (P D k : ℤ) (hp : 5≤P) (hd : 0≤D)
    (hu : 4*D≤P-1) (hk : k=1 ∨ k=2) (h : P ∣ 2*D+k-1) :
    D=0 ∧ k=1 := by
  have h0 : 2*D+k-1=0 := by
    by_contra hh
    have := Int.le_of_dvd (show 0<2*D+k-1 by omega) h
    omega
  omega

theorem leading (u j t q y g d : K) (h0 : 2*u*j*t≠0)
    (h : 2*u*j*t = 12*g^2*y*d) (he : y=t)
    (hd : 6*d=q*u*j) : q*g^2=1 := by
  subst y
  apply mul_left_cancel₀ h0
  linear_combination -h-2*g^2*t*hd

theorem factorial (f t b : K) (hf : f*f= -1) (hb : b*t^2=f) :
    (-t^4)*b^2=1 := by
  linear_combination -hf-(b*t^2+f)*hb

theorem finalPower (t b : K) (n : ℕ) (h : t*b=1) (he : t^n=1) :
    b^n=1 := by
  have h1:=congrArg (fun x : K => x^n) h
  simpa [mul_pow,he] using h1

theorem noTrace (p L r z : ℤ) (h : L=2*r) (hl : 3-p≤L)
    (hu : L≤p-3) (hz : z=1 ∨ z= -1) (hc : p ∣ L-z) : False := by
  rcases lt_or_gt_of_ne (show L-z≠0 by omega) with ht|ht
  · have := Int.le_of_dvd (show 0< -(L-z) by omega) (dvd_neg.mpr hc)
    omega
  · have := Int.le_of_dvd ht hc
    omega

theorem firstDepth (i l : ℤ) (e : ℚ)
    (h : (i:ℚ)+e=l+e) : i=l := by
  exact_mod_cast add_right_cancel h

#print axioms wronskian
#print axioms coefficient
#print axioms regularPart
#print axioms force
#print axioms strict
#print axioms transfer
#print axioms small
#print axioms leading
#print axioms factorial
#print axioms finalPower
#print axioms noTrace
#print axioms firstDepth

end FirstEdge
