import Mathlib.Data.Rat.Defs
import Mathlib.Algebra.Order.Ring.Int
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring



namespace CubicObstruction

variable {K : Type*} [CommRing K]

def first (p q : K) : K := 4 * p^2 - 30 * p * q + 38 * p - 12 * q^2 + 8 * q + 1

def second (p q : K) : K :=
    3 * p^3 - 18 * p^2 * q + 27 * p^2 - 27 * p * q^2 + 18 * p * q - 3 * p + 18 * q^3 - 18 * q^2 + 27 * q
      - 10

def third (p q : K) : K :=
    -180 * p^5 - 9540 * p^4 * q + 1920 * p^4 - 89730 * p^3 * q^2 + 223200 * p^3 * q - 102615 * p^3
      + 98190 * p^2 * q^3 - 435240 * p^2 * q^2 + 731295 * p^2 * q - 291815 * p^2 + 46710 * p * q^4
      - 607860 * p * q^3 + 530100 * p * q^2 - 271380 * p * q + 7355 * p - 1107 * q^5 + 332595 * q^4 - 420705 * q^3
      + 680565 * q^2 - 395020 * q + 86852

def mulFirst (p q : K) : K :=
    -620696293483453303800199479615 * p^6 - 888455235400687278603484533000 * p^5 * q
      - 2090076473201975314397236241343 * p^5 + 914780939187895562731232078055 * p^4 * q^2
      + 1727807038246286202233329593264 * p^4 * q - 69446810603003471878902852700017 * p^4
      - 9778970376222329777917547880 * p^3 * q^3 + 45985153663284595675790962624002 * p^3 * q^2
      + 400767092510923830857219576730693 * p^3 * q - 658689520700862882484678439327682 * p^3
      - 66052741670991203584606825273200 * p^2 * q^3 + 750454062198116226280263319430142 * p^2 * q^2
      - 599947785029326894066216528249410 * p^2 * q + 184074626264863910350830263362068 * p^2
      + 1473155880678954371855132699472 * p * q^4 - 437448444393351850567681661204634 * p * q^3
      + 425909898472176743290678845766764 * p * q^2 - 619907873171290847539962761410458 * p * q
      + 273688137930542895350424712565592 * p - 127046094043608668608231197780 * q^4
      + 37638377593216299433362863636532 * q^3 - 67171503825478954485478185634242 * q^2
      + 85890034130532363488675206425096 * q - 27258942720711554866837905766910

def mulSecond (p q : K) : K :=
    833955363913692099231431857620 * p^5 + 318472443776850386243034287970 * p^4 * q
      + 3211974407181381541157449732734 * p^4 - 504422288040154703100702251508 * p^3 * q
      + 94350918407464435669061834812773 * p^3 - 833619676704157033852197906094554 * p^2 * q
      + 993427974407087397989764767741816 * p^2 - 99170574287954102801920733572584 * p * q
      + 60679490513329179561990061965936 * p - 118959569056189471383856857804330 * q
      + 27387515568496541796595906028492

def mulThird (p q : K) : K :=
    106005098929239347186098080 * p^3 + 2274904399882466929565513760 * p^2
      - 15969169438254247933388972352 * p * q + 16296981436264280263889422992 * p
      + 1377193431367031638029606480 * q + 4851625505486382205272587168

theorem certificate (p q : K) :
    mulFirst p q * first p q + mulSecond p q * second p q + mulThird p q * third p q =
       120239279996826294459537774663306 := by
  unfold mulFirst mulSecond mulThird first second third
  ring

theorem obstruction [CharZero K] (p q : K)
    (h₁ : first p q = 0) (h₂ : second p q = 0) (h₃ : third p q = 0) : False := by
  have h := certificate p q
  rw [h₁, h₂, h₃, mul_zero, mul_zero, mul_zero, add_zero, add_zero] at h
  exact (Nat.cast_ne_zero.mpr (by decide : (120239279996826294459537774663306 : ℕ) ≠ 0) :
    ((120239279996826294459537774663306 : ℕ) : K) ≠ 0) (by simpa only [Nat.cast_ofNat] using h.symm)

theorem commonFactor (p q z : K)
    (h₁ : first p q = 0) (h : third p q - z * first p q = 0) :
    third p q = 0 := by
  simpa only [h₁, mul_zero, sub_zero] using h

theorem shiftedThird (p q r t : K) (h : t = third p q - r * first p q)
    (h₂ : first p q = 0) : t = third p q := by
  rw [h, h₂, mul_zero, sub_zero]

theorem functional (a b c : K) :
    -3 * (a-b) - 6 * (-2*b-c) + 5 * (3*a-2*c) = -(-12 * a - 15 * b + 4*c) := by
  ring

theorem fourthFifth (l s a b c d : K)
    (h₄ : c - 4*l*b + 6*l^2*a = 4*(-9*l)^3*s)
    (h₅ : d - 5*l*c + 10*l^2*b - 10*l^3*a = 5*(-9*l)^4*s) :
    4*d + 25*l*c - 140*l^2*b + 230*l^3*a = 0 := by
  linear_combination 45 * l * h₄ + 4 * h₅

theorem freeShift (l t a b c d : K) :
    (4*(d+80*t*l^2)+25*l*c-140*l^2*(b+3*t)+230*l^3*a) -
    (4*d+25*l*c-140*l^2*b+230*l^3*a) = -100*t*l^2 := by
  ring

#print axioms certificate
#print axioms obstruction
#print axioms commonFactor
#print axioms shiftedThird
#print axioms functional
#print axioms fourthFifth
#print axioms freeShift

end CubicObstruction
