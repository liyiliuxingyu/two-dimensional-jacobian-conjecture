import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.RingTheory.Polynomial.Basic

open Polynomial

namespace LayerKernel

variable {K : Type*} [Field K]

noncomputable def H (u v : K) (A D U V : K[X]) : K[X] :=
  C u*A*V-C v*D*U

noncomputable def J (u v z : K) (A D U V : K[X]) : K[X] :=
  C u*A*derivative V-C (v-z)*derivative A*V+
  C (u-z)*U*derivative D-C v*derivative U*D

noncomputable def W (u L : K) (A h : K[X]) : K[X] :=
  C L * derivative A * h - C u*A*derivative h

theorem derivativeH (u v z : K) (A D U V : K[X]) :
    derivative (H u v A D U V) =
    J u v z A D U V + C (u+v-z)*(derivative A*V-derivative D*U) := by
  simp only [H, J, derivative_mul, derivative_C, map_add, map_sub]
  ring

theorem recoverU (u v z : K) (A D U V : K[X]) :
    W u (u+v-z) A (H u v A D U V) + C u*A*J u v z A D U V =
    C (u+v-z)*(C u*A*derivative D-C v*derivative A*D)*U := by
  unfold W
  rw [derivativeH u v z]
  unfold H
  ring

theorem recoverV (u v z : K) (A D U V : K[X]) :
    W v (u+v-z) D (H u v A D U V) + C v*D*J u v z A D U V =
    C (u+v-z)*(C u*A*derivative D-C v*derivative A*D)*V := by
  unfold W
  rw [derivativeH u v z]
  unfold H
  ring

theorem recombine (u v L : K) (A D h : K[X]) :
    H u v A D (W u L A h) (W v L D h) =
    C L*(C u*A*derivative D-C v*derivative A*D)*h := by
  unfold H W
  ring

theorem secondIdentity (u v L : K) (A D h : K[X]) :
    derivative A * W v L D h - derivative D * W u L A h =
    (C u*A*derivative D-C v*derivative A*D)*derivative h := by
  unfold W
  ring

theorem pairBack (u v L : K) (A D h U V : K[X])
    (d : C u*A*derivative D-C v*derivative A*D ≠ 0) (s : L ≠ 0)
    (p : C L*(C u*A*derivative D-C v*derivative A*D)*U=W u L A h)
    (q : C L*(C u*A*derivative D-C v*derivative A*D)*V=W v L D h) :
    H u v A D U V = h := by
  apply mul_left_cancel₀ (mul_ne_zero (C_ne_zero.mpr s) d)
  rw [←recombine u v L A D h]
  unfold H
  rw [←p,←q]
  ring

theorem kernelBack (u v z : K) (A D h U V : K[X])
    (d : C u*A*derivative D-C v*derivative A*D ≠ 0) (s : u+v-z ≠ 0)
    (p : C (u+v-z)*(C u*A*derivative D-C v*derivative A*D)*U=W u (u+v-z) A h)
    (q : C (u+v-z)*(C u*A*derivative D-C v*derivative A*D)*V=W v (u+v-z) D h) :
    J u v z A D U V = 0 := by
  have h₁ := derivativeH u v z A D U V
  rw [pairBack u v (u+v-z) A D h U V d s p q] at h₁
  have h₂ := secondIdentity u v (u+v-z) A D h
  rw [←p,←q] at h₂
  apply mul_left_cancel₀ d
  linear_combination -(C u*A*derivative D-C v*derivative A*D)*h₁-h₂

theorem kernelZero (u v z : K) (A D U V : K[X])
    (d : C u*A*derivative D-C v*derivative A*D ≠ 0) (s : u+v-z ≠ 0)
    (j : J u v z A D U V = 0) (h : H u v A D U V = 0) : U=0 ∧ V=0 := by
  have a := recoverU u v z A D U V
  have b := recoverV u v z A D U V
  have c := mul_ne_zero (C_ne_zero.mpr s) d
  rw [h,j] at a b
  unfold W at a b
  simp only [map_zero, mul_zero, sub_zero, add_zero] at a b
  exact ⟨(mul_eq_zero.mp a.symm).resolve_left c, (mul_eq_zero.mp b.symm).resolve_left c⟩

theorem ordinaryTerm (u i j n r L : ℤ) (e : r=3*L-n*j) :
    L*(3*u-n*i)-u*r=n*(u*j-L*i) := by rw [e]; ring

theorem pairCount (m b n t : ℤ) (hm : 3*m=1+n*t) (hb : 3*b=1+n*(t-3)) :
    3*(m+b)=2+n*(2*t-3) := by linear_combination hm+hb

theorem highSlots (u m n i q d : ℤ) (e : 3*u=1+n*m)
    (f : 3*i=n*q+d) : 3*(u-i)=1+n*(m-q)-d := by
  linear_combination e-f

theorem lowIndex (u v i n N : ℤ) (e : 3*(u+v)=2+n*N) :
    3*(u+v-i)-1=1+n*N-3*i := by linear_combination e

theorem ceiling (u v i r : ℤ) (hi : 1 ≤ i)
    (h : r≤3*(u+v-i)) : r+1 ≤ 3*u+3*v-2 := by omega

#print axioms derivativeH
#print axioms recoverU
#print axioms recoverV
#print axioms recombine
#print axioms secondIdentity
#print axioms pairBack
#print axioms kernelBack
#print axioms kernelZero
#print axioms ordinaryTerm
#print axioms pairCount
#print axioms highSlots
#print axioms lowIndex
#print axioms ceiling

end LayerKernel
