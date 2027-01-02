import Mathlib.Algebra.Group.Basic
import Mathlib.Tactic.Group

namespace TwistAction

variable {G : Type*} [Group G]

-- A single Hurwitz step preserves the ordered product.
theorem move (a b : G) : (a*b*a⁻¹)*a=a*b := by group

theorem double_move (a b : G) :
    ((a*b*a⁻¹)*a*(a*b*a⁻¹)⁻¹, a*b*a⁻¹) =
      ((a*b)*a*(a*b)⁻¹,(a*b)*b*(a*b)⁻¹) := by
  apply Prod.ext <;> simp only <;> group

def turn (x : G) (r : G × G × G × G) : G × G × G × G :=
  (x*r.1*x⁻¹,x*r.2.1*x⁻¹,x*r.2.2.1*x⁻¹,x*r.2.2.2*x⁻¹)

def cycle (r : G × G × G × G) : G × G × G × G :=
  (r.1*r.2.1*r.1⁻¹,r.1*r.2.2.1*r.1⁻¹,r.1*r.2.2.2*r.1⁻¹,r.1)

theorem full_turn (a b c d : G) :
    cycle (cycle (cycle (cycle (a,b,c,d)))) =
      turn (a*b*c*d) (a,b,c,d) := by
  simp only [cycle,turn,Prod.mk.injEq]
  exact ⟨by group, by group, by group, by group⟩

theorem cube_turn (x a : G) (cub : x^3=1) :
    x^3*a*(x^3)⁻¹=a := by simp [cub]

theorem incompatible (x a : G) (cub : x^3=1)
    (inv : a*x*a⁻¹=x⁻¹) (non : x≠1)
    (m : ℕ) (rem : m%3=2) (fix : x^m*a*(x^m)⁻¹=a) : False := by
  have hc : x^m=x^2 := by
    calc
      x^m = x^(m%3+3*(m/3)) := by rw [Nat.mod_add_div]
      _ = x^2 := by rw [pow_add, pow_mul, cub, one_pow, rem, mul_one]
  rw [hc] at fix
  have h : x^2=x⁻¹ := by
    apply mul_right_cancel (b := x)
    rw [← pow_succ, cub, inv_mul_cancel]
  rw [h] at fix
  have com : a*x*a⁻¹=x := by
    calc
      a*x*a⁻¹ = x*(x⁻¹*a*(x⁻¹)⁻¹)*a⁻¹ := by group
      _ = x := by rw [fix]; group
  rw [inv] at com
  have hx : x^2=x := h.trans com
  apply non
  calc
    x = x^2*x⁻¹ := by group
    _ = 1 := by rw [hx,mul_inv_cancel]

#print axioms move
#print axioms double_move
#print axioms full_turn
#print axioms cube_turn
#print axioms incompatible

end TwistAction
