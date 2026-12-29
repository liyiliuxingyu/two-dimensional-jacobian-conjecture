import Mathlib.Data.Fintype.Card
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Data.Finset.Card
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
namespace TerminalBlocks

theorem primitive_obstruction (p q m d b a : ℕ)
    (hp : q<p) (hq : 0<q) (hb : 1<b)
    (simple : b=1+p*a) (cycle : b ∣ m+d)
    (total : b ∣ q*m) (cop : Nat.Coprime d m) : False := by
  have cm : Nat.Coprime (m+d) m := by
    rw [Nat.add_comm]
    exact Nat.coprime_add_self_left.mpr cop
  have bq := Nat.le_of_dvd hq ((cm.of_dvd_left cycle).dvd_of_dvd_mul_right total)
  have ha : 1≤a := by
    by_contra h
    have : a=0 := by omega
    simp [this] at simple
    omega
  have hh := Nat.mul_le_mul_left p ha
  rw [Nat.mul_one] at hh
  omega

section Action

variable {Ω I B : Type*} (chart : Ω → I) (block : Ω → B)
variable (H K : Set (Ω → Ω))

def Respects (group : Set (Ω → Ω)) : Prop :=
  ∀ f ∈ group, ∀ x y, block x=block y → block (f x)=block (f y)

def Stable (group : Set (Ω → Ω)) (P : Ω → Prop) : Prop :=
  ∀ f ∈ group, ∀ x, P x → P (f x)

def Together (h k : Set (Ω → Ω)) : Prop :=
  ∀ P : Ω → Prop, Stable h P → Stable k P → (∃ x, P x) → ∀ x, P x

def Within (chart' : Ω → I) (h : Set (Ω → Ω)) : Prop :=
  ∀ x y, chart' x=chart' y → ∃ f ∈ h, f x=y

def Images (chart' : Ω → I) (block' : Ω → B) (i : I) : Set B :=
  {j | ∃ x, chart' x=i ∧ block' x=j}

theorem no_collapse
    (one : ∀ f ∈ H, ∀ x, chart (f x)=chart x)
    (two : ∀ i, ∃ x, chart x=i ∧ ∀ f ∈ K, f x=x)
    (hr : Respects block H) (kr : Respects block K)
    (trans : Together H K)
    (diff : ∃ x y, block x≠block y)
    (i : I) : ¬ (∀ x y, chart x=i → chart y=i → block x=block y) := by
  intro all
  obtain ⟨a,ha,fix⟩ := two i
  have sh : Stable H (fun x => block x=block a) := by
    intro f hf x hx
    exact (hr f hf x a hx).trans (all (f a) a ((one f hf a).trans ha) ha)
  have sk : Stable K (fun x => block x=block a) := by
    intro f hf x hx
    exact (kr f hf x a hx).trans (congrArg block (fix f hf))
  have same := trans _ sh sk ⟨a,rfl⟩
  obtain ⟨x,y,h⟩ := diff
  exact h ((same x).trans (same y).symm)

theorem intersection_unique
    (dichotomy : ∀ i, (∀ x y, chart x=i → chart y=i → block x=block y → x=y) ∨
                      (∀ x y, chart x=i → chart y=i → block x=block y))
    (proper : ∀ i, ¬ (∀ x y, chart x=i → chart y=i → block x=block y))
    (x y : Ω) (c : chart x=chart y) (b : block x=block y) : x=y :=
  (Or.resolve_right (dichotomy (chart y)) (proper (chart y))) x y c rfl b

theorem same_images
    (one : ∀ f ∈ H, ∀ x, chart (f x)=chart x)
    (hr : Respects block H) (inside : Within chart H)
    (x y : Ω) (h : block x=block y) :
    Images chart block (chart x)=Images chart block (chart y) := by
  have inc : ∀ p q, block p=block q →
      Images chart block (chart p) ⊆ Images chart block (chart q) := by
    intro p q bp j hj
    obtain ⟨a,ha,hj'⟩ := hj
    obtain ⟨f,hf,hfa⟩ := inside p a ha.symm
    refine ⟨f q,one f hf q,?_⟩
    rw [← hr f hf p q bp,hfa,hj']
  exact Set.Subset.antisymm (inc x y h) (inc y x h.symm)

open Finset
variable [Fintype Ω] [Fintype I] [DecidableEq B]

theorem block_divides (b : ℕ)
    (represented : ∀ i, ∃ x, chart x=i)
    (unique : ∀ x y, chart x=chart y → block x=block y → x=y)
    (same : ∀ x y, block x=block y →
      Images chart block (chart x)=Images chart block (chart y))
    (count : ∀ x, (univ.filter (fun y => block y=block x)).card=b) :
    b ∣ Fintype.card I := by
  classical
  let g := Images chart block
  let t := univ.image g
  have maps : Set.MapsTo g (↑(univ : Finset I)) (↑t) := by
    intro i hi
    exact mem_image_of_mem _ hi
  have hcard : ∀ v ∈ t, (univ.filter (fun i => g i=v)).card=b := by
    intro v hv
    obtain ⟨i,_,hi⟩ := mem_image.mp hv
    obtain ⟨x,hx⟩ := represented i
    have gx : g (chart x)=v := by rw [hx,hi]
    rw [← count x]
    symm
    apply card_bij (fun y _ => chart y)
    · intro y hy
      exact mem_filter.mpr ⟨mem_univ _,(same y x (mem_filter.mp hy).2).trans gx⟩
    · intro y hy z hz cy
      exact unique y z cy ((mem_filter.mp hy).2.trans (mem_filter.mp hz).2.symm)
    · intro k hk
      have gk : g k=g (chart x) := (mem_filter.mp hk).2.trans gx.symm
      have seen : block x ∈ g k := by
        rw [gk]
        exact ⟨x,rfl,rfl⟩
      obtain ⟨y,hy,byx⟩ := seen
      exact ⟨y, mem_filter.mpr ⟨mem_univ _,byx⟩,hy⟩
  have eq : Fintype.card I=t.card*b :=
    (card_eq_sum_card_fiberwise maps).trans (sum_const_nat hcard)
  exact ⟨t.card,eq.trans (Nat.mul_comm _ _)⟩

end Action

theorem crossing_estimate (m t n z b j s : ℤ) (hm : 6<m) (ht : 0<t) (hn : 0<n)
    (hb : b≤t) (mark : 2*z≤(m-3)*t-n)
    (genus : (2*m-5)*t-2*b≤j) (support : j≤3*z+s) :
    (m-5)*t+3*n≤2*s ∧ 0<s := by
  have h : (m-5)*t+3*n≤2*s := by linarith
  exact ⟨h, by linarith [mul_pos (show 0<m-5 by omega) ht]⟩

theorem rotation_bound (n r d j : ℤ) (hn : 0<n) (hr : 0<r)
    (upper : j≤r*d)
    (cases : (3*n+3)*r≤j ∨ (4*n+3)*r≤j ∨ (2*n+3)*r≤j) : 2*n+3≤d := by
  apply le_of_mul_le_mul_right _ hr
  rcases cases with h|h|h <;> linarith [mul_pos hn hr]

theorem companion_degree (r w u v : ℤ) (hr : 3<r) (hu : 0≤u)
    (h : (w-3)*u≤3*v)
    (far : u=0 → 3*r≤3*v)
    (hyp : w=3*r) : r≤u+v := by
  by_cases e : u=0
  · linarith [far e]
  · rw [hyp] at h
    nlinarith [mul_nonneg (show 0≤r by omega) (show 0≤u-1 by omega)]

theorem small_degree (r u v : ℤ) (hr : 3<r) (hu : 0≤u)
    (h : (r-3)*u≤3*v) (far : u=0 → r≤3*v) :
    r≤3*(u+v) ∧ 1<u+v := by
  have t : r≤3*(u+v) := by
    by_cases e : u=0
    · linarith [far e]
    · nlinarith [mul_nonneg (show 0≤r by omega) (show 0≤u-1 by omega)]
  omega

#print axioms primitive_obstruction
#print axioms no_collapse
#print axioms intersection_unique
#print axioms same_images
#print axioms block_divides
#print axioms crossing_estimate
#print axioms rotation_bound
#print axioms companion_degree
#print axioms small_degree

end TerminalBlocks
