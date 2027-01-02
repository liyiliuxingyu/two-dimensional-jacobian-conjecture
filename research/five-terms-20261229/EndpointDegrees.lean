import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Rat

namespace EndpointDegrees

theorem axis_identity (k n a b c t u : ℤ)
    (h : a=c+k*t) (e : c+k*u=b+n*u) :
    (n-k)*a-n*c+k*b=(n-k)*k*(t-u) := by
  linear_combination (n-k)*h-k*e

theorem last_steps (k m p q L s : ℤ)
    (hk : 2≤k) (hm : 1≤m) (hp : 0<p) (hq : 0<q) (hs : 1≤s)
    (ds : s*q≤L) (dk : k*m*p≤(k+m)*L)
    (jac : 2*L<p+q) : m=1 ∧ s=1 := by
  have hqL : q≤L := by nlinarith [mul_nonneg (show 0≤s-1 by omega) hq.le]
  have hLp : L<p := by omega
  have hm1 : m=1 := by
    by_contra h
    have hm2 : 2≤m := by omega
    have ge : k+m≤k*m := by
      nlinarith [mul_nonneg (show 0≤k-2 by omega) (show 0≤m-2 by omega)]
    have := mul_le_mul_of_nonneg_right ge hp.le
    have hpL := mul_lt_mul_of_pos_left hLp (show 0<k+m by omega)
    linarith
  subst m
  refine ⟨rfl,?_⟩
  by_contra h
  have dd : 2*q≤L := by nlinarith [mul_nonneg (show 0≤s-2 by omega) hq.le]
  have ge : 2*p≤3*L := by
    nlinarith [mul_nonneg (show 0≤k-2 by omega) (show 0≤p-L by omega)]
  omega

theorem first_out (k m p q L s a b d : ℤ)
    (hk : 2≤k) (hm : 1≤m) (hp : 0<p) (hq : 0<q)
    (ha : 0≤a) (hb : 0≤b) (diff : 0<a+b) (hd : 1≤d)
    (radial : m*(a+k*d)*p=((k+m)*s-m*b)*q)
    (ds : s*q≤L) (jac : 2*L<p+q) : False := by
  have he : k≤a+k*d := by
    nlinarith [mul_nonneg (show 0≤k by omega) (show 0≤d-1 by omega)]
  have pos : 0<m*(a+k*d)*p :=
    mul_pos (mul_pos (by omega) (by omega)) hp
  have hs : 1≤s := by
    by_contra h
    have neg : (k+m)*s-m*b≤0 :=
      sub_nonpos.mpr ((mul_nonpos_of_nonneg_of_nonpos (by omega)
        (show s≤0 by omega)).trans (mul_nonneg (by omega) hb))
    exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg neg hq.le)) (radial ▸ pos)
  have dk : k*m*p≤(k+m)*L := by
    have b1 := mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_left he (show 0≤m by omega)) hp.le
    have b2 := mul_nonneg (mul_nonneg (show 0≤m by omega) hb) hq.le
    have b3 := mul_le_mul_of_nonneg_left ds (show 0≤k+m by omega)
    linarith
  obtain ⟨rfl,rfl⟩ := last_steps k m p q L s hk hm hp hq hs ds dk jac
  have hpq : q<p := by omega
  have mul : k≤k*d := by nlinarith [mul_nonneg (show 0≤k by omega) (show 0≤d-1 by omega)]
  have ge : k+1-b≤a+k*d := by omega
  have le := mul_le_mul_of_nonneg_right ge hq.le
  have lt := mul_lt_mul_of_pos_left hpq (show 0<a+k*d by omega)
  linarith

theorem second_out (p q h x y u v A B w : ℚ)
    (hp : 0<p) (hq : 0<q) (hh : 0<h)
    (p_chain : u≤x) (q_chain : v<y) (same : w=p*u+q*v)
    (bottom : B+h*(p*x+q*y)≤A)
    (top : A≤B+h*w) : False := by
  have e : w<p*x+q*y := by
    rw [same]
    exact add_lt_add_of_le_of_lt (mul_le_mul_of_nonneg_left p_chain hp.le)
      (mul_lt_mul_of_pos_left q_chain hq)
  exact (not_lt_of_ge (bottom.trans top))
    (add_lt_add_right (mul_lt_mul_of_pos_left e hh) B)

theorem smaller_at_upper (k n a b t v : ℤ)
    (h : k<n) (lt : v<t) (cost : b+n*t≤a+k*t) :
    b+n*v<a+k*v := by
  nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr lt)]

theorem larger_at_lower (k a b t v : ℤ)
    (h : 0<k) (lt : t<v) (cost : b≤a+k*t) :
    b<a+k*v := by
  nlinarith [mul_pos h (sub_pos.mpr lt)]

section Slopes
variable {ι κ : Type*} {a k : ι → ℤ} {t f : κ → ℤ} {i j : ι}

theorem all_le (hk : ∀ r, r ≠ i → 0<k r)
    (floor : ∀ r y, f y≤a r+k r*t y) (lo : k i=0)
    (hits : ∀ y, ∃ r, r ≠ i ∧ a r+k r*t y=f y)
    (x : κ) (ex : a i=f x) (y : κ) : t y≤t x := by
  by_contra! h
  obtain ⟨r,hr,e⟩ := hits y
  have lt := larger_at_lower (k r) (a r) (a i) (t x) (t y) (hk r hr) h
    (ex ▸ floor r x)
  have ff := floor i y
  rw [lo,zero_mul,add_zero] at ff
  omega

theorem endpoints_coincide (hk : ∀ r, r ≠ i → 0<k r)
    (hn : ∀ r, r ≠ j → k r<k j)
    (floor : ∀ r y, f y≤a r+k r*t y) (lo : k i=0)
    (hits : ∀ y, ∃ r, r ≠ i ∧ a r+k r*t y=f y)
    (hits' : ∀ y, ∃ r, r ≠ j ∧ a r+k r*t y=f y)
    (x : κ) (ex : a i=f x) (up : a j+k j*t x=f x)
    (y : κ) : t y=t x := by
  apply le_antisymm (all_le hk floor lo hits x ex y)
  by_contra! h
  obtain ⟨r,hr,e⟩ := hits' y
  have lt := smaller_at_upper (k r) (k j) (a r) (a j) (t x) (t y) (hn r hr) h
    (by rw [up]; exact floor r x)
  have ff := floor j y
  omega

theorem one_above (hk : ∀ r, r ≠ i → 0<k r)
    (hn : ∀ r, r ≠ j → k r<k j)
    (floor : ∀ r y, f y≤a r+k r*t y) (lo : k i=0)
    (hits : ∀ y, ∃ r, r ≠ i ∧ a r+k r*t y=f y)
    (cover : ∀ r, ∃ y, a r+k r*t y=f y)
    (x : κ) (ex : a i=f x) (up : a j+k j*t x=f x+1)
    (r : ι) (hr : r ≠ j) : a r+k r*t x=f x := by
  obtain ⟨y,ey⟩ := cover r
  have base := floor r x
  by_contra h
  have cost : a j+k j*t x≤a r+k r*t x := by omega
  have le := all_le hk floor lo hits x ex y
  rcases le.eq_or_lt with e|e
  · have hh := floor i y
    rw [lo,zero_mul,add_zero] at hh
    rw [e] at ey
    omega
  · have lt := smaller_at_upper (k r) (k j) (a r) (a j) (t x) (t y)
      (hn r hr) e cost
    have hh := floor j y
    omega

end Slopes

theorem coverage_by_cost {ι : Type*} [Fintype ι] (d c : ι → ℤ)
    (hd : ∀ i, 0≤d i) (hc : ∀ i, 0≤c i)
    (lt : ∑ i, d i*c i < ∑ i, d i) : ∃ i, c i=0 := by
  by_contra! bz
  apply (not_le_of_gt lt)
  apply Finset.sum_le_sum
  intro i _
  have hh : 1≤c i := by have := hc i; have := bz i; omega
  simpa only [mul_one] using mul_le_mul_of_nonneg_left hh (hd i)

theorem two_costs {ι κ : Type*} [Fintype ι] [Fintype κ]
    (d c : ι → ℤ) (e u : κ → ℤ)
    (hd : ∀ i, 0≤d i) (he : ∀ i, 0≤e i)
    (hc : ∀ i, 1≤c i) (hu : ∀ i, 0≤u i)
    (order : ∑ i, e i ≤ ∑ i, d i)
    (budget : (∑ i, d i*c i) + ∑ i, e i*u i < (∑ i, d i) + ∑ i, e i) :
    (∃ i, c i=1) ∧ (∃ j, u j=0) := by
  have pos : 0≤∑ i, e i*u i := Finset.sum_nonneg fun i _ => mul_nonneg (he i) (hu i)
  have base : ∑ i, d i≤∑ i, d i*c i := by
    apply Finset.sum_le_sum
    intro i _
    simpa only [mul_one] using mul_le_mul_of_nonneg_left (hc i) (hd i)
  constructor
  · have lt : ∑ i, d i*(c i-1)<∑ i, d i := by
      simp only [mul_sub,mul_one,Finset.sum_sub_distrib]
      omega
    obtain ⟨i,eq⟩ := coverage_by_cost d (fun i => c i-1) hd
      (fun i => sub_nonneg.mpr (hc i)) lt
    exact ⟨i,sub_eq_zero.mp eq⟩
  · exact coverage_by_cost e u he hu (by omega)

theorem gap_contradiction (L p q : ℤ)
    (below : p+q≤2*L) (above : 2*L≤p+q-2) : False := by omega

#print axioms axis_identity
#print axioms last_steps
#print axioms first_out
#print axioms second_out
#print axioms smaller_at_upper
#print axioms larger_at_lower
#print axioms all_le
#print axioms endpoints_coincide
#print axioms one_above
#print axioms coverage_by_cost
#print axioms two_costs
#print axioms gap_contradiction

end EndpointDegrees
