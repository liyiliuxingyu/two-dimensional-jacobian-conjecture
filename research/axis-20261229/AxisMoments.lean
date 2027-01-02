import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

namespace AxisMoments

variable {K : Type*} [CommRing K]

theorem moment_step (l t : K) :
    let a := t*(6*l*t^2-6*l-4*t^2+11)
    let b := 3*l*t^2-3*l+3*t^2+4
    let c := 7*t
    let d := -3*l*t^2+3*l+t^2+6
    let e := -t*(6*l*t^2-6*l+8*t^2-15)
    (3*l-7)*c = 2*t*(3*l-2)*b-3*(l+1)*a ∧
    (3*l-4)*d = 2*t*(3*l+1)*c-3*(l+2)*b ∧
    (3*l-1)*e = 2*t*(3*l+4)*d-3*(l+3)*c := by
  dsimp only
  constructor
  · ring
  · constructor <;> ring

theorem elimination (l t h : K) :
    let m0 := t*(6*l*t^2-6*l-4*t^2+11)
    let m1 := 3*l*t^2-3*l+3*t^2+4
    let m2 := 7*t
    let m3 := -3*l*t^2+3*l+t^2+6
    let m4 := -t*(6*l*t^2-6*l+8*t^2-15)
    let p := -2*(h^2-2*t*h+1)-l*((4*t^2-2)*h^2-4*t*h+2)
    let q := l*(2*t*(h^2+1)-4*h)
    let a := -h*p
    let b := p-h*q
    let f := 6*l*(t^2-1)*(2*t*h^3-3*h^2+1)+(4*t^3-2*t)*h^3+
              (3-9*t^2)*h^2+6*t*h+t^2-3
    20*(t^2-1)*(-h^3*m0+3*h^2*m1-3*h*m2+m3)-
      9*(a*m0+(b-2*t*a)*m1+(q-2*t*b+a)*m2+(b-2*t*q)*m3+q*m4)=
      20*(t^2-1)*f := by
  dsimp only
  ring

theorem cubic_reduction (n q h c v p d e z : K)
    (hc : c^2=n*p+q*h)
    (hd : 2*d=p+v+e*h) :
    5*c^3-18*n*c*d-(-3*n*(e*c*h+z*h+c*v)+5*q*c*h)=
      n*(-4*c*p+3*z*h-6*c*v-6*e*c*h) := by
  linear_combination (5*c)*hc-(9*n*c)*hd

theorem span_elimination (n q L e a b : K)
    (lead : a+(3*e-2*L)*b=0) :
    a*n+(3*e*n-2*q)*b=2*b*(L*n-q) := by
  linear_combination n*lead

#print axioms moment_step
#print axioms elimination
#print axioms cubic_reduction
#print axioms span_elimination

end AxisMoments
