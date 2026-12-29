import Mathlib.Data.Fintype.Card

namespace TwoAnchors

variable {Ω : Type*}

def cube (P Q : Ω → Ω) (x : Ω) := Q (P (Q (P (Q (P x)))))

theorem matched (P Q : Ω → Ω) (a y b u : Ω)
    (pa : P a=u) (qu : Q u=y)
    (qb : Q (P y)=b) (pb : P b=y) (qy : Q y=a) :
    cube P Q a=a ∧ cube P Q y=y ∧ cube P Q b=b := by
  unfold cube
  simp only [pa,qu,qb,pb,qy,and_self]

theorem missing_in (P Q : Ω → Ω) (a y b : Ω)
    (pa : P a=b) (qb : Q b=y) (py : P y=y) (qy : Q y=a) :
    cube P Q a=y ∧ cube P Q y=a := by
  unfold cube
  simp only [pa,qb,py,qy,and_self]

theorem missing_out (P Q : Ω → Ω) (b v a : Ω)
    (pb : P b=v) (qv : Q v=v) (pv : P v=a) (qa : Q a=b) :
    cube P Q b=v ∧ cube P Q v=b := by
  unfold cube
  simp only [pb,qv,pv,qa,and_self]

def pairWord (K T : Ω → Ω) (x : Ω) := K (T (K (T x)))

theorem paired (K T : Ω → Ω) (b c d e : Ω)
    (kb : K b=d) (kd : K d=b) (kc : K c=e) (ke : K e=c)
    (tb : T b=b) (tc : T c=c) (td : T d=e) (te : T e=d) :
    pairWord K T b=c ∧ pairWord K T c=b ∧ pairWord K T d=e ∧ pairWord K T e=d := by
  unfold pairWord
  simp only [kb,kd,kc,ke,tb,tc,td,te,and_self]

theorem singleton (K T : Ω → Ω) (b d e : Ω)
    (kb : K b=d) (kd : K d=b) (ke : K e=e)
    (tb : T b=b) (td : T d=e) (te : T e=d) :
    let J := pairWord K T
    J (J b)=d ∧ J (J d)=e ∧ J (J e)=b := by
  simp only [pairWord,kb,kd,ke,tb,td,te,and_self]

def isolate (A B Y : Equiv.Perm Ω) (x : Ω) :=
  A (Y.symm (B (A.symm x)))

theorem original_row (A B Y : Equiv.Perm Ω) (a b y d e : Ω)
    (aa : A a=d) (ad : A d=e) (ae : A e=a) (ab : A b=b) (ay : A y=y)
    (bb : B b=d) (bd : B d=e) (be : B e=b) (ba : B a=a) (bY : B y=y)
    (yy : Y y=d) (yd : Y d=e) (ye : Y e=y) (ya : Y a=a) (yb : Y b=b) :
    isolate A B Y a=b ∧ isolate A B Y b=y ∧ isolate A B Y y=a ∧
      isolate A B Y d=d ∧ isolate A B Y e=e := by
  have inv (f : Equiv.Perm Ω) (x z : Ω) (h : f x=z) : f.symm z=x :=
    f.symm_apply_eq.mpr h.symm
  unfold isolate
  simp only [inv A _ _ aa, inv A _ _ ad, inv A _ _ ae, inv A _ _ ab, inv A _ _ ay,
    inv Y _ _ yy, inv Y _ _ yd, inv Y _ _ ye, inv Y _ _ ya, inv Y _ _ yb,
    bb,bd,be,ba,bY,aa,ad,ae,ab,ay,and_self]

theorem final_swap (K W : Equiv.Perm Ω) (d e a : Ω)
    (kd : K d=e) (ke : K e=d) (ka : K a=a)
    (wd : W d=e) (we : W e=a) (wa : W a=d) :
    let J := fun x => K (W (K.symm (W.symm x)))
    J d=e ∧ J e=a ∧ J a=d := by
  have inv (f : Equiv.Perm Ω) (x z : Ω) (h : f x=z) : f.symm z=x :=
    f.symm_apply_eq.mpr h.symm
  simp only [inv K _ _ kd, inv K _ _ ke, inv K _ _ ka,
    inv W _ _ wd, inv W _ _ we, inv W _ _ wa, wd,we,wa,kd,ke,ka,and_self]

#print axioms matched
#print axioms missing_in
#print axioms missing_out
#print axioms paired
#print axioms singleton
#print axioms original_row
#print axioms final_swap

end TwoAnchors
