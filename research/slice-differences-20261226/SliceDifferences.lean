import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.RingTheory.Coprime.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Order.Interval.Finset.Nat
open Finset
namespace SliceDifferences

section Order

def slope (m u i : ℕ) : ℕ := (u*i)%m

theorem slope_injective (m u i j : ℕ) (hu : m.Coprime u)
    (hi : i<m) (hj : j<m) (h : slope m u i=slope m u j) : i=j := by
  have he : u*i ≡ u*j [MOD m] := h
  exact (he.cancel_left_of_coprime hu).eq_of_lt_of_lt hi hj

theorem slope_no_opposite (m u i j : ℕ) (hu : m.Coprime u)
    (hi : 0 < i) (hj : i+j<m) : slope m u i + slope m u j ≠ m := by
  intro he
  have hd : u*(i+j) ≡ 0 [MOD m] := by
    change u*(i+j)%m=0%m
    rw [Nat.mul_add, Nat.add_mod]
    change (slope m u i + slope m u j)%m=0%m
    rw [he, Nat.mod_self, Nat.zero_mod]
  have dvd := hu.dvd_of_dvd_mul_left (Nat.modEq_zero_iff_dvd.mp hd)
  exact (not_le.mpr hj) (Nat.le_of_dvd (by omega) dvd)

theorem slope_step (m u i j : ℕ) (hm : 0<m) (h : j < i) :
    slope m u j+slope m u (i-j)=slope m u i ∨
    slope m u j+slope m u (i-j)=m+slope m u i := by
  have h0 : (slope m u j+slope m u (i-j))%m = slope m u i := by
    unfold slope
    rw [← Nat.add_mod, ← Nat.mul_add, Nat.add_sub_of_le h.le]
  have h1 : slope m u j < m := Nat.mod_lt _ hm
  have h2 : slope m u (i-j) < m := Nat.mod_lt _ hm
  by_cases hc : slope m u j+slope m u (i-j)<m
  · rw [Nat.mod_eq_of_lt hc] at h0
    exact Or.inl h0
  · rw [Nat.mod_eq_sub_mod (by omega : m ≤ slope m u j+slope m u (i-j)),
        Nat.mod_eq_of_lt (by omega : slope m u j+slope m u (i-j)-m<m)] at h0
    exact Or.inr (by omega)

theorem separated_step (p q v k i j : ℕ)
    (hpq : p+2 ≤ q) (hi : i ≤ k) (h : j < i)
    (hb : ∀ a, 1≤a → a≤k → q-p<slope q v a ∧ slope q v a<p) :
    slope q v i+2<slope q v j ∨ slope q v j+2<slope q v i := by
  have hd := hb (i-j) (by omega) (by omega)
  have hs := slope_step q v i j (by omega) h
  omega

theorem short_order (p q v k : ℕ) (hpq : p+2≤q)
    (hb : ∀ a, 1≤a → a≤k → q-p<slope q v a ∧ slope q v a<p)
    (hk : 0<k) : 2*k<p := by
  have hp := hb 1 (by omega) hk
  have hcard : #(Icc 1 k) ≤ #(Icc 1 ((p-1)/3)) := by
    apply card_le_card_of_injOn (fun i => slope q v i/3)
    · intro i hi
      have hr := mem_Icc.mp hi
      have hr1 := hb i hr.1 hr.2
      change slope q v i/3 ∈ Icc 1 ((p-1)/3)
      rw [mem_Icc]
      omega
    · intro i hi j hj he
      have hri := mem_Icc.mp hi
      have hrj := mem_Icc.mp hj
      change slope q v i/3 = slope q v j/3 at he
      rcases lt_trichotomy i j with hh | hh | hh
      · have := separated_step p q v k j i hpq hrj.2 hh hb
        omega
      · exact hh
      · have := separated_step p q v k i j hpq hri.2 hh hb
        omega
  rw [Nat.card_Icc, Nat.card_Icc] at hcard
  omega

end Order


section Match

theorem increasing_match (p q u v k : ℕ) (hpq : p+2 ≤ q) (hk : 0 < k)
    (hu : p.Coprime u) (hv : q.Coprime v)
    (hb : ∀ a, 1 ≤ a → a ≤ k → q-p < slope q v a ∧ slope q v a < p)
    (f g : ℕ → ℕ)
    (hf : ∀ a, 1 ≤ a → a ≤ k →
      1 ≤ f a ∧ f a ≤ k ∧ slope p u a = slope q v (f a))
    (hg : ∀ a, 1 ≤ a → a ≤ k →
      1 ≤ g a ∧ g a ≤ k ∧ slope q v a = slope p u (g a)) :
    ∀ i j, 1 ≤ j → j < i → i ≤ k → f j < f i := by
  have ht := short_order p q v k hpq hb hk
  intro i j hj h hi
  obtain ⟨fi, fi', ei⟩ := hf i (by omega) hi
  obtain ⟨fj, fj', ej⟩ := hf j hj (by omega)
  have ne : slope p u i ≠ slope p u j := by
    intro he
    have := slope_injective p u i j hu (by omega) (by omega) he
    omega
  by_contra! hc
  have hh : f i < f j := by
    have hne : f i ≠ f j := by
      intro he
      rw [he] at ei
      exact ne (ei.trans ej.symm)
    omega
  have hs := slope_step p u i j (by omega) h
  have hs' := slope_step q v (f j) (f i) (by omega) hh
  have ha := hb (f j-f i) (by omega) (by omega)
  obtain ⟨fa, fa', ea⟩ := hf (i-j) (by omega) (by omega)
  obtain ⟨gb, gb', eb⟩ := hg (f j-f i) (by omega) (by omega)
  have h1 := slope_no_opposite p u (i-j) (g (f j-f i)) hu (by omega) (by omega)
  have h2 := slope_no_opposite q v (f (i-j)) (f j-f i) hv (by omega) (by omega)
  have h3 : slope p u (i-j) < p := Nat.mod_lt _ (by omega)
  have h4 := hb (f i) fi fi'
  have h5 := hb (f j) fj fj'
  omega

theorem interval_identity (f : ℕ → ℕ) (k : ℕ)
    (hb : ∀ a, 1 ≤ a → a ≤ k → 1 ≤ f a ∧ f a ≤ k)
    (hs : ∀ i j, 1 ≤ j → j < i → i ≤ k → f j < f i) :
    ∀ a, 1 ≤ a → a ≤ k → f a = a := by
  have step : ∀ b d, 1 ≤ b → b+d ≤ k → f b+d ≤ f (b+d) := by
    intro b d
    induction d with
    | zero => simp
    | succ d ih =>
      intro hb0 hd
      have he := ih hb0 (by omega)
      have he' := hs (b+(d+1)) (b+d) (by omega) (by omega) hd
      omega
  intro a ha ha'
  have h1 := hb 1 (by omega) (by omega)
  have h2 := step 1 (a-1) (by omega) (by omega)
  have h3 := hb k (by omega) (by omega)
  have h4 := step a (k-a) ha (by omega)
  rw [Nat.add_sub_of_le ha] at h2
  rw [Nat.add_sub_of_le ha'] at h4
  omega

theorem equal_slopes (p q u v k : ℕ) (hpq : p+2 ≤ q) (hk : 0 < k)
    (hu : p.Coprime u) (hv : q.Coprime v)
    (hb : ∀ a, 1 ≤ a → a ≤ k → q-p < slope q v a ∧ slope q v a < p)
    (he : ∀ n, (∃ a, 1 ≤ a ∧ a ≤ k ∧ slope p u a = n) ↔
                (∃ b, 1 ≤ b ∧ b ≤ k ∧ slope q v b = n)) :
    ∀ a, 1 ≤ a → a ≤ k → slope p u a = slope q v a := by
  classical
  have hfor : ∀ a : ℕ, ∃ b, 1 ≤ a → a ≤ k →
      1 ≤ b ∧ b ≤ k ∧ slope p u a = slope q v b := by
    intro a
    by_cases h : 1 ≤ a ∧ a ≤ k
    · obtain ⟨b, hl, hr, h'⟩ := (he (slope p u a)).mp ⟨a,h.1,h.2,rfl⟩
      exact ⟨b, fun _ _ => ⟨hl,hr,h'.symm⟩⟩
    · exact ⟨0, fun l r => False.elim (h ⟨l,r⟩)⟩
  have hrev : ∀ b : ℕ, ∃ a, 1 ≤ b → b ≤ k →
      1 ≤ a ∧ a ≤ k ∧ slope q v b = slope p u a := by
    intro b
    by_cases h : 1 ≤ b ∧ b ≤ k
    · obtain ⟨a, hl, hr, h'⟩ := (he (slope q v b)).mpr ⟨b,h.1,h.2,rfl⟩
      exact ⟨a, fun _ _ => ⟨hl,hr,h'.symm⟩⟩
    · exact ⟨0, fun l r => False.elim (h ⟨l,r⟩)⟩
  let f := fun a => Classical.choose (hfor a)
  let g := fun b => Classical.choose (hrev b)
  have hf := fun a => Classical.choose_spec (hfor a)
  have hg := fun b => Classical.choose_spec (hrev b)
  have hinc := increasing_match p q u v k hpq hk hu hv hb f g hf hg
  have hid := interval_identity f k
    (fun a l r => ⟨(hf a l r).1, (hf a l r).2.1⟩) hinc
  intro a ha ha'
  have heq : slope p u a = slope q v (f a) := (hf a ha ha').2.2
  rw [hid a ha ha'] at heq
  exact heq

end Match


section RationalBounds

theorem support_product (p q a b : ℚ)
    (hp : 7 ≤ p) (hq : 11 ≤ q) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hab : a+b ≤ p*q) :
    4*(a*b) ≤ (p*q)^2 ∧ p*q < 2*((p-1)*(q-1)) := by
  constructor
  · have hx := mul_nonneg (sub_nonneg.mpr hab) (show 0 ≤ p*q+(a+b) by nlinarith)
    nlinarith [sq_nonneg (a-b)]
  · nlinarith [mul_nonneg (show 0 ≤ p-7 by linarith) (show 0 ≤ q-11 by linarith)]

theorem factor_gap (p q : ℚ) (hp : 7 ≤ p) (hq : p+2 ≤ q) :
    p^2 < (p-1)*q := by nlinarith

theorem row_scale (u j : ℚ) (hu : 0 < u) (hj : 0 < j) :
    (1/u+1/j)/(u+j)=1/(u*j) := by
  have := add_pos hu hj
  field_simp
  ring

theorem sign_range (L w p q : ℤ) (hl : -q < L ∧ L < 0)
    (hw : 1 ≤ w ∧ w < p) (hp : p < q) (h : q ∣ L+w) : L = -w := by
  obtain ⟨t, ht⟩ := h
  rcases lt_trichotomy t 0 with he | he | he
  · have h1 := mul_le_mul_of_nonneg_left (show t ≤ -1 by omega) (show 0 ≤ q by omega)
    nlinarith
  · rw [he, mul_zero] at ht
    omega
  · have h1 := mul_le_mul_of_nonneg_left (show 1 ≤ t by omega) (show 0 ≤ q by omega)
    nlinarith

theorem upper_residue (p q w v e L : ℤ)
    (hw : 1 ≤ w ∧ w < p) (hq : 0 < q) (hv : 0 < v ∧ v < p*q)
    (hL : v-e=q*L) (hz : L = -w)
    (hd : p ∣ v+q*w) : e < 2*(p*q) ∧ p ∣ e := by
  rw [hz] at hL
  have h : e=v+q*w := by nlinarith
  rw [h]
  exact ⟨by nlinarith,hd⟩

theorem second_row (p q v L : ℤ) (hpq : p+2 ≤ q) (hp : 7 ≤ p)
    (hl : 1 ≤ L ∧ L < p) (hv : v=1+q*L) :
    v+p<p*q ∧ (p+1)*v=v+p+p*q*L ∧ v+p-(p+1)=q*L := by
  rw [hv]
  constructor
  · nlinarith
  · constructor <;> ring

theorem separated_third {K : Type*} [Field K] (A B C t : K)
    (ht : t ≠ 0) (hu : t ≠ 1) (he : A+B+C = 0)
    (he' : A+B+C/t = 0) : C = 0 := by
  have hc : C/t = C := by
    linear_combination he' - he
  have hm := (div_eq_iff ht).mp hc
  exact (mul_eq_zero.mp (show C*(t-1)=0 by linear_combination -hm)).resolve_right
    (sub_ne_zero.mpr hu)

end RationalBounds


section Endpoints

theorem small_tail (p q : ℚ) (hp : 79 ≤ p) (hq : p+2 ≤ q) :
    (1/p + 1/(q-p)) < 5/8 := by
  have hp0 : 0 < p := by linarith
  have hd : 0 < q-p := by linarith
  have hb : 1/p ≤ 1/79 := by rw [div_le_div_iff₀ hp0 (by norm_num : (0:ℚ)<79)]; linarith
  have hc : 1/(q-p) ≤ 1/2 := by rw [div_le_div_iff₀ hd (by norm_num : (0:ℚ)<2)]; linarith
  linarith

theorem small_gap (p q x : ℚ) (hp : 79 ≤ p) (hq : p+2 ≤ q)
    (hx : x*p < 6*q) (hu : q < 8*p) :
    x < p ∧ 24*x < q*(q-p) := by
  have p0 : 0 < p := by linarith
  constructor
  · have : x < 48 := by apply lt_of_mul_lt_mul_right _ p0.le; nlinarith
    linarith
  · have : 12*x < q := by apply lt_of_mul_lt_mul_right _ p0.le; nlinarith
    nlinarith

theorem last_four (x g y : ℤ) (hx : 24*x < g) (hp : 0 < x)
    (ht : g < 8*y ∨ g < x+y) (hy : y ≤ g) :
    0 < y-3*x ∧ y-3*x < y-2*x ∧ y-2*x < y-x ∧ y-x < y ∧ y ≤ g := by
  omega

theorem shortest_step (g h x a s : ℤ) (hh : 21 < h) (hg : 15 < g)
    (hs : 2*s=h+1) (hx : 0 < x) (ha : 0 < a) (h0 : 24*x<g)
    (he : a*g+(s-4*a)*x<h+g) : x=1 ∨ x=2 ∧ a=1 := by
  have h1 := mul_le_mul_of_nonneg_right (show 1 ≤ a by omega)
    (show 0 ≤ g-4*x by omega)
  have h2 : (s-4)*x<h := by nlinarith
  by_cases hc : 3 ≤ x
  · have h3 := mul_le_mul_of_nonneg_left hc (show 0 ≤ s-4 by omega)
    nlinarith
  by_cases hd : x=1
  · exact Or.inl hd
  have hx2 : x=2 := by omega
  subst x
  by_contra! hb
  have h3 := mul_le_mul_of_nonneg_right (show 2 ≤ a by omega)
    (show 0 ≤ g-8 by omega)
  nlinarith

theorem inverse_range (p q a : ℤ) (hp : 79 ≤ p) (hq : p+2 ≤ q)
    (h : 2*a*(q*(q-p)-4)+p*q+1<2*q^2) :
    a<p ∧ 2*(p+1)*a ≤ p*q+1 := by
  have h0 : 0 < q := by omega
  have h1 : 0 < q*(q-p)-4 := by nlinarith
  have h2 : 3*a < p := by
    by_contra! hc
    have h3 := mul_le_mul_of_nonneg_right hc h1.le
    have h4 : 3*p+8 ≤ 2*(p-3)*(q-p) := by nlinarith
    have h5 := mul_le_mul_of_nonneg_right h4 h0.le
    nlinarith
  constructor
  · omega
  · nlinarith

theorem geometry_square (p q P x : ℤ) (hp : 7 ≤ p) (hq : 0 < q)
    (hP : q ≤ P) (hx : 1 < x) (he : p*q*P=2*x^2-1) : q < x := by
  have h1 := mul_le_mul_of_nonneg_left hP hq.le
  have h2 := mul_le_mul_of_nonneg_left h1 (show 0 ≤ p by omega)
  have h3 := mul_le_mul_of_nonneg_right hp (sq_nonneg q)
  by_contra! hc
  nlinarith

theorem geometric_half (h P x : ℤ) (hh : 0<h) (hP : h<P)
    (hx : 1<x) (he : h*P=2*x^2-1) : h+1 ≤ 2*x := by
  by_contra! hc
  nlinarith

end Endpoints


section Pairing

variable {S : Type*} [CommRing S]

theorem divided_coordinates (a b c d x y : S)
    (h : a*x+b*y=0) (k : c*x+d*y=0) :
    (a*d-b*c)*x=0 ∧ (a*d-b*c)*y=0 := by
  constructor
  · linear_combination d*h-b*k
  · linear_combination a*k-c*h

theorem residual_minor (u v w h a b c d p q X Y x y : S)
    (h11 : u*a+v*c=X-p*y) (h12 : u*b+v*d=p*x)
    (h21 : w*a+h*c= -q*y) (h22 : w*b+h*d=Y+q*x) :
    (u*h-v*w)*(a*d-b*c)=X*Y+q*(x*X)-p*(y*Y) := by
  calc
    _ = (u*a+v*c)*(w*b+h*d)-(u*b+v*d)*(w*a+h*c) := by ring
    _ = _ := by rw [h11,h12,h21,h22]; ring

theorem nonzero_socle (u v w h a b c d p q X Y x y : S)
    (h11 : u*a+v*c=X-p*y) (h12 : u*b+v*d=p*x)
    (h21 : w*a+h*c= -q*y) (h22 : w*b+h*d=Y+q*x)
    (hx : x*X=0) (hy : y*Y=0) (hn : X*Y ≠ 0) :
    ¬ ∃ i j : S, a*d-b*c=i*(a*x+b*y)+j*(c*x+d*y) := by
  rintro ⟨i, j, hij⟩
  have r1 : u*(a*x+b*y)+v*(c*x+d*y)=0 := by
    linear_combination x*h11+y*h12+hx
  have r2 : w*(a*x+b*y)+h*(c*x+d*y)=0 := by
    linear_combination x*h21+y*h22+hy
  obtain ⟨l1,l2⟩ := divided_coordinates _ _ _ _ _ _ r1 r2
  have hd := residual_minor _ _ _ _ _ _ _ _ _ _ _ _ _ _ h11 h12 h21 h22
  apply hn
  rw [hx,hy,hij] at hd
  linear_combination i*l1+j*l2-hd

theorem conductor_difference (J k c a tau delta : ℤ)
    (h : J=k+c+a) (k' : J=k+2*delta+tau) (le : tau ≤ a) :
    a-tau=2*delta-c ∧ c≤2*delta := by omega

theorem quotient_correction (j k l : ℤ) (h : l ≤ j) :
    j*k-l=j*(k-1)+(j-l) ∧ 0 ≤ j-l := by
  constructor
  · ring
  · omega

theorem thick_axis (r e b h : ℤ) (hb : b=(r-1)*(e-1)) :
    h*r*(e-1)=h*(h-1)+h*(b+e-h) := by rw [hb]; ring

end Pairing


section Vertices

theorem rotation_relation (e a b m r h j : ℤ) (he : e*a=b*(m*(r+h)-1))
    (hj : j ∣ m) : j ∣ e*a+b := by
  obtain ⟨k,hk⟩ := hj
  exact ⟨b*k*(r+h), by rw [he,hk]; ring⟩

theorem far_positive (m d r n : ℤ) (hm : 0<m) (hd : 0<d)
    (hr : 2≤r) (hn : r<n) :
    0 < m*((d*r)*(d*n)-d*(d*r+d*n))+d := by
  have h : 0 < r*n-r-n := by nlinarith
  have h1 := mul_pos hm (mul_pos (mul_pos hd hd) h)
  nlinarith

theorem strict_descent (e s q d N : ℚ) (hs : 0<s) (hd : 0<d)
    (hn : 1≤N) (he : s<e+q) :
    (e+(q+d))/(s+N*d) < (e+q)/s := by
  have hnd : 0 < N*d := mul_pos (by linarith) hd
  rw [div_lt_div_iff₀ (by linarith : 0<s+N*d) hs]
  have h : s<N*(e+q) := by nlinarith
  nlinarith [mul_lt_mul_of_pos_left h hd]

theorem slope_transfer (e s q d N h H r : ℚ)
    (h₁ : s*(r+H)=r*(e+q))
    (h₂ : (s+N*d)*(r+h)=r*(e+q+d)) :
    (s+N*d)*(N*(r+h)-r)=s*(N*(r+H)-r) := by
  linear_combination N*h₂ - N*h₁

theorem positive_count (J b N H : ℤ) (hJ : 2≤J)
    (hN : 0≤N) (hb : b≤N) (hH : 2*N+1≤H) :
    2 ≤ (J-1)*H+1-J*b := by
  have h₁ := mul_le_mul_of_nonneg_left hH (show 0≤J-1 by omega)
  have h₂ := mul_le_mul_of_nonneg_left hb (show 0≤J by omega)
  nlinarith

theorem phase_count (H J b d : ℤ) :
    d*J*(H-b)-d*(H-1)=d*((J-1)*H+1-J*b) := by ring

theorem vertex_count (D S r d B u : ℚ) (hr : r ≠ 0) (hD : D ≠ 0)
    (hs : S≠0) (hu : S=D*u) :
    1/D * (S*d/r)*B*(r/u)=d*B := by
  have hn : u≠0 := by intro hz; rw [hz,mul_zero] at hu; exact hs hu
  field_simp
  rw [hu]
  ring

theorem general_contact (a b H n : ℚ) :
    a*(H-n)-b*(H-1)=(a-b)*H+b-a*n := by ring

theorem all_levels {ι : Type*} (T : Finset ι) (m r : ℤ)
    (cost height left right : ι → ℤ)
    (hl : ∀ i ∈ T, cost i=m*height i+right i-left i)
    (ht : ∑ i ∈ T, right i = (∑ i ∈ T, left i) + 1-r*(m*r))
    (delta : ℤ) (hg : ∑ i ∈ T, height i = r*(r-1)+2*delta+r-1) :
    ∑ i ∈ T, cost i = 2*m*delta-m+1 := by
  rw [Finset.sum_congr rfl hl, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, hg, ht]
  ring

end Vertices


section Isolation

theorem kernel_at_power {ι X : Type*} (T : Finset ι) (a : ι) (ha : a ∈ T)
    (M : ℤ) (w : ι → ℤ) (σ : ι → X → X) (v : X → ℤ)
    (hu : IsCoprime M (w a)) (hw : ∀ i ∈ T, i ≠ a → M ∣ w i)
    (hs : Function.Surjective (σ a))
    (hz : ∀ x, ∑ i ∈ T, w i*v (σ i x) = 0) :
    ∀ k : ℕ, ∀ x, M^k ∣ v x := by
  classical
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    intro x
    obtain ⟨y,rfl⟩ := hs x
    have hd : M^(k+1) ∣ ∑ i ∈ T.erase a, w i*v (σ i y) := by
      rw [pow_succ']
      apply Finset.dvd_sum
      intro i hi
      obtain ⟨hne,hh⟩ := mem_erase.mp hi
      exact mul_dvd_mul (hw i hh hne) (ih _)
    apply hu.pow_left.dvd_of_dvd_mul_left
    have he := T.sum_erase_add (fun i => w i*v (σ i y)) ha
    rw [hz] at he
    rw [show w a*v (σ a y) = -∑ i ∈ T.erase a, w i*v (σ i y) by omega]
    exact dvd_neg.mpr hd

theorem isolate_kernel {ι X : Type*} (T : Finset ι) (a : ι) (ha : a ∈ T)
    (M : ℤ) (hM : 2 ≤ M.natAbs) (w : ι → ℤ) (σ : ι → X → X) (v : X → ℤ)
    (hu : IsCoprime M (w a)) (hw : ∀ i ∈ T, i ≠ a → M ∣ w i)
    (hs : Function.Surjective (σ a))
    (hz : ∀ x, ∑ i ∈ T, w i*v (σ i x) = 0) : ∀ x, v x = 0 := by
  intro x
  apply Int.eq_zero_of_dvd_of_natAbs_lt_natAbs
    (kernel_at_power T a ha M w σ v hu hw hs hz (v x).natAbs x)
  rw [Int.natAbs_pow]
  exact lt_of_lt_of_le Nat.lt_two_pow_self (Nat.pow_le_pow_left hM _)

theorem fixed_input {X : Type*} (T g : X → X) (h : Function.Injective T)
    (hc : Function.Commute T g) (x : X) (hf : g (T x) = T x) :
    g x=x := h ((hc x).trans hf)

theorem wrap_zero (p q c n e k : ℕ)
    (hp : p.Coprime q) (he : p ∣ e) (hn : n*(p*c)=q^2*k+e)
    (hk : k<p) (h1 : q ≤ n+2) (hq : 5≤q) (hc : 0<c) (h2 : e<p*q) :
    c=1 := by
  have hd : p ∣ n*(p*c) := dvd_mul_of_dvd_right (dvd_mul_right p c) n
  rw [hn] at hd
  have hk0 := (hp.pow_right 2).dvd_of_dvd_mul_left ((Nat.dvd_add_left he).mp hd)
  have h0 : k=0 := by
    by_contra hh
    exact (not_le.mpr hk) (Nat.le_of_dvd (by omega) hk0)
  rw [h0,mul_zero,zero_add] at hn
  have hnc : n*c<q := by
    apply Nat.lt_of_mul_lt_mul_left (a:=p)
    rw [show p*(n*c)=n*(p*c) by ring,hn]
    exact h2
  nlinarith

theorem short_autocorrelation (q b u v : ℤ) (hb : b<q)
    (hu : 0≤u ∧ u≤b) (hv : 0≤v ∧ v≤b) (hd : q ∣ u-v) :
    u=v := by
  have h : u-v=0 := Int.eq_zero_of_dvd_of_natAbs_lt_natAbs hd (by omega)
  omega

theorem two_column_sums (p q b u v : ℤ) (hq : p<q)
    (hb : 0<b ∧ b<q) (hg : IsCoprime b (q-b))
    (hz : b*u+(q-b)*v=0) (hs : |u|+|v|≤p) :
    u=0 ∧ v=0 := by
  have hd : q-b ∣ b*u := by
    rw [show b*u= -((q-b)*v) by omega]
    exact dvd_neg.mpr (dvd_mul_right _ _)
  obtain ⟨k,rfl⟩ := hg.symm.dvd_of_dvd_mul_left hd
  have hv : v= -b*k := by
    apply mul_left_cancel₀ (show q-b ≠ 0 by omega)
    linear_combination hz
  rw [hv] at hs
  rcases lt_trichotomy k 0 with h | h | h
  · have hqk := mul_le_mul_of_nonneg_left (show k ≤ -1 by omega) (show 0≤q by omega)
    nlinarith [neg_le_abs ((q-b)*k),le_abs_self (-b*k)]
  · simp [h,hv]
  · have hqk := mul_le_mul_of_nonneg_left (show 1 ≤ k by omega) (show 0≤q by omega)
    nlinarith [le_abs_self ((q-b)*k),neg_le_abs (-b*k)]

end Isolation


section Residue

theorem discard_coordinate (d M z b : ℤ)
    (hM : IsCoprime d M) (hd : d ∣ M*z)
    (hb : z.natAbs ≤ b.natAbs) (hlt : b.natAbs < d.natAbs) : z=0 :=
  Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (hM.dvd_of_dvd_mul_left hd)
    (lt_of_le_of_lt hb hlt)

theorem discard_with_common (d M h a c z : ℤ) (hd : d=h*a)
    (hm : M=h*c) (hh : h≠0) (hg : IsCoprime a c) (he : d ∣ M*z)
    (hz : z.natAbs < a.natAbs) : z=0 := by
  rw [hd,hm] at he
  obtain ⟨k,hk⟩ := he
  have hdv : a ∣ c*z := by
    refine ⟨k,?_⟩
    apply mul_left_cancel₀ hh
    rw [← mul_assoc, ← mul_assoc, hk]
  exact Int.eq_zero_of_dvd_of_natAbs_lt_natAbs (hg.dvd_of_dvd_mul_left hdv) hz

theorem integer_layer_coefficient (h u v : ℤ) (hu : -6≤u ∧ u≤6)
    (hv : -1≤v ∧ v≤1) (hh : 0≤h) :
    -(24*h) ≤ 4*h*(u*v) ∧ 4*h*(u*v) ≤ 24*h := by
  have h₁ : -6 ≤ u*v ∧ u*v≤6 := by
    rcases show v= -1 ∨ v=0 ∨ v=1 by omega with r|r|r <;> rw [r] <;> omega
  constructor <;> nlinarith

theorem residue_size (p q P : ℤ) (hp : 7≤p) (hq : 11≤q) (hP : 0<P) :
    (p+1)*(4*P)<p*q*P := by
  have h : (p+1)*4 < p*q := by nlinarith
  nlinarith [mul_lt_mul_of_pos_right h hP]

theorem zero_product_case {K : Type*} [Field K] {A B A' B' : K}
    (h : A*B=0) (h' : A'*B'=0) (hb : B≠0) (hb' : B'≠0) : A=0 ∧ A'=0 :=
  ⟨(mul_eq_zero.mp h).resolve_right hb, (mul_eq_zero.mp h').resolve_right hb'⟩

theorem rational_ratio {K : Type*} [Field K] {A B A' B' c : K}
    (h : A*B=A'*B') (hb : B≠0) (hc : B'=c*B) : A=c*A' := by
  apply mul_right_cancel₀ hb
  rw [h,hc]
  ring

theorem difference_before_division {K : Type*} [Field K] (a b a' b' c : K)
    (h : b'=c*b) : a*b-a'*b'=(a-c*a')*b := by rw [h]; ring

theorem binary_common_ratio (a b x y c : ℚ) (ha : a=0 ∨ a=1)
    (hb : b=0 ∨ b=1) (hx : x=0 ∨ x=1) (hy : y=0 ∨ y=1)
    (h : a-c*x=b-c*y) (hne : a ≠ b) : c=1 ∨ c= -1 := by
  rcases ha with rfl|rfl <;> rcases hb with rfl|rfl <;>
    rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;>
    first | contradiction | left; linarith | right; linarith

theorem no_negative_ratio (m q : ℕ) (hc : q.Coprime 2) (h : ¬q ∣ m)
    (h2 : q ∣ m+m) : False := by
  rw [← two_mul] at h2
  exact h (hc.dvd_of_dvd_mul_left h2)

end Residue

#print axioms slope_injective
#print axioms slope_no_opposite
#print axioms slope_step
#print axioms separated_step
#print axioms short_order
#print axioms increasing_match
#print axioms interval_identity
#print axioms equal_slopes
#print axioms support_product
#print axioms factor_gap
#print axioms row_scale
#print axioms sign_range
#print axioms upper_residue
#print axioms second_row
#print axioms separated_third
#print axioms small_tail
#print axioms small_gap
#print axioms last_four
#print axioms shortest_step
#print axioms inverse_range
#print axioms geometry_square
#print axioms geometric_half
#print axioms divided_coordinates
#print axioms residual_minor
#print axioms nonzero_socle
#print axioms conductor_difference
#print axioms quotient_correction
#print axioms thick_axis
#print axioms rotation_relation
#print axioms far_positive
#print axioms strict_descent
#print axioms slope_transfer
#print axioms positive_count
#print axioms phase_count
#print axioms vertex_count
#print axioms general_contact
#print axioms all_levels
#print axioms kernel_at_power
#print axioms isolate_kernel
#print axioms fixed_input
#print axioms wrap_zero
#print axioms short_autocorrelation
#print axioms two_column_sums
#print axioms discard_coordinate
#print axioms discard_with_common
#print axioms integer_layer_coefficient
#print axioms residue_size
#print axioms zero_product_case
#print axioms rational_ratio
#print axioms difference_before_division
#print axioms binary_common_ratio
#print axioms no_negative_ratio

end SliceDifferences
