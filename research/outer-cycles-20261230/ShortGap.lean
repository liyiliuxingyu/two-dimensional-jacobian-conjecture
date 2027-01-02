import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace ShortGap

theorem wide (j z s n L : ℤ) (hj : 2 ≤ j)
    (h1 : j ≤ z) (h2 : z < 2*j-1) (hs : s=j+z)
    (hn : n=4*z+2-j) (hL : L=3*z+1) :
    s<L ∧ L<2*s ∧ 3*s<2*L ∧ L<n ∧ n<L+s ∧
    4*s-L<L+s ∧ n+s<2*L := by omega

theorem twoRows (s n L i : ℤ) (hs : s<L) (hw : 3*s<2*L)
    (hn : n<L+s) (hi : L ≤ i ∧ i<2*s) :
    4*s-L<i+s ∧ n<i+s ∧ 2*s<i+s ∧ i+s<3*s ∧ i+s<2*L := by omega

theorem upperEdge (j s n : ℤ) (hj : 4 ≤ j) (hs : s=2*j-1)
    (hn : n=3*j-2) :
    2*n=3*s-1 ∧ 4*s-n=n+s+1 ∧ n+2<2*s ∧
    2*s+1<n+s ∧ n+s+1<2*n ∧ 3*s+1<n+2*s ∧
    2*s+n<4*s-2 ∧ s<n := by omega

theorem shortEdge (s n m : ℤ) (hs : 2*n=3*s-1)
    (hl : n ≤ m) (hb : n+s ≤ 4*s-m) :
    m=n ∨ m=n+1 := by omega

theorem lastRange (s n i : ℤ) (hs : 2*n=3*s-1)
    (h : n≤i ∧ i≤2*s-2) : i+s<2*n := by omega

theorem onset (j z s theta : ℤ) (hj : 4 ≤ j) (hz : j-1 ≤ z)
    (hs : s=j+z) (ht : 2*theta=5*j-2) :
    s-1≤2*z ∧ 0<theta ∧ theta<2*s ∧
    2*s<3*(2*s-theta) ∧ 2<2*s-theta ∧
    4-5*j+8*z>0 ∧ 15-20*s< -4*z := by omega

theorem fourException (j z s d l : ℤ)
    (hj : 6 ≤ j) (hz : z=j-1) (hs : s=j+z) (hd : 4*d=5*j-2)
    (hl : 2*l=s-d) :
    2*s-4*z-1=1 ∧ 4*l-4*z-1< -1 ∧ 3-18*s< -1 ∧ -4*z-1< -1 := by omega

theorem smallEight (j z s d L ep : ℤ)
    (hj : 6 ≤ j) (h1 : j-1 ≤ z) (h2 : z<2*j-1) (hs : s=j+z)
    (hd : 4*d=5*j-2) (hL : L=s-4*z-1) (he : 0≤ep ∧ ep≤2) :
    L<0 ∧ -2*s<L-ep ∧ -4*z-1<L-ep ∧ L-d<L-ep ∧ 3-19*s<L-ep := by omega

theorem normRange (j z s mu : ℤ) (hj : 4 ≤ j) (hz : z < 2*j-1)
    (hs : s=j+z) (hm : mu=5*j-2) :
    s<mu ∧ 2*s-mu<s := by omega

variable {K : Type*} [Field K]

theorem separate (a b u v : K) (hn : a ≠ b)
    (h : u+v=0) (h2 : b*u+a*v=0) : u=0 ∧ v=0 := by
  have hu : (a-b)*u=0 := by linear_combination a*h-h2
  have he := (mul_eq_zero.mp hu).resolve_left (sub_ne_zero.mpr hn)
  rw [he, zero_add] at h
  exact ⟨he,h⟩

theorem unequal (a b u v : K) (hc : a+b≠0) (hp : u+v≠0)
    (h : b*u+a*v=0) : a≠b := by
  intro hab
  subst b
  have ha : a ≠ 0 := fun h0 => hc (by rw [h0,zero_add])
  exact mul_ne_zero ha hp (by rw [mul_add,h])

theorem negativeSquare (u v : K) (h : u+v=0) (hp : u*v=0) : u=0 ∧ v=0 := by
  rcases mul_eq_zero.mp hp with hu|hv
  · simpa [hu] using h
  · simpa [hv] using h

theorem finalPair (u v c d : K) (hc : c ≠ 0) (hd : d ≠ 0)
    (hs : u+v ≠ 0) (hp : u*v=0) (hz : u*d+v*c=0) : False := by
  rcases mul_eq_zero.mp hp with hu|hv
  · rw [hu,zero_mul,zero_add] at hz
    exact hs (by rw [hu,(mul_eq_zero.mp hz).resolve_right hc,zero_add])
  · rw [hv,zero_mul,add_zero] at hz
    exact hs (by rw [hv,(mul_eq_zero.mp hz).resolve_right hd,zero_add])

#print axioms wide
#print axioms twoRows
#print axioms upperEdge
#print axioms shortEdge
#print axioms lastRange
#print axioms onset
#print axioms fourException
#print axioms smallEight
#print axioms normRange
#print axioms separate
#print axioms unequal
#print axioms negativeSquare
#print axioms finalPair

end ShortGap
