import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace BlockWeights

theorem minAfterDerivative (p P b A S t v h k : ℤ)
    (hp : 5≤p) (ht : 0<t) (hv : v<P) (hS : S<A)
    (hh : (p-1)*(h-b*P)=t-P*S)
    (hk : (p-1)*(k-b*P)=v-P*A) (hP : 0<P) : k<h := by
  have hm : P*S+P≤P*A := by nlinarith
  by_contra! he
  have hx : (p-1)*h≤(p-1)*k := by nlinarith
  linarith

theorem digitBound (g r S t P h : ℤ) (hg : 2≤g) (hP : 0<P)
    (ht : 0<t) (hr : 1≤r) (hs : S≤r*g) (he : 2*g*(h-r*P)=t-P*S) :
    P<2*h := by
  have hx : S*P≤r*g*P := by nlinarith
  have hx2 : 0≤g*P := by nlinarith
  have hy : g*P≤r*(g*P) := by nlinarith
  by_contra! hn
  have hz : 2*g*h≤g*P := by nlinarith
  linarith

theorem digitExtra (g r S t P h : ℤ) (hg : 2≤g) (hP : 0<P)
    (ht : 0<t) (hr : 2≤r) (hs : S≤r*g+1) (he : 2*g*(h-r*P)=t-P*S) :
    P<2*h := by
  have hx : S*P≤r*g*P+P := by nlinarith
  have hx2 : 0≤g*P := by nlinarith
  have hy : 2*(g*P)≤r*(g*P) := by nlinarith
  by_contra! hn
  have hz : 2*g*h≤g*P := by nlinarith
  nlinarith

theorem cutoff (p g : ℤ) (hp : p=2*g+1) (hg : 5≤p) :
    p-(g+1)=g ∧ p-g<2*g ∧ g<2*g ∧ 2*g<p := by omega

variable {K : Type*} [CommRing K]

theorem wronskian (q dq a da b db : K) :
    (q*a)*(dq*b+q*db)-(q*b)*(dq*a+q*da)=q^2*(a*db-b*da) := by ring

theorem correction (h k b u r : K) (hk : k=h-u) (he : h+b*k=r) :
    h=u*b+(r-b*h) := by linear_combination he - b*hk

theorem cancelTerms (h j dh dj y b d r s : K)
    (hh : h=y*dh*b+r) (hj : j=y*dj*d+s) :
    h*dj-j*dh=y*dh*dj*(b-d)+(r*dj-s*dh) := by rw [hh,hj]; ring

theorem consecutive (x : K) (g : ℕ) (h : x^g=1) (k : x^(g+1)=1) : x=1 := by
  rw [pow_succ,h,one_mul] at k
  exact k

-- Positive levels do not contain 1, and multiplication adds indices.
variable (F : ℚ → K → Prop)

theorem noPositiveUnit
    (none : ∀ j, 0<j → ¬ F j 1)
    (sub : ∀ j x y, F j x → F j y → F j (x-y))
    (mul : ∀ i j x y, F i x → F j y → F (i+j) (x*y))
    (down : ∀ i j x, i≤j → F j x → F i x)
    (q a : K) (r u : ℚ) (hr : 0<r) (hu : 0<u)
    (ha : F 0 a) (he : F r (a*q-1)) : ¬ F u q := by
  intro hq
  have hz := mul 0 u a q ha hq
  rw [zero_add] at hz
  have ht := sub (min r u) _ _ (down _ _ _ (min_le_right r u) hz)
    (down _ _ _ (min_le_left r u) he)
  rw [sub_sub_cancel] at ht
  exact none _ (lt_min hr hu) ht

theorem raiseStep
    (sub : ∀ j x y, F j x → F j y → F j (x-y))
    (mul : ∀ i j x y, F i x → F j y → F (i+j) (x*y))
    (down : ∀ i j x, i≤j → F j x → F i x)
    (a q z : K) (r u v : ℚ) (ha : F 0 a) (he : F r (a*q-1))
    (hz : F v z) (hq : F u (q*z)) : F (min u (r+v)) z := by
  have ht := mul 0 u _ _ ha hq
  rw [zero_add] at ht
  have hb := mul r v _ _ he hz
  have hh := sub _ _ _ (down _ _ _ (min_le_left u (r+v)) ht)
    (down _ _ _ (min_le_right u (r+v)) hb)
  rwa [show a*(q*z)-(a*q-1)*z=z by ring] at hh

theorem raiseBound
    (sub : ∀ j x y, F j x → F j y → F j (x-y))
    (mul : ∀ i j x y, F i x → F j y → F (i+j) (x*y))
    (down : ∀ i j x, i≤j → F j x → F i x)
    (a q z : K) (r u : ℚ) (hr : 0≤r) (ha : F 0 a) (he : F r (a*q-1))
    (hz : F 0 z) (hq : F u (q*z))
    (n : ℕ) : F (min u (n*r)) z := by
  induction n with
  | zero =>
    simp only [Nat.cast_zero, zero_mul]
    exact down _ _ _ (min_le_right u 0) hz
  | succ n ih =>
    have hh := raiseStep F sub mul down a q z r u _ ha he ih hq
    apply down _ _ _ _ hh
    apply le_min (min_le_left _ _)
    rw [Nat.cast_succ,add_mul,one_mul]
    rcases le_total u (n*r) with h|h
    · rw [min_eq_left h]
      exact (min_le_left _ _).trans (by linarith)
    · rw [min_eq_right h,add_comm r]
      exact min_le_right _ _

theorem cancelFiltered
    (sub : ∀ j x y, F j x → F j y → F j (x-y))
    (mul : ∀ i j x y, F i x → F j y → F (i+j) (x*y))
    (down : ∀ i j x, i≤j → F j x → F i x)
    (a q z : K) (r u : ℚ) (hr : 0≤r) (ha : F 0 a) (he : F r (a*q-1))
    (hz : F 0 z) (hq : F u (q*z))
    (n : ℕ) (hn : u≤n*r) : F u z := by
  have hh := raiseBound F sub mul down a q z r u hr ha he hz hq n
  rwa [min_eq_left hn] at hh

#print axioms minAfterDerivative
#print axioms digitBound
#print axioms digitExtra
#print axioms cutoff
#print axioms wronskian
#print axioms correction
#print axioms cancelTerms
#print axioms consecutive
#print axioms noPositiveUnit
#print axioms raiseStep
#print axioms raiseBound
#print axioms cancelFiltered

end BlockWeights
