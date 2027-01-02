import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace FifthResidual

variable {T : Type*} [CommRing T]

theorem norm (a b c d j l : T)
    (hl : 40*d*b=j+c*l)
    (hj : j*b=d^2+108*c^2*(a+c)+32*d*b^2) :
    j^2-200*d^3=c*(3*j*l+4*c*l^2+21600*d*c*(a+c)) := by
  linear_combination (4*(40*d*b+j+c*l)-5*j)*hl + 200*d*hj

theorem elim (c d j l h k g : T)
    (hj : j^2=c*k+200*d^3)
    (hl : 4*l^2= -h-21600*d*c)
    (hk : 3*j*l=k+c*g) :
    c^2*(4*g^2+194400*d*k)+c*(8*k*g+9*k*h+38880000*d^4)+
    (4*k^2+1800*d^3*h)=0 := by
  linear_combination -4*(3*j*l+k+c*g)*hk + 36*l^2*hj+9*(c*k+200*d^3)*hl

theorem doubleRoot (d k h g : T)
    (h₂ : 4*g^2+194400*d*k=0)
    (h₁ : 8*k*g+9*k*h+38880000*d^4=0)
    (h₀ : 4*k^2+1800*d^3*h=0) :
    81*(k*h-4320000*d^4)^2=0 := by
  linear_combination (9*k*h+38880000*d^4-8*k*g)*h₁ +
    16*k^2*h₂ - 777600*d*k*h₀

variable {F : Type*} [Field F] [CharZero F]

theorem fifthModel (v : F) :
    let p:= -v*(v^4+8*v^2+27)/18
    let s:= 2*(v^4+5*v^2+9)/3
    let b:= -3*v*(v^2+2)
    let x:= p^2+s
    let y:= p^3+3*p*s/2+b
    y^2-x^3+39*x= -(v^2-2)*(2*v^2+9) := by
  dsimp
  ring

theorem cubicConstants (d k h g a : F)
    (h₁ : 8*k*g+9*k*h+38880000*d^4=0)
    (hn : d≠0) (hd : k*h=4320000*d^4)
    (hh : h=g+21600*a*d) :
    a*k=650*d^3 := by
  apply mul_left_cancel₀ hn
  linear_combination (-1/172800)*h₁ + (17/172800)*hd - (k/21600)*hh

theorem scaledG (d k h g a : F)
    (hk : a*k=650*d^3)
    (hn : d≠0) (hd : k*h=4320000*d^4)
    (hh : h=g+21600*a*d) :
    13*g= -194400*a*d := by
  apply mul_left_cancel₀ (pow_ne_zero 3 hn)
  linear_combination (-h/50)*hk + (a/50)*hd - 13*d^3*hh

theorem scaledA (d k g a : F)
    (hk : a*k=650*d^3)
    (hn : d≠0) (hg : 13*g= -194400*a*d)
    (h₂ : 4*g^2+194400*d*k=0) :
    2197*d^2= -15552*a^3 := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hn)
  linear_combination (169*a/9720000)*h₂ -
    (a*(13*g-194400*a*d)/2430000)*hg - (169*d/50)*hk

#print axioms norm
#print axioms elim
#print axioms doubleRoot
#print axioms fifthModel
#print axioms cubicConstants
#print axioms scaledG
#print axioms scaledA

end FifthResidual
