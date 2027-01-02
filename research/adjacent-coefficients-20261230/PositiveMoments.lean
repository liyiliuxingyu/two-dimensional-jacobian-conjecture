import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Field.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
open Finset


namespace PositiveMoments

set_option maxHeartbeats 1400000

variable {K : Type*} [Field K]

def recur (u b : ℕ → K) := ∀ n, b (n+1) = ∑ i ∈ range (n+1), b (n-i)*u i
def sh (u : ℕ → K) := fun n => u (n+1)
def mid (b u : ℕ → K) (i j : ℕ) := ∑ k ∈ range (i+1), b (i-k)*u (k+j)
def gram (b u : ℕ → K) (i j : ℕ) := ∑ k ∈ range (j+1), b (j-k)*mid b u i k

variable {b u : ℕ → K}

theorem start (h : recur u b) (i : ℕ) : mid b u i 0=b (i+1) := by
  simp only [mid, Nat.add_zero, ← h i]

theorem along (b u : ℕ → K) (i j : ℕ) :
    mid b u (i+1) j=mid b u i (j+1)+b (i+1)*u j := by
  unfold mid
  rw [sum_range_succ',Nat.sub_zero,Nat.zero_add]
  congr 1
  apply sum_congr rfl
  intro k _
  rw [show i+1-(k+1)=i-k by omega, show k+1+j=k+(j+1) by omega]

theorem gramStep (h : recur u b) (i j : ℕ) :
    gram b u (i+1) j=gram b u i (j+1) := by
  unfold gram
  simp only [along,mul_add,sum_add_distrib]
  rw [sum_range_succ' (fun k => b (j+1-k)*mid b u i k),Nat.sub_zero,start h]
  congr 1
  · apply sum_congr rfl
    intro k _
    rw [show j+1-(k+1)=j-k by omega]
  · rw [mul_comm (b (j+1)), h j, mul_sum]
    apply sum_congr rfl
    intro k _
    ring

theorem shiftGram (h0 : b 0=1) (h : recur u b) (i j : ℕ) :
    gram b u i j = b (i+j+1) := by
  induction i generalizing j with
  | zero =>
    unfold gram
    rw [Nat.zero_add,h j]
    apply sum_congr rfl
    intro k _
    simp [mid,h0]
  | succ i ih =>
    rw [gramStep h,ih,show i+(j+1)=i+1+j by omega]

theorem baseGram (h0 : b 0=1) (h : recur u b) (i j : ℕ) :
    b (i+1+(j+1)) = b (i+1)*b (j+1) + gram b (sh u) i j := by
  have hx : ∀ k,mid b u (i+1) k = mid b (sh u) i k+b (i+1)*u k := by
    intro k
    rw [along]
    simp only [mid,sh,Nat.add_assoc]
  rw [← Nat.add_assoc,← shiftGram h0 h (i+1) j]
  unfold gram
  simp only [hx,mul_add,sum_add_distrib]
  rw [add_comm]
  congr 1
  rw [h j, mul_sum]
  apply sum_congr rfl
  intro k _
  ring

def nz (n : ℕ) (x : ℕ → K) := ∃ i<n, x i ≠ 0
def form (n : ℕ) (m : ℕ → ℕ → K) (x : ℕ → K) :=
  ∑ i ∈ range n, ∑ j ∈ range n, x i * x j * m i j
def pos [LinearOrder K] (n : ℕ) (m : ℕ → ℕ → K) := ∀ x, nz n x → 0 < form n m x
def han (u : ℕ → K) := fun i j => u (i+j)
def tr (b : ℕ → K) (i k : ℕ) := if k≤i then b (i-k) else 0
def vec (n : ℕ) (b x : ℕ → K) := fun k => ∑ i ∈ range n, x i * tr b i k

theorem vec_nz (h0 : b 0=1) {n : ℕ} (x : ℕ → K) (hx : nz n x) :
    nz n (vec n b x) := by
  induction n with
  | zero => obtain ⟨i,hi,_⟩ := hx; omega
  | succ n ih =>
    by_cases h : x n=0
    · obtain ⟨i,hi,he⟩ := hx
      have hne : i≠n := by intro hi'; rw [hi',h] at he; contradiction
      obtain ⟨k,hk,hu⟩ := ih ⟨i,by omega,he⟩
      exact ⟨k,by omega,by simpa [vec,sum_range_succ,h] using hu⟩
    · refine ⟨n,by omega,?_⟩
      unfold vec
      rw [sum_range_succ,sum_eq_zero]
      · simpa [tr,h0] using h
      · intro i hi
        have hn := mem_range.mp hi
        simp [tr,show ¬n≤i by omega]

theorem padded (b v : ℕ → K) {n i : ℕ} (hi : i<n) :
    ∑ k ∈ range n, tr b i k * v k = ∑ k ∈ range (i+1), b (i-k)*v k := by
  have h : range (i+1) ⊆ range n := range_mono hi
  rw [← sum_subset h (f:=fun k=>tr b i k*v k) (by
    intro k _ hk
    simp [tr,show ¬k≤i by simpa [Nat.lt_succ_iff] using hk])]
  apply sum_congr rfl
  intro k hk
  simp [tr, Nat.le_of_lt_succ (mem_range.mp hk)]

theorem fullGram (b u : ℕ → K) {n i j : ℕ} (hi : i<n) (hj : j<n) :
    gram b u i j = ∑ l ∈ range n, tr b j l * (∑ k ∈ range n, tr b i k * u (k+l)) := by
  rw [padded b (fun l=> ∑ k ∈ range n, tr b i k * u (k+l)) hj]
  apply sum_congr rfl
  intro l _
  rw [padded b (fun k=>u (k+l)) hi]
  rfl

theorem gramForm (n : ℕ) (b u x : ℕ → K) :
    form n (gram b u) x = form n (han u) (vec n b x) := by
  have hf : ∀ i<n, ∀ l, ∑ k ∈ range n, tr b i k * u (k+l) = mid b u i l := by
    intro i hi l
    exact padded b (fun k=>u (k+l)) hi
  unfold form
  calc
    _ = ∑ i ∈ range n, ∑ l ∈ range n, vec n b x l * x i * mid b u i l := by
      apply sum_congr rfl
      intro i hi
      have hu : ∀ j<n, gram b u i j = ∑ l ∈ range n, tr b j l * mid b u i l := by
        intro j hj
        rw [fullGram b u (mem_range.mp hi) hj]
        simp only [hf i (mem_range.mp hi)]
      simp only [vec, sum_mul]
      rw [sum_comm (s:=range n) (t:=range n) (f:=fun l j=>x j*tr b j l*x i*mid b u i l)]
      apply sum_congr rfl
      intro j hj
      rw [hu _ (mem_range.mp hj),mul_sum]
      apply sum_congr rfl
      intro l _
      ring
    _ = _ := by
      rw [sum_comm,sum_comm (f:=fun i j => vec n b x i * vec n b x j * han u i j)]
      apply sum_congr rfl
      intro l _
      calc
        _ = ∑ i ∈ range n, ∑ k ∈ range n, vec n b x l*x i*(tr b i k * u (k+l)) := by
          apply sum_congr rfl
          intro i hi
          rw [← hf i (mem_range.mp hi),mul_sum]
        _ = _ := by
          rw [sum_comm]
          apply sum_congr rfl
          intro k _
          change _ = (∑ i ∈ range n, x i * tr b i k)*vec n b x l*u (k+l)
          rw [sum_mul,sum_mul]
          apply sum_congr rfl
          intro i _
          ring

theorem block (h0 : b 0=1) (h : recur u b) (n : ℕ) (x : ℕ → K) :
    form (n+1) (han b) x =
     (∑ i ∈ range (n+1), x i*b i)^2 + form n (gram b (sh u)) (sh x) := by
  have rank : (∑ i ∈ range (n+1), x i*b i)^2 =
      ∑ i ∈ range (n+1), ∑ j ∈ range (n+1),x i*x j*(b i*b j) := by
    rw [sq,sum_mul]
    apply sum_congr rfl
    intro i _
    rw [mul_sum]
    apply sum_congr rfl
    intro j _
    ring
  rw [rank]
  unfold form han
  simp only [sum_range_succ',Nat.zero_add,Nat.add_zero,h0,mul_one,one_mul]
  simp only [baseGram h0 h, mul_add,sum_add_distrib]
  simp only [sh]
  ac_rfl

theorem zero_form {n : ℕ} {x : ℕ → K} (hx : ¬ nz n x) (m : ℕ → ℕ → K) :
    form n m x=0 := by
  unfold form
  apply sum_eq_zero
  intro i hi
  have hh : x i=0 := by by_contra h; exact hx ⟨i,mem_range.mp hi,h⟩
  simp [hh]

variable [LinearOrder K]

theorem transfer (h0 : b 0=1) {n : ℕ} (hp : pos n (han u)) :
    pos n (gram b u) := by
  intro x hx
  rw [gramForm]
  exact hp _ (vec_nz h0 x hx)

theorem forward (h0 : b 0=1) (h : recur u b) {n : ℕ} (hp : pos n (han u)) :
    pos n (han (sh b)) := by
  have he : gram b u = han (sh b) := by funext i j; exact shiftGram h0 h i j
  rw [← he]
  exact transfer h0 hp

variable [IsStrictOrderedRing K]

theorem back (h0 : b 0=1) (h : recur u b) {n : ℕ} (hp : pos n (han (sh u))) :
    pos (n+1) (han b) := by
  intro x hx
  rw [block h0 h]
  by_cases hn : nz n (sh x)
  · exact add_pos_of_nonneg_of_pos (sq_nonneg _) (transfer h0 hp _ hn)
  · have hz : ∀ i<n, x (i+1) = 0 := by
      intro i hi
      by_contra he
      exact hn ⟨i,hi,he⟩
    have hv : x 0 ≠ 0 := by
      obtain ⟨i,hi,he⟩ := hx
      cases i with
      | zero => exact he
      | succ i => exact (he (hz i (by omega))).elim
    rw [zero_form hn,add_zero,sum_range_succ',h0,mul_one,
      sum_eq_zero (by intro i hi; rw [hz i (mem_range.mp hi),zero_mul]),zero_add]
    exact sq_pos_of_ne_zero hv

def divide (q : K) (m : ℕ → ℕ → K) :=
  fun (i j : ℕ) => m i j / (q+2*((i:K)+j))

theorem kernel (q i j r x y w : K) (hq : 0<q) (hi : 0≤i) (hj : 0≤j) (hr : 0≤r) :
    x*y*(w/(q+2*(i+j))) =
      (q+4*r)*(x/(q+2*(i+r))*(y/(q+2*(j+r)))*w) +
      (x/(q+2*(i+r))*(2*i-2*r))*(y/(q+2*(j+r))*(2*j-2*r))*(w/(q+2*(i+j))) := by
  have hi' : 0<q+2*(i+r) := by positivity
  have hj' : 0<q+2*(j+r) := by positivity
  have hk' : 0<q+2*(i+j) := by positivity
  field_simp
  ring

theorem weightPos (n : ℕ) (m : ℕ → ℕ → K) (hm : pos n m) (q : K) (hq : 0<q)
    (h : ℕ) (x : ℕ → K) (hx : nz n x) (hs : ∀ i<n,h≤i → x i=0) :
    0 < form n (divide q m) x := by
  induction h generalizing x with
  | zero =>
    obtain ⟨i,hi,he⟩ := hx
    exact (he (hs i hi (Nat.zero_le i))).elim
  | succ h ih =>
    let y := fun i : ℕ => x i/(q+2*((i:K)+h))
    let z := fun i : ℕ => y i*(2*(i:K)-2*h)
    have hy : nz n y := by
      obtain ⟨i,hi,he⟩ := hx
      exact ⟨i,hi,div_ne_zero he (by positivity)⟩
    have hz : ∀ i<n, h≤i → z i=0 := by
      intro i hi hh
      by_cases h0 : h=i
      · subst i
        simp [z]
      · simp [z,y,hs i hi (by omega)]
    have hf : form n (divide q m) x =
        (q+4*h) * form n m y + form n (divide q m) z := by
      unfold form
      rw [mul_sum, ← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro j _
      exact kernel q i j h (x i) (x j) (m i j) hq (by positivity) (by positivity) (by positivity)
    rw [hf]
    apply add_pos_of_pos_of_nonneg (mul_pos (by positivity) (hm y hy))
    by_cases h' : nz n z
    · exact (ih z h' hz).le
    · rw [zero_form h']

theorem normalized (n : ℕ) {m : ℕ → ℕ → K} (hm : pos n m) (q : K)
    (hq : 0<q) : pos n (divide q m) := by
  intro x hx
  exact weightPos n m hm q hq n x hx (by intro i hi h; omega)

theorem both (h0 : b 0=1) (h : recur u b)
    (hu : ∀ i, u i=b i/(2*(i:K)+1)) (n : ℕ) :
    pos n (han b) ∧ pos n (han u) ∧ pos n (han (sh b)) ∧ pos n (han (sh u)) := by
  have hu0 : han u = divide 1 (han b) := by
    funext i j
    simp only [han,divide,hu,Nat.cast_add]
    rw [add_comm _ (1:K)]
  have hu1 : han (sh u) = divide 3 (han (sh b)) := by
    funext i j
    simp only [han,divide,sh,hu,Nat.cast_add,Nat.cast_one]
    ring
  induction n with
  | zero =>
    have hbase : ∀ m : ℕ → ℕ → K, pos 0 m := by
      rintro m x ⟨i,hx,_⟩
      omega
    exact ⟨hbase _,hbase _,hbase _,hbase _⟩
  | succ n ih =>
    have h1 := back h0 h ih.2.2.2
    have h2 : pos (n+1) (han u) := by
      rw [hu0]
      exact normalized _ h1 1 (by positivity)
    have h3 := forward h0 h h2
    refine ⟨h1,h2,h3,?_⟩
    rw [hu1]
    exact normalized _ h3 3 (by positivity)

def lag (s : ℕ) (b : ℕ → K) := fun n => b (n+s)

omit [IsStrictOrderedRing K] in
theorem tail (n : ℕ) (f : ℕ → K) (hp : pos (n+1) (han f)) :
    pos n (han (lag 2 f)) := by
  intro x hx
  let z := fun i : ℕ => if i=0 then (0:K) else x (i-1)
  have h : nz (n+1) z := by
    obtain ⟨i,hi,he⟩ := hx
    exact ⟨i+1,by omega,by simpa [z] using he⟩
  have hz := hp z h
  have he : form (n+1) (han f) z = form n (han (lag 2 f)) x := by
    simp only [form,han,lag,sum_range_succ',z,ite_true,Nat.succ_ne_zero,
      ite_false,Nat.add_sub_cancel,zero_mul,mul_zero,sum_const_zero,add_zero]
    apply sum_congr rfl
    intro i _
    apply sum_congr rfl
    intro j _
    rw [show i+1+(j+1)=i+j+2 by omega]
  rw [he] at hz
  exact hz

theorem everyShift (h0 : b 0=1) (h : recur u b)
    (hu : ∀ i, u i=b i/(2*(i:K)+1)) (s n : ℕ) :
    pos n (han (lag s b)) ∧ pos n (han (lag s u)) := by
  induction s using Nat.strong_induction_on generalizing n with
  | ind s ih =>
    match s with
    | 0 => exact ⟨(both h0 h hu n).1,(both h0 h hu n).2.1⟩
    | 1 => exact (both h0 h hu n).2.2
    | s+2 =>
      obtain ⟨hb,hs⟩ := ih s (by omega) (n+1)
      have h1 : lag (s+2) b = lag 2 (lag s b) := by
        funext i
        unfold lag
        rw [show i+(s+2)=i+2+s by omega]
      have h2 : lag (s+2) u = lag 2 (lag s u) := by
        funext i
        unfold lag
        rw [show i+(s+2)=i+2+s by omega]
      rw [h1,h2]
      exact ⟨tail n _ hb, tail n _ hs⟩

omit [IsStrictOrderedRing K] in
theorem rows_nonzero (n : ℕ) (m : ℕ → ℕ → K) (h : pos n m) (x : ℕ → K)
    (hx : nz n x) : ∃ i<n, (∑ j ∈ range n, x j*m i j) ≠ 0 := by
  by_contra! hz
  have hq : form n m x=0 := by
    unfold form
    apply sum_eq_zero
    intro i hi
    simp only [mul_assoc,← mul_sum,hz i (mem_range.mp hi),mul_zero]
  exact (h x hx).ne' hq

theorem noShort (h0 : b 0=1) (h : recur u b)
    (hu : ∀ i, u i=b i/(2*(i:K)+1)) (s n : ℕ) (x : ℕ → K)
    (hx : nz n x) : ∃ i<n, (∑ j ∈ range n, x j*u (s+i+j)) ≠ 0 := by
  obtain ⟨i,hi,he⟩ := rows_nonzero n _ (everyShift h0 h hu s n).2 x hx
  refine ⟨i,hi,?_⟩
  simp only [han,lag] at he
  convert he using 1
  apply sum_congr rfl
  intro j _
  rw [show s+i+j=i+j+s by omega]

#print axioms start
#print axioms along
#print axioms gramStep
#print axioms shiftGram
#print axioms baseGram
#print axioms vec_nz
#print axioms padded
#print axioms fullGram
#print axioms gramForm
#print axioms block
#print axioms zero_form
#print axioms transfer
#print axioms forward
#print axioms back
#print axioms kernel
#print axioms weightPos
#print axioms normalized
#print axioms both
#print axioms tail
#print axioms everyShift
#print axioms rows_nonzero
#print axioms noShort

end PositiveMoments
