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
open Finset
namespace BranchTrees

section Face

theorem contact_gap (m a j s : ℤ) (h : 2*s + m+j = 2*j+2*a) :
    m-2*a = j-2*s := by omega

theorem face_difference (x y : ℚ) (r : ℕ) :
    x^(2*r+2)-y^(2*r+2) =
    (x+y)*(x^(2*r+1)-y^(2*r+1))-x*y*(x^(2*r)-y^(2*r)) := by
  rw [pow_add, pow_add, pow_succ, pow_succ]
  ring

theorem slope_last (r : ℕ) (hr : 1 ≤ r) :
    Nat.choose (2*r-1-(r-1)) (r-1) = r := by
  rw [show 2*r-1-(r-1)=r by omega]
  rw [Nat.choose_symm (show 1 ≤ r by omega)]
  clear hr
  induction r with
  | zero => rfl
  | succ r ih => rw [Nat.choose_succ_succ, Nat.choose_zero_right, ih, Nat.add_comm]

theorem face_bound (δ b r J k : ℤ) (hd : 0<δ)
    (hh : 2*b-δ ≤ J) (hp : J-δ*k ≤ 2*b-2*r*δ) :
    2*r-1 ≤ k := by
  apply le_of_mul_le_mul_left _ hd
  nlinarith

theorem edge_nonzero (m r δ : ℚ) (hm : 0<m) (hr : 1 ≤ r) (hd : δ ≤ m) :
    0 < 2*m*r-δ := by nlinarith

theorem degree_gap (m r δ A B : ℚ) (hm : 0<m) (hr : 1 ≤ r)
    (hd : δ ≤ m) (ht : B < m*A) (hb : 0 < B) :
    -2*B < (2*m*r-δ)*A-(2*r+1)*B := by
  have ha : 0<A := pos_of_mul_pos_right (lt_trans hb ht) hm.le
  have h := mul_lt_mul_of_pos_left ht (show 0 < 2*r-1 by linarith)
  have h' := mul_le_mul_of_nonneg_right hd ha.le
  linarith

theorem same_prefix_absurd (q B x : ℚ) (hq : 3 ≤ q) (hb : 1 ≤ B)
    (hx : -2*B < 2*x) (hy : x ≤ 1-q*B) : False := by nlinarith

end Face

section Chains

theorem cross_step (b n n₀ n₁ v v₀ v₁ R e r : ℤ)
    (hn : b*n=n₀+n₁+R) (hv : b*v=v₀+v₁+(e-1)) (he : n*e-R*v=r) :
    n*v₁-n₁*v-(n₀*v-n*v₀)=n-r := by
  linear_combination n * (-hv) + v * hn - he

theorem telescope (l : List ℕ) :
    (l.foldl (fun p b => (p.1*b,p.2+(b-1)*p.1)) (1,0)).1 =
      (l.foldl (fun p b => (p.1*b,p.2+(b-1)*p.1)) (1,0)).2+1 ∨
      0 ∈ l := by
  by_cases h : 0 ∈ l
  · exact Or.inr h
  left
  suffices t : ∀ (s : List ℕ) (a b : ℕ), 0 ∉ s → a=b+1 →
      (s.foldl (fun p k => (p.1*k,p.2+(k-1)*p.1)) (a,b)).1 =
      (s.foldl (fun p k => (p.1*k,p.2+(k-1)*p.1)) (a,b)).2+1 by
    exact t l 1 0 h rfl
  intro s
  induction s with
  | nil => intro a b _ h'; exact h'
  | cons k s ih =>
    intro a b hs hb
    simp only [List.mem_cons, not_or] at hs
    simp only [List.foldl_cons]
    apply ih _ _ hs.2
    have hk : (k-1)+1=k := by omega
    calc a*k = a*((k-1)+1) := congrArg (a * ·) hk.symm
         _ = b+(k-1)*a+1 := by rw [hb]; ring

theorem all_sharp {ι : Type*} (s : Finset ι) (b r p : ι → ℤ)
    (hb : ∀ i ∈ s, 1 ≤ b i) (hp : ∀ i ∈ s, p i ≤ r i)
    (hs : ∑ i ∈ s, (b i-1)*r i = ∑ i ∈ s, (b i-1)*p i)
    {i : ι} (hi : i ∈ s) (hgt : 1 < b i) : r i = p i := by
  by_contra hn
  have hlt : ∑ j ∈ s, (b j-1)*p j < ∑ j ∈ s, (b j-1)*r j := by
    apply sum_lt_sum
    · intro j hj
      exact mul_le_mul_of_nonneg_left (hp j hj) (sub_nonneg.mpr (hb j hj))
    · exact ⟨i, hi, mul_lt_mul_of_pos_left (lt_of_le_of_ne (hp i hi) (Ne.symm hn))
        (sub_pos.mpr hgt)⟩
  exact (ne_of_lt hlt) hs.symm

theorem chain_step (n m v w D : ℚ) (hn : 0<n) (hm : 0<m)
    (h : n*w-m*v=D) : w/m-v/n=D/(n*m) := by
  rw [← h]
  field_simp

theorem sign_bound (a b k : ℚ) (ha : 0<a) (hk : 2 ≤ k)
    (hb : 2*b ≤ k) : a*(1-k+b) ≤ 0 := by
  exact mul_nonpos_of_nonneg_of_nonpos ha.le (by linarith)

theorem sign_equal (a b k : ℚ) (ha : 0<a) (hk : 2 ≤ k)
    (hb : 2*b ≤ k) (h : a*(1-k+b)=0) : k=2 ∧ b=1 := by
  have hh := (mul_eq_zero.mp h).resolve_left (ne_of_gt ha)
  constructor <;> linarith

end Chains

section Divisors

theorem three_aux (x y z : ℕ) (hx : 0<x) (hy : 0<y) (hz : 0<z) :
    x+y+z ≤ x*y*z+2 := by
  have hxy : x+y ≤ x*y+1 := by nlinarith
  have hp : 0 < x*y := Nat.mul_pos hx hy
  have ht : x*y+z ≤ x*y*z+1 := by nlinarith
  omega

theorem cancel_gcd {g x y : ℕ} (hg : 0<g)
    (h : (g*x).gcd (g*y) = g) : x.Coprime y := by
  rw [Nat.gcd_mul_left] at h
  exact Nat.eq_of_mul_eq_mul_left hg (h.trans (Nat.mul_one g).symm)

theorem three_divisors (A x y z g : ℕ) (ha : 0<A)
    (hx : 0<x) (hy : 0<y) (hz : 0<z)
    (dx : x ∣ A) (dy : y ∣ A) (dz : z ∣ A)
    (hxy : x.gcd y=g) (hxz : x.gcd z=g) (hyz : y.gcd z=g) :
    x+y+z ≤ A+2*g := by
  have hg : 0<g := hxy ▸ Nat.gcd_pos_of_pos_left y hx
  have hgx : g ∣ x := hxy ▸ Nat.gcd_dvd_left x y
  have hgy : g ∣ y := hxy ▸ Nat.gcd_dvd_right x y
  have hgz : g ∣ z := hxz ▸ Nat.gcd_dvd_right x z
  have hga : g ∣ A := dvd_trans hgx dx
  obtain ⟨x,rfl⟩ := hgx
  obtain ⟨y,rfl⟩ := hgy
  obtain ⟨z,rfl⟩ := hgz
  obtain ⟨A,rfl⟩ := hga
  have hap : 0<A := Nat.pos_of_ne_zero (by intro e; simp [e] at ha)
  have hxp : 0<x := Nat.pos_of_ne_zero (by intro e; simp [e] at hx)
  have hyp : 0<y := Nat.pos_of_ne_zero (by intro e; simp [e] at hy)
  have hzp : 0<z := Nat.pos_of_ne_zero (by intro e; simp [e] at hz)
  have xy := cancel_gcd hg hxy
  have xz := cancel_gcd hg hxz
  have yz := cancel_gcd hg hyz
  have h1 := xy.mul_dvd_of_dvd_of_dvd (Nat.dvd_of_mul_dvd_mul_left hg dx)
      (Nat.dvd_of_mul_dvd_mul_left hg dy)
  have h2 := (xz.mul_left yz).mul_dvd_of_dvd_of_dvd h1
      (Nat.dvd_of_mul_dvd_mul_left hg dz)
  have h3 := Nat.le_of_dvd hap h2
  have h4 : x+y+z ≤ A+2 := by
    have := three_aux x y z hxp hyp hzp
    omega
  simpa only [Nat.mul_add, Nat.mul_comm 2 g] using Nat.mul_le_mul_left g h4

theorem gcd_join (A B C : ℕ) :
    (A.gcd B).gcd (A.gcd (B+C))=(A.gcd B).gcd (A.gcd C) := by
  have clean : ∀ t : ℕ, (A.gcd B).gcd (A.gcd t)=(A.gcd B).gcd t := by
    intro t
    rw [← Nat.gcd_assoc, Nat.gcd_eq_left (Nat.gcd_dvd_left A B)]
  rw [clean, clean]
  apply Nat.dvd_antisymm
  · exact Nat.dvd_gcd (Nat.gcd_dvd_left _ _) ((Nat.dvd_add_iff_right
      (dvd_trans (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right A B))).mpr
        (Nat.gcd_dvd_right _ _))
  · exact Nat.dvd_gcd (Nat.gcd_dvd_left _ _) (dvd_add
      (dvd_trans (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_right A B))
      (Nat.gcd_dvd_right _ _))

theorem three_gcd (A B C : ℕ) (ha : 0<A) :
    A.gcd B + A.gcd C + A.gcd (B+C) ≤
      A + 2*((A.gcd B).gcd (A.gcd C)) := by
  have hh := gcd_join A C B
  rw [Nat.add_comm C B, Nat.gcd_comm (A.gcd C) (A.gcd B)] at hh
  exact three_divisors _ _ _ _ _ ha (Nat.gcd_pos_of_pos_left _ ha)
    (Nat.gcd_pos_of_pos_left _ ha) (Nat.gcd_pos_of_pos_left _ ha)
    (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _) (Nat.gcd_dvd_left _ _)
    rfl (gcd_join A B C) hh

end Divisors

section IntegerTree

theorem half_factor {u d : ℕ} (hd : 0<d) (h : u ∣ d) (hne : u ≠ d) :
    2*u ≤ d := by
  obtain ⟨n,rfl⟩ := h
  have hn : 2 ≤ n := by
    by_contra hsmall
    have : n=0 ∨ n=1 := by omega
    rcases this with rfl | rfl
    · simp at hd
    · simp at hne
  rw [Nat.mul_comm 2 u]
  exact Nat.mul_le_mul_left u hn

theorem gcd_loss {d u v : ℕ} (hd : 0<d) (h : u ∣ d) :
    u + d.gcd v ≤ d + u.gcd v := by
  by_cases he : u=d
  · rw [he]
  by_cases hg : d.gcd v = d
  · have h' : d ∣ v := hg ▸ Nat.gcd_dvd_right d v
    rw [hg, Nat.gcd_eq_left (dvd_trans h h'), Nat.add_comm]
  have h1 := half_factor hd h he
  have h2 := half_factor hd (Nat.gcd_dvd_left d v) hg
  omega

theorem gcd_loss_pair {a b u v : ℕ} (ha : 0<a) (hb : 0<b)
    (h : u ∣ a) (j : v ∣ b) :
    u+v+a.gcd b ≤ a+b+u.gcd v := by
  have h1 := gcd_loss (v:=b) ha h
  have h2 := gcd_loss (v:=u) hb j
  rw [Nat.gcd_comm b u, Nat.gcd_comm v u] at h2
  omega

-- A, sum of child labels, common divisor of the rooted tree, signed sum.
-- Attaching a child b with child sum c requires gcd(b,c) = gcd(A,b).
inductive Marked : ℕ → ℕ → ℕ → ℤ → Prop
  | leaf (A : ℕ) (ha : 0<A) : Marked A 0 A A
  | join {A B u T b c v t}
      (old : Marked A B u T) (sub : Marked b c v t)
      (glue : b.gcd c=A.gcd b) :
      Marked A (B+b) (u.gcd v) (T+t-A)

theorem marked_bound {A B u : ℕ} {T : ℤ} (h : Marked A B u T) :
    0<A ∧ u ∣ A.gcd B ∧ T + (A.gcd B : ℤ) ≤ 2*u := by
  induction h with
  | leaf A ha =>
    rw [Nat.gcd_zero_right]
    exact ⟨ha,dvd_refl _,by omega⟩
  | @join A B u T b c v t _ _ glue ih js =>
    rw [glue] at js
    obtain ⟨hp,hu,hT⟩ := ih
    obtain ⟨_,hv,ht⟩ := js
    refine ⟨hp, ?_, ?_⟩
    · have g₁ := dvd_trans (Nat.gcd_dvd_left u v) hu
      have g₂ := dvd_trans (Nat.gcd_dvd_right u v) hv
      exact Nat.dvd_gcd (dvd_trans g₁ (Nat.gcd_dvd_left A B))
        (dvd_add (dvd_trans g₁ (Nat.gcd_dvd_right A B))
          (dvd_trans g₂ (Nat.gcd_dvd_right A b)))
    · have h3 := three_gcd A B b hp
      have h4 := gcd_loss_pair (Nat.gcd_pos_of_pos_left _ hp)
        (Nat.gcd_pos_of_pos_left _ hp) hu hv
      omega

theorem marked_one {A B : ℕ} {T : ℤ} (h : Marked A B 1 T) :
    T ≤ 2-(A.gcd B : ℤ) := by
  have := (marked_bound h).2.2
  omega

end IntegerTree

section Parity

theorem gcd_parity (a b : ℕ) :
    2 ∣ a.gcd b ↔ 2 ∣ a ∧ 2 ∣ b := by
  exact ⟨fun h => ⟨dvd_trans h (Nat.gcd_dvd_left a b), dvd_trans h
    (Nat.gcd_dvd_right a b)⟩, fun h => Nat.dvd_gcd h.1 h.2⟩

theorem parity_step (a b c : ℕ) :
    (2:ℤ) ∣ (a.gcd (b+c) : ℤ) - a - a.gcd b - a.gcd c := by
  have h₁ := gcd_parity a b
  have h₂ := gcd_parity a c
  have h₃ := gcd_parity a (b+c)
  omega

theorem parity_scaled (A B C u : ℕ) (ha : u ∣ A) (hb : u ∣ B) (hc : u ∣ C) :
    (2*(u:ℤ)) ∣ (A.gcd (B+C) : ℤ) - A - A.gcd B - A.gcd C := by
  obtain ⟨a,rfl⟩ := ha
  obtain ⟨b,rfl⟩ := hb
  obtain ⟨c,rfl⟩ := hc
  rw [← Nat.mul_add, Nat.gcd_mul_left, Nat.gcd_mul_left, Nat.gcd_mul_left]
  simp only [Nat.cast_mul]
  obtain ⟨z,hz⟩ := parity_step a b c
  exact ⟨z,by linear_combination (u:ℤ) * hz⟩

theorem marked_parity {A B u : ℕ} {T : ℤ} (h : Marked A B u T) :
    2*(u:ℤ) ∣ T+(A.gcd B : ℤ) := by
  induction h with
  | leaf A ha =>
    rw [Nat.gcd_zero_right]
    exact ⟨1, by ring⟩
  | @join A B u T b c v t old sub glue ih js =>
    have hu := (marked_bound old).2.1
    have hv := (marked_bound sub).2.1
    rw [glue] at js hv
    have du := Nat.gcd_dvd_left u v
    have dv := Nat.gcd_dvd_right u v
    have g₁ := dvd_trans du hu
    have g₂ := dvd_trans dv hv
    have hp := parity_scaled A B b (u.gcd v) (dvd_trans g₁ (Nat.gcd_dvd_left _ _))
      (dvd_trans g₁ (Nat.gcd_dvd_right _ _)) (dvd_trans g₂ (Nat.gcd_dvd_right _ _))
    have hi := dvd_trans (mul_dvd_mul_left (2:ℤ) (Int.ofNat_dvd.mpr du)) ih
    have hj := dvd_trans (mul_dvd_mul_left (2:ℤ) (Int.ofNat_dvd.mpr dv)) js
    convert dvd_add (dvd_add hi hj) hp using 1
    ring

theorem marked_deficit {A B u : ℕ} {T : ℤ} (h : Marked A B u T) :
    0 ≤ 2*(u:ℤ)-(A.gcd B : ℤ)-T ∧
    2*(u:ℤ) ∣ 2*(u:ℤ)-(A.gcd B : ℤ)-T := by
  have hle := (marked_bound h).2.2
  constructor
  · omega
  · rw [show 2*(u:ℤ)-(A.gcd B : ℤ)-T = 2*(u:ℤ)-(T+(A.gcd B : ℤ)) by ring]
    exact dvd_sub (dvd_refl _) (marked_parity h)

end Parity

section Genus
-- C denotes the sum of all g_b, H the sum over high roots,
-- W the number of marked values and E the sum of the defects.
theorem two_genus (q G B C H M W E T g h : ℤ)
    (h₁ : G*(2*h-2) = B*(W-2)-C)
    (h₂ : 2*g-2=q*B*(W-2)-T)
    (h₃ : T=q*C-2*q*H+2*M-2*E) :
    g=(M-1)*(q*G-1)+q*(G*h+H-G*M)+E := by
  have hx : 2*g=2*((M-1)*(q*G-1)+q*(G*h+H-G*M)+E) := by
    linear_combination -q * h₁ + h₂ - h₃
  omega

theorem split_mass (q b g j s k l u : ℤ) :
   -q*g*s - q*(b+j-g*(s-1)) + (q*b+k) + (2-k-l+u)
      = -q*(g+j)+2-l+u := by ring

theorem branches (q H d T c Z : ℤ) (hq : 0<q)
    (h : 2*q*Z=q*(H*d)-T) (h' : 2*q*H*c=2*q*H-q*(H*d)-T) :
    Z=H*(d-1+c) := by
  apply mul_left_cancel₀ (show 2*q ≠ 0 by omega)
  linear_combination h - h'

theorem cost_of_two (H r c : ℕ) (hr : 2 ≤ r) :
    H*r ≤ 2*(H*(r-1+c)) := by
  have hx : r ≤ 2*(r-1+c) := by omega
  simpa only [mul_left_comm H 2] using Nat.mul_le_mul_left H hx

theorem order_two (r c : ℕ) (h : r+2*c=1) :
    r=1 ∧ c=0 := by omega

theorem low_degree (d : ℕ) (hd : 3 ≤ d) (h : d-2 ∣ 1) :
    d=3 := by
  have := Nat.le_of_dvd (by decide : 0<1) h
  omega

end Genus

section Separation

theorem kernel_gap (σ A N D : ℚ)
    (hn : 0<N) (hd : 0<D) (hs : σ<0) (ha : A=N*(D-σ)) :
    -A<σ*N ∧ σ*N<0 := by
  constructor <;> nlinarith

theorem strict_half (σ A N D m : ℚ)
    (hn : 0<N) (hs : 0<σ) (ha : A=N*(D-σ))
    (hm : m<N) (hp : A ≤ σ*m) :
    D < 2*σ := by
  apply lt_of_mul_lt_mul_left _ hn.le
  nlinarith

theorem not_a_pole (j c m : ℚ) (hc : c<0) (hm : 0<m)
    (hj : j+c*m=0) : 0<j := by nlinarith

theorem first_quotient (D s L : ℚ) (h : L*(D-s) = -s) :
    s*(L-1)=D*L := by linarith

theorem mass_lower (n l k : ℕ) (hk : 1 ≤ k) (h : l*k<n) :
    l<n := by
  have := Nat.mul_le_mul_left l hk
  simpa only [Nat.mul_one] using lt_of_le_of_lt this h

theorem descent (s t r u k : ℚ) (h : u=r-k*(t-s)) :
    u+k*t=r+k*s := by linarith

theorem increase (s t r u k a b : ℚ)
    (ha : a*r = -s) (hb : b*u = -t) (h : u=r-k*(t-s)) :
    (b-a)*u=(t-s)*(a*k-1) := by
  linear_combination hb - ha - a * h

theorem next_level (a b u k s t : ℚ)
    (hu : 0<u) (hst : s<t) (h : (b-a)*u=(t-s)*(a*k-1)) :
    a*k>1 ↔ b>a := by
  constructor
  · intro ht
    apply sub_pos.mp
    apply pos_of_mul_pos_left _ hu.le
    rw [h]
    exact mul_pos (sub_pos.mpr hst) (sub_pos.mpr ht)
  · intro ht
    apply sub_pos.mp
    apply pos_of_mul_pos_right _ (sub_nonneg.mpr hst.le)
    rw [← h]
    exact mul_pos (sub_pos.mpr ht) hu

theorem transmitted (a b u r k : ℚ) (h : u-k*b*u=r-k*a*r) :
    u*(k*b-1)=r*(k*a-1) := by linarith

theorem compare_levels (a b k j : ℚ) (h : a<b) (hkj : j ≤ k) :
    (j*a-1)*(k*b-1) ≤ (k*a-1)*(j*b-1) := by
  have := mul_nonneg (sub_nonneg.mpr h.le) (sub_nonneg.mpr hkj)
  nlinarith

theorem final_numerator (B l k S : ℤ) :
    B*(l-1)*(S*k-1)-(l*k-B)*(S*B-1)=(B-k)*(B*S-l) := by ring

theorem final_bound (B l k S : ℤ) (hk : k<B) (hh : l<B*S) :
    (l*k-B)*(S*B-1)<B*(l-1)*(S*k-1) := by
  have := mul_pos (sub_pos.mpr hk) (sub_pos.mpr hh)
  rw [← final_numerator B l k S] at this
  exact sub_pos.mp this

end Separation

#print axioms contact_gap
#print axioms face_difference
#print axioms slope_last
#print axioms face_bound
#print axioms edge_nonzero
#print axioms degree_gap
#print axioms same_prefix_absurd
#print axioms cross_step
#print axioms telescope
#print axioms all_sharp
#print axioms chain_step
#print axioms sign_bound
#print axioms sign_equal
#print axioms three_aux
#print axioms cancel_gcd
#print axioms three_divisors
#print axioms gcd_join
#print axioms three_gcd
#print axioms half_factor
#print axioms gcd_loss
#print axioms gcd_loss_pair
#print axioms marked_bound
#print axioms marked_one
#print axioms gcd_parity
#print axioms parity_step
#print axioms parity_scaled
#print axioms marked_parity
#print axioms marked_deficit
#print axioms two_genus
#print axioms split_mass
#print axioms branches
#print axioms cost_of_two
#print axioms order_two
#print axioms low_degree
#print axioms kernel_gap
#print axioms strict_half
#print axioms not_a_pole
#print axioms first_quotient
#print axioms mass_lower
#print axioms descent
#print axioms increase
#print axioms next_level
#print axioms transmitted
#print axioms compare_levels
#print axioms final_numerator
#print axioms final_bound

end BranchTrees
