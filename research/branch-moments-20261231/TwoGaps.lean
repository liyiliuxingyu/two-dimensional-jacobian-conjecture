import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace TwoGaps
set_option maxHeartbeats 1200000

structure Range (j z s n : ℤ) : Prop where
  zpos : 3 ≤ z
  start : z + 3 ≤ j
  finish : j ≤ 2*z
  center : s = j+z
  extra : n = 4*z+2-j
  apart : n ≠ s

structure Factor (j z s n d h : ℤ) where
  hit : ℤ → Prop
  bottom : hit 0
  top : hit d
  next : hit h
  pos : 0 < h
  gap : j ≤ d-h
  bound : ∀ k, hit k → 0 ≤ k ∧ (k=d ∨ k≤h)
  short : ∀ k, hit k → 0<k → k≤3*z → k=s ∨ k=n
  rot : ∀ l : ℤ, 1<l → l ∣ s → ∃ k, hit k ∧ ¬ l ∣ k

variable {j z s n m q h t : ℤ}

def absent (s n k : ℤ) : Prop :=
  0<k ∧ k≠n ∧ k≠s ∧ k≠2*s ∧ k≠3*s ∧ k≠4*s

structure Pair (A : Factor j z s n m h) (B : Factor j z s n q t) : Prop where
  bounds : Range j z s n
  total : m+q=4*s
  split : ¬ (A.hit n ∧ B.hit n)
  extra : ∀ i k, A.hit i → B.hit k → absent s n (i+k) →
    ∃ r u, A.hit r ∧ B.hit u ∧ r+u=i+k ∧ r≠i

variable (A : Factor j z s n m h) (B : Factor j z s n q t)

theorem swap (P : Pair A B) : Pair B A := by
  refine ⟨P.bounds,by have := P.total; omega,fun hs => P.split hs.symm,?_⟩
  intro i k hi hk he
  rw [add_comm] at he
  obtain ⟨r,u,hr,hu,eq,ne⟩ := P.extra k i hk hi he
  exact ⟨u,r,hu,hr,by omega,by omega⟩

theorem long (A : Factor j z s n m h) (R : Range j z s n) : 3*z<m := by
  obtain ⟨hz,hj,hf,hs,hn,_⟩ := R
  have a := A.pos
  have b := A.gap
  by_contra he
  have c := A.short h A.next a (by omega)
  have d := A.short m A.top (by omega) (by omega)
  omega

theorem low (k : ℤ) (hk : A.hit k) :
    k=0 ∨ k=s ∨ k=n ∨ 3*z<k := by
  have c := A.bound k hk
  by_cases he : 0<k ∧ k≤3*z
  · have f := A.short k hk he.1 he.2
    omega
  omega

theorem firstDrop (P : Pair A B) (ha : m-h<s) : q-t≤m-h := by
  have e := P.total
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have a := A.gap
  have b := B.gap
  obtain ⟨i,k,hi,hk,eq,ne⟩ := P.extra h q A.next B.top (by unfold absent; omega)
  have hl := A.bound i hi
  have hu := B.bound k hk
  omega

theorem early (P : Pair A B) (k : ℤ) (hk : B.hit k)
    (h1 : s<k) (h2 : n<k) (h3 : k<2*s) (h4 : k<s+n) : A.hit k := by
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  obtain ⟨i,u,hi,hu,eq,ne⟩ := P.extra 0 k A.bottom hk (by unfold absent; omega)
  have a := low A i hi
  have b := low B u hu
  have ex : i≠n ∨ u≠n := by
    by_contra! e
    apply P.split
    exact ⟨e.1 ▸ hi,e.2 ▸ hu⟩
  have e : i=k := by omega
  exact e ▸ hi

theorem secondDrop (P : Pair A B) (ha : m-h<s) (he : q-t=m-h)
    (hh : s≤h) (hm : m≤2*s) : B.hit (q-2*(m-h)) := by
  have e := P.total
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have a := A.gap
  obtain ⟨i,k,hi,hk,eq,ne⟩ := P.extra h t A.next B.next (by unfold absent; omega)
  have bi := A.bound i hi
  have bk := B.bound k hk
  have li := low A i hi
  have ek : k=q-2*(m-h) := by omega
  exact ek ▸ hk

theorem regularImpossible (R : Range j z s n) (hu : ¬ A.hit n)
    (hsmall : h≤s) (hm : m=2*s) : False := by
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := R
  obtain ⟨k,hk,bad⟩ := A.rot s (by omega) (dvd_refl s)
  have b := A.bound k hk
  have d := low A k hk
  have ne : k≠n := by intro e; exact hu (e ▸ hk)
  have opt : k=0 ∨ k=s ∨ k=2*s := by omega
  rcases opt with e|e|e
  · exact bad ⟨0,by omega⟩
  · exact bad ⟨1,by omega⟩
  · exact bad ⟨2,by omega⟩

theorem unequal (P : Pair A B) (hm : m=2*s) : False := by
  have eq := P.total
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have a := A.gap
  by_cases e : m-h<s
  · have ht := firstDrop A B P e
    have hh := firstDrop B A (swap A B P) (by omega)
    have hv := secondDrop A B P e (by omega) (by omega) (by omega)
    have h2 := low B _ hv
    omega
  · have ht : t≤s := by
      by_contra he
      have hh := firstDrop B A (swap A B P) (by omega)
      omega
    by_cases hnA : A.hit n
    · exact regularImpossible B P.bounds (fun hb => P.split ⟨hnA,hb⟩) ht (by omega)
    · exact regularImpossible A P.bounds hnA (by omega) hm

def middle (A : Factor j z s n m h) (B : Factor j z s n q t) : Prop :=
  ∃ i k, A.hit i ∧ B.hit k ∧ i+k=2*s

theorem lower (P : Pair A B) (mid : middle A B) (hm : m<2*s) : s≤h := by
  have eq := P.total
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have a := A.gap
  have b := B.gap
  by_contra he
  have lx := low A h A.next
  have hp := A.pos
  have de : h=n := by omega
  obtain ⟨i,k,hi,hk,ek⟩ := mid
  have bi := A.bound i hi
  have bk := B.bound k hk
  have li := low A i hi
  have lk := low B k hk
  have val : k=2*s-n := by omega
  have hi' := early A B P k hk (by omega) (by omega) (by omega) (by omega)
  have b' := A.bound k hi'
  omega

theorem forced (P : Pair A B) (mid : middle A B) (hm : m≤q) :
    h=s ∧ t=m ∧ 3*(m-h)=2*s ∧ 3*m=5*s ∧ 3*q=7*s ∧ m<s+n := by
  have eq := P.total
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have a := A.gap
  have hne : m≠2*s := unequal A B P
  have sm : m<2*s := by omega
  have hh := lower A B P mid sm
  have ha : m-h<s := by omega
  have ht := firstDrop A B P ha
  have hb := firstDrop B A (swap A B P) (by omega)
  have hv := secondDrop A B P ha (by omega) hh (by omega)
  have hlow := low B _ hv
  have he : q-2*(m-h)=s ∨ q-2*(m-h)=n := by omega
  have hi : s<t ∧ n<t ∧ t<2*s ∧ t<s+n := by omega
  have ha' := early A B P t B.next hi.1 hi.2.1 hi.2.2.1 hi.2.2.2
  have hh' := A.bound _ ha'
  have hnn : h≠n ∨ q-2*(m-h)≠n := by
    by_contra! h0
    exact P.split ⟨h0.1 ▸ A.next,h0.2 ▸ hv⟩
  omega

theorem gridImpossible (R : Range j z s n) (u : ℤ)
    (hs : 3*u=s)
    (hg : ∀ k, A.hit k → k=0 ∨ k=s ∨ 3*k=5*s ∨ 3*k=7*s) : False := by
  obtain ⟨hz,hj,_,e,_,_⟩ := R
  obtain ⟨k,hk,hno⟩ := A.rot u (by omega) ⟨3,by omega⟩
  rcases hg k hk with v|v|v|v
  · exact hno ⟨0,by omega⟩
  · exact hno ⟨3,by omega⟩
  · exact hno ⟨5,by omega⟩
  · exact hno ⟨7,by omega⟩

theorem noPair (P : Pair A B) (mid : middle A B) (hm : m≤q) : False := by
  obtain ⟨hh,ht,he,hm3,hq3,less⟩ := forced A B P mid hm
  obtain ⟨hz,hj,hf,hs,hn,hd⟩ := P.bounds
  have grd : 3*(s-(m-h))=s := by omega
  by_cases e : A.hit n
  · have hnB : ¬ B.hit n := fun v => P.split ⟨e,v⟩
    apply gridImpossible B P.bounds _ grd
    intro k hk
    have b := B.bound k hk
    have d := low B k hk
    have ne : k≠n := fun e => hnB (e ▸ hk)
    by_cases high : s<k ∧ n<k ∧ k<m
    · have hv := early A B P k hk high.1 high.2.1 (by omega) (by omega)
      have bv := A.bound k hv
      omega
    omega
  · apply gridImpossible A P.bounds _ grd
    intro k hk
    have b := A.bound k hk
    have d := low A k hk
    have ne : k≠n := fun v => e (v ▸ hk)
    omega

#print axioms swap
#print axioms long
#print axioms low
#print axioms firstDrop
#print axioms early
#print axioms secondDrop
#print axioms regularImpossible
#print axioms unequal
#print axioms lower
#print axioms forced
#print axioms gridImpossible
#print axioms noPair

end TwoGaps
