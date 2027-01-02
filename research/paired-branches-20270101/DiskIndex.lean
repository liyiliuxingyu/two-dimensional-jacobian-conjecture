import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring


namespace DiskIndex

theorem firstRestriction (p q b k : ℤ) (hp : 1<p) (hq : 1<q)
    (hb : 1≤b ∧ b≤2) (hk : 1≤k)
    (h : k*(4*(p+q)-1)≤3*b*p) :
    b=2 ∧ k=1 ∧ 4*q-1≤2*p := by
  have h1 := mul_le_mul_of_nonneg_right hk (show 0≤4*(p+q)-1 by omega)
  have hb2 : b=2 := by
    by_contra hn
    have : b=1 := by omega
    rw [this] at h
    linarith
  rw [hb2] at h
  have hk1 : k=1 := by
    by_contra hn
    have ht := mul_le_mul_of_nonneg_right (show 2≤k by omega)
      (show 0≤4*(p+q)-1 by omega)
    linarith
  exact ⟨hb2,hk1,by linarith⟩

theorem fourCannotPersist (p q : ℤ) : 4*(p+q)-1 ≠ 6*p := by omega

theorem reducedCannotEnd (p q : ℤ) (hp : 1<p) (hq : 1<q)
    (h : 4*q-1≤2*p) (hd : p ∣ q-1) : False := by
  obtain ⟨t,ht⟩ := hd
  rcases le_or_gt t 0 with hn|hn
  · nlinarith
  · nlinarith [show 1≤t by omega]

theorem innerArithmetic (n l : ℤ) (hn : 8≤n ∧ n≤14)
    (hl : 4≤l) (hd : l%4≠0) (ht : l*(2*n-15)=2*(n-3)) :
    n=8 ∧ l=10 := by
  have h : n=8 ∨ n=9 ∨ n=10 ∨ n=11 ∨ n=12 ∨ n=13 ∨ n=14 := by omega
  rcases h with h|h|h|h|h|h|h <;> subst n <;> omega

theorem descendDet (r h a f : ℚ) :
    r*h*a - f - (r-1)/2 = (2*r*h*a-r+1-2*f)/2 := by ring

theorem determinant (k m rho : ℚ) :
    k*m*(k*m+1)*rho=k^2*m^2*rho+k*m*rho := by ring

theorem zeroOrbit (r d k e s rho eps : ℚ) (hs : 0<s)
    (he : e=r*s*(eps-rho)) :
    k*r*d*(rho-1)+k*d/s = -k*(e-1)*d/s + k*r*d*(eps-1) := by
  apply mul_right_cancel₀ hs.ne'
  rw [add_mul,add_mul,div_mul_cancel₀ _ hs.ne',div_mul_cancel₀ _ hs.ne',he]
  ring

theorem normalOrbit (u v L H T : ℚ) :
    u*(u+(u+v))*L-u*H+T =
    u*v*L+2*u^2*L-u*H+T := by ring

theorem quadraticDifference (k u v L H : ℚ) :
    let q : ℚ → ℚ := fun t => (t*(t+u+v)*L-t*H)/2
    q (k+u+v)-q (k+u)-q (k+v)+q k=u*v*L := by
  dsimp
  ring

theorem periodicDifference (x y z t a : ℚ) (hu : x-y=a) (hv : z-t=a) :
    x-y-z+t=0 := by linarith

theorem outerLower (i j u k r d : ℚ) (h : i≤j) (hk : k≤u) (hd : r<d) :
    u*i+(k-u)*j+r-d<k*i := by
  linarith [mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr h)]

theorem outerHigher (i j u v k r d : ℚ) (h : j<i) (hk : 0≤k)
    (hv : 0<v) (hd : (u+v)*(i-j)<d-r) :
    u*i+(k-u)*j+r-d<k*i := by
  linarith [mul_pos (show 0<v+k by linarith) (sub_pos.mpr h)]

theorem indexAgreement (u v m g H a L b d : ℚ)
    (hm : u*v*L=m) (hg : 2*g-2=u*H-m-a)
    (hd : d=u^2*L-b) :
    u*(u+(u+v))*L-u*H+a-2*b=2*d+2-2*g := by
  linarith

#print axioms firstRestriction
#print axioms fourCannotPersist
#print axioms reducedCannotEnd
#print axioms innerArithmetic
#print axioms descendDet
#print axioms determinant
#print axioms zeroOrbit
#print axioms normalOrbit
#print axioms quadraticDifference
#print axioms periodicDifference
#print axioms outerLower
#print axioms outerHigher
#print axioms indexAgreement

end DiskIndex
