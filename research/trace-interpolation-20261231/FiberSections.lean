import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Algebra.Group.Commute.Basic

namespace FiberSections

theorem sections (S L k : ℤ) (hL : 0 < L) (h : S ≤ L*k) :
    (S+L-1)/L ≤ k := by
  suffices (S+L-1)/L < k+1 by omega
  apply (Int.ediv_lt_iff_lt_mul hL).mpr
  nlinarith

theorem emptySupport (M t u v z : ℤ) (h : t+u+v ≤ M-1) (hz : 0≤z) :
    1+v ≤ M-t-u+z := by omega

theorem genusDifference (G g h D M s b B i p r eps : ℤ)
    (ht : 2*G-2=M*(2*D-1)-b+p)
    (ho : 2*g-2*h=2*D*i+r-(M-s)-(b-B))
    (he : r=p-2*eps) :
    2*(G-g+h-1)=2*D*(M-i)-s-B+2*eps := by
  nlinarith

theorem simpleCount (l N r u z : ℤ)
    (hd : 2*l-N=l-1-r) (hc : 2*N-2*l=u-z) :
    u=2+2*r+z := by omega

theorem nodeCredit (u n r z i R : ℤ) (hs : u=2+2*r+z)
    (hi : 0 ≤ i) (hz : 0 ≤ z) (hr : 0 ≤ r)
    (hc : (u+2*n)*i ≤ R) : 2*i+2*n*i ≤ R := by
  nlinarith [mul_nonneg hz hi, mul_nonneg hr hi]

theorem torusWord {G : Type*} [Group G] (a w : G) (h : Commute a w)
    (b c k : ℕ) : a^(b*k)*w^(c*k)=(a^b*w^c)^k := by
  rw [pow_mul, pow_mul, ((h.pow_left b).pow_right c).mul_pow]

theorem crossingCost (w b a k : ℤ) (hw : 0<w) (hb : 2≤b)
    (ha : 1≤a) (hk : 1≤k) : 2*w+1 ≤ (w*b+a)*k := by
  have hp : 2*w+1 ≤ w*b+a := by nlinarith
  nlinarith [mul_nonneg (show 0≤w*b+a by omega) (show 0≤k-1 by omega)]

theorem contactGap (m r n I : ℤ)
    (hi : I=r*(2*m-3)-(n-1)) (hl : I≥m+1) :
    n≤r*(2*m-3)-m := by nlinarith

#print axioms sections
#print axioms emptySupport
#print axioms genusDifference
#print axioms simpleCount
#print axioms nodeCredit
#print axioms torusWord
#print axioms crossingCost
#print axioms contactGap

end FiberSections
