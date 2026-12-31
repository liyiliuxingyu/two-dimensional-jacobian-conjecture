import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace ParabolaIdentity

set_option maxHeartbeats 12000000
set_option maxRecDepth 8192

variable {R : Type*} [CommRing R]

def row1 (b p r c : R) : R :=
  (((-6)*p + (3))*b + (((6)*p + ((-9)*r + (-14)))*p + ((-6)*r + ((9)*c + (8)))))*b + ((((9)*r + (1))*p + ((-21)*r + ((3)*c + (-2))))*p + (((-18)*r + ((18)*c + (12)))*r + ((-3)*c + (1))))

def row2 (b p r c : R) : R :=
  (((432)*b + ((-27)*p + ((648)*r + (324))))*b + (((-324)*p + (774))*p + ((1296)*r + ((-1188)*c + (-480)))))*b + ((((-486)*r + (-54))*p + ((1215)*r + (123)))*p + (((1296)*r + ((-1296)*c + (-792)))*r + (((-648)*c + (108))*c + (-68))))

def row3 (b p r c : R) : R :=
  ((((432)*b + ((-270)*p + ((648)*r + (1188))))*b + (((-972)*r + (-792))*p + ((3348)*r + ((-756)*c + (1056)))))*b + ((((648)*r + (162))*p + (((-972)*r + (-3348))*r + ((-270)*c + (-495))))*p + (((1296)*r + ((324)*c + (3492)))*r + (((-648)*c + (-72))*c + (336)))))*b + (((((972)*r + (351))*r + (27))*p + (((-3240)*r + ((-648)*c + (-972)))*r + ((117)*c + (-55))))*p + ((((-1944)*r + ((1944)*c + (2808)))*r + ((648)*c + (624)))*r + (((-1188)*c + (-120))*c + (28))))

def row4 (b p r c : R) : R :=
  ((((6480)*p + (-13824))*b + (((-5805)*p + ((9720)*r + (26460)))*p + ((-32400)*r + (-23184))))*b + ((((-540)*p + ((-8640)*r + (-3510)))*p + ((54000)*r + ((-4860)*c + (12096))))*p + (((-17280)*r + (-51552))*r + ((7776)*c + (-8208)))))*b + (((((-810)*r + (-90))*p + ((-3735)*r + (-435)))*p + (((19440)*r + ((6480)*c + (15624)))*r + (((-9720)*c + (-2700))*c + (1236))))*p + (((-22320)*r + ((-4320)*c + (-11424)))*r + (((12960)*c + (3312))*c + (-704))))

def row5 (b p r c : R) : R :=
  (((((6480)*p + (-10368))*b + (((-6210)*p + ((9720)*r + (22140)))*p + ((-21600)*r + (-15840))))*b + ((((-10260)*r + (-3240))*p + ((37260)*r + ((1620)*c + (6048))))*p + (((-8640)*r + (-29952))*r + (-1968))))*b + (((((1080)*r + (270))*p + (((-1620)*r + (180))*r + ((-6210)*c + (-825))))*p + (((2160)*r + ((17820)*c + (-9828)))*r + (((-9720)*c + (16200))*c + (336))))*p + (((-17280)*r + ((4320)*c + (11664)))*r + ((-12960)*c + (240)))))*b + ((((((1620)*r + (585))*r + (45))*p + (((5400)*r + ((-9720)*c + (-180)))*r + ((-765)*c + (-65))))*p + ((((-3240)*r + ((3240)*c + (-24840)))*r + ((31320)*c + (-2448)))*r + (((-4860)*c + (2520))*c + (-12))))*p + ((((-17280)*r + ((34560)*c + (20736)))*r + (((-25920)*c + (-27504))*c + (2064)))*r + (((7344)*c + (-1776))*c + (32))))

def mult1 (b p r c : R) : R :=
  (((((335398320000)*b + ((34937325000)*p + ((905575464000)*r + (-3905251716960))))*b + (((305119305000)*p + ((1560182180400)*r + (-5099237932320)))*p + (((603716976000)*r + (1683945560160))*r + ((1350403682400)*c + (-755406511920)))))*b + ((((-514743255000)*p + ((-846893880000)*r + (8747467256520)))*p + (((2260616169600)*r + (-6729473904750))*r + ((-1806735229200)*c + (-29002572751725))))*p + (((17298910884240)*r + ((1229034513600)*c + (-25660924143840)))*r + (((-503097480000)*c + (14627524618080))*c + (23499457616700)))))*b + (((((-475147620000)*p + ((-1730096334000)*r + (8062808467680)))*p + (((-2420457876000)*r + (21024487312560))*r + ((-2339573868000)*c + (-20804043701700))))*p + (((6148428748560)*r + ((-482165265600)*c + (-78591189018420)))*r + (((-503097480000)*c + (21016389949920))*c + (17513040370410))))*p + ((((13608185846400)*r + ((-1905062457600)*c + (-56292004931040)))*r + (((-603716976000)*c + (-2160293784840))*c + (68072474767536)))*r + (((3387511368000)*c + (-29146113325980))*c + (-4173556671360)))))*b + ((((((-712721430000)*r + (-79191270000))*p + (((-2354511952800)*r + (11984553459720))*r + ((1104599462400)*c + (1363542585480))))*p + ((((-1833510816000)*r + (14952639095460))*r + ((-3976688584800)*c + (-33055071535710)))*r + (((-950295240000)*c + (-938727273600))*c + (-3533560389810))))*p + ((((7812628848000)*r + ((-2761456665600)*c + (-53378160649650)))*r + (((-2797253481600)*c + (21998301608880))*c + (30497290823655)))*r + (((15278728887360)*c + (-850791600))*c + (3225803679045))))*p + (((((6529087296000)*r + ((-804955968000)*c + (-29181192904800)))*r + ((-12665506615200)*c + (47165157666720)))*r + (((-14297178151440)*c + (-27217486042200))*c + (-8330048132400)))*r + ((((-3167636803200)*c + (-26570980187640))*c + (-861024545676))*c + (-973683057468))))

def mult2 (b p r c : R) : R :=
  ((((28466630280)*b + ((91362686400)*r + ((-9223453800)*c + (-277923033360))))*b + (((141590948400)*r + ((-31303843200)*c + (-784925470710)))*r + ((129488087160)*c + (-74606337765))))*b + (((((-8799030000)*p + ((-10558836000)*r + (144074277720)))*p + (((27266276700)*r + (39730771620))*r + ((-26997105600)*c + (-394526097720))))*p + (((55929655170)*r + ((119421207900)*c + (-345918517785)))*r + ((169206764130)*c + (423527950650))))*p + ((((92131020000)*r + ((-24223212000)*c + (-456977757780)))*r + ((-913178610)*c + (182296813770)))*r + (((-43994955600)*c + (-283022877735))*c + (-164293588440)))))*b + ((((((-13198545000)*r + (-2105740800))*p + (((-64739792700)*r + (224628003630))*r + ((18612973800)*c + (23420630295))))*p + (((137715562530)*r + ((-105372162900)*c + (-626776818525)))*r + ((54305462610)*c + (-61657584465))))*p + ((((139727867400)*r + ((-82896485400)*c + (-521555349330)))*r + ((300746485170)*c + (658239558435)))*r + (((-14664985200)*c + (-120995417835))*c + (61742056920))))*p + ((((176624059140)*r + ((-139911813540)*c + (411554154870)))*r + (((-87989911200)*c + (-441200393640))*c + (-237693145398)))*r + (((14664985200)*c + (32560938621))*c + (-21155563087))))

def mult3 (b p r c : R) : R :=
  (((-20858057280)*b + ((-54282538800)*r + ((2235988800)*c + (193872871440))))*b + ((((4140720000)*p + ((20310523200)*r + (-60667330320)))*p + ((-6312129120)*r + ((20013350400)*c + (28527814800))))*p + (((-81654026400)*r + ((8943955200)*c + (537453105120)))*r + ((-18217042560)*c + (31258804608)))))*b + (((((-9130579200)*r + (5751263250))*p + (((18374445000)*r + (-64852914330))*r + ((-17860564800)*c + (-11385865530))))*p + (((4564730700)*r + ((-42029668800)*c + (59370071580)))*r + ((-37067155200)*c + (4121559360))))*p + ((((-60454512000)*r + ((7453296000)*c + (369629980560)))*r + ((42781595040)*c + (9103279680)))*r + ((67315946400)*c + (770132016))))

def mult4 (b p r c : R) : R :=
  ((((310554000)*b + ((838495800)*r + (-4926092760)))*b + (((558997200)*r + (-4722943140))*r + (11888269470)))*b + ((((-173166660)*r + (-2202739920))*r + (-6509713950))*p + (((-2297574720)*r + ((-5934482820)*c + (27194294484)))*r + ((10447219890)*c + (6810142080)))))*b + ((((383541480)*p + (((1725936660)*r + (1290682350))*r + ((-1534165920)*c + (-132526665))))*p + (((-3699631260)*r + ((1468657980)*c + (-10270295532)))*r + ((1200108690)*c + (-988073946))))*p + ((((-4880421720)*r + ((346333320)*c + (12219674580)))*r + ((20588978520)*c + (8776648980)))*r + ((1769192154)*c + (702230722))))

def mult5 (_b p r _c : R) : R :=
  ((31645890)*p + (((-838495800)*r + (-848971530))*r + (-187529418)))*p + (((3074615820)*r + (1744010028))*r + (243217728))

def delta1 (b p r c : R) : R :=
  (((((-648)*b + ((648)*p + ((-972)*r + (-5076))))*b + (((972)*r + (7236))*p + ((-14904)*r + ((6156)*c + (-10152)))))*b + (((-2916)*p + ((22356)*r + ((-5832)*c + (9504))))*p + (((-10692)*r + ((7776)*c + (-32616)))*r + (((972)*c + (15336))*c + (-7065)))))*b + ((((-8748)*r + (-972))*p + (((17496)*r + ((-8748)*c + (28026)))*r + ((-7776)*c + (2334))))*p + (((-25920)*r + ((22032)*c + (-21204)))*r + (((-1620)*c + (10458))*c + (-1350)))))*b + (((((-6561)*r + (-1458))*r + (-81))*p + (((20412)*r + ((-10206)*c + (3690)))*r + ((-1134)*c + (158))))*p + ((((972)*r + ((-5832)*c + (-15768)))*r + (((11664)*c + (15444))*c + (-2208)))*r + ((((-7776)*c + (-3537))*c + (1098))*c + (-77))))

theorem identity (b p r c : R) :
    1669248 * delta1 b p r c =
      mult1 b p r c * row1 b p r c +
      mult2 b p r c * row2 b p r c +
      mult3 b p r c * row3 b p r c +
      mult4 b p r c * row4 b p r c +
      mult5 b p r c * row5 b p r c := by
  unfold delta1 mult1 mult2 mult3 mult4 mult5 row1 row2 row3 row4 row5
  ring

def lam (b p r c : R) :=
  9*b^2-6*b*p+18*b*r+9*b-9*c-9*p*r-p+9*r^2+15*r+1

def aa (b : R) := 6*b+1
def bb (b r c : R) := 9*b^2+18*c-9*r
def cc (b p r c : R) := 54*b*c-3*lam b p r c+27*r^2

def cubic (b p r c x : R) :=
  x^3+aa b*x^2+bb b r c*x+cc b p r c

def disc (a d e : R) :=
  a^2*d^2-4*d^3-4*a^3*e-27*e^2+18*a*d*e

theorem discriminant (b p r c : R) :
    disc (aa b) (bb b r c) (cc b p r c) = 3*delta1 b p r c := by
  unfold disc aa bb cc lam delta1
  ring

def top (r b c l x : R) :=
  (x-3*r)^3-3*l*(x-3*r)+(x^2+3*b*x+9*c)^2

theorem fourthRoot (b p r c x : R) :
    top r b c (lam b p r c) x - top r b c (lam b p r c) 0 =
      x*cubic b p r c x := by
  unfold top cubic aa bb cc
  ring

def valK (b p r c x : R) :=
  let s := x-3*r
  let z := x^2+3*b*x+9*c
  z*(s^2-lam b p r c)-p*z^2

def valV (b p r c x : R) :=
  let s := x-3*r
  let z := x^2+3*b*x+9*c
  let l := lam b p r c
  (-36)*z*s*(s^2-l)-27*p*(s^4-2*l*s^2)-8*z^3

def valU (b p r c x : R) :=
  let s := x-3*r
  let z := x^2+3*b*x+9*c
  let l := lam b p r c
  48*s*(s^2-5*l)^2+9*p^2*(10*l*s^2-5*s^4)
    +160*z^2*(s^2-3*l)-60*p*s*(s^2-l)*z-120*p*z^3

def quoK (b p r _c x : R) : R :=
  ((-1)*p + (1))*x + ((-3)*b + ((1)*p + ((-6)*r + (-1))))

def conK (b p r c : R) : R :=
  (((-81)*b + ((81)*p + ((-324)*r + ((81)*c + (-108)))))*b + (((-18)*p + ((243)*r + (54)))*p + (((-324)*r + ((162)*c + (-351)))*r + ((54)*c + (-36)))))*b + ((((-27)*r + (-3))*p + (((162)*r + ((81)*c + (90)))*r + (((-81)*c + (-18))*c + (6))))*p + (((-270)*r + ((27)*c + (-63)))*r + (((81)*c + (18))*c + (-3))))

theorem divisionK (b p r c x : R) :
    valK b p r c x = cubic b p r c x * quoK b p r c x +
      (3*row1 b p r c*x + conK b p r c) := by
  unfold valK cubic aa bb cc quoK conK row1 lam
  ring

def quoV (b p r c x : R) : R :=
  (((-8)*x + ((-24)*b + (-28)))*x + ((84)*b + ((-27)*p + ((252)*r + ((-72)*c + (28))))))*x + (((-144)*b + ((90)*p + ((-540)*r + (-144))))*b + (((216)*r + (15))*p + (((-648)*r + (-324))*r + ((144)*c + (-16)))))

def conV (b p r c : R) : R :=
  ((((-3888)*b + ((5022)*p + ((-22356)*r + ((7776)*c + (-7776)))))*b + (((-1620)*p + (((4374)*r + (24300))*r + ((-4860)*c + (5859))))*p + (((-46656)*r + ((20412)*c + (-37584)))*r + ((15552)*c + (-4752)))))*b + (((((-2916)*r + (-6318))*r + (-540))*p + ((((8748)*r + (42282))*r + ((-5832)*c + (22032)))*r + ((-5832)*c + (1395))))*p + ((((-34992)*r + ((17496)*c + (-59292)))*r + ((31104)*c + (-17712)))*r + (((-7776)*c + (8640))*c + (-864)))))*b + ((((((-4374)*r + (-6318))*r + (-1053))*r + (-45))*p + (((((2187)*r + (24786))*r + ((4374)*c + (20898)))*r + ((-8748)*c + (2727)))*r + ((-837)*c + (93))))*p + ((((-29160)*r + ((2916)*c + (-16524)))*r + (((8748)*c + (14256))*c + (-1692)))*r + ((((-5832)*c + (-3888))*c + (864))*c + (-48))))

theorem divisionV (b p r c x : R) :
    valV b p r c x = cubic b p r c x * quoV b p r c x +
      (row2 b p r c*x^2 + 3*row3 b p r c*x + conV b p r c) := by
  unfold valV cubic aa bb cc quoV conV row2 row3 lam
  ring

def quoU (b p r c x : R) : R :=
  ((((-120)*p + (160))*x + (((-360)*p)*b + ((60)*p + ((-960)*r + (-112)))))*x + (((-4320)*b + ((2700)*p + ((-8640)*r + (-3648))))*b + (((-45)*p + ((3780)*r + ((-1080)*c + (420))))*p + (((-2880)*r + (-5520))*r + ((4320)*c + (-368))))))*x + ((((-2160)*p + (1296))*b + (((2070)*p + ((-3780)*r + (-5040)))*p + ((-1440)*r + (2976))))*b + ((((3240)*r + (345))*p + (((-1080)*r + (-7740))*r + ((2160)*c + (-720))))*p + (((-5760)*r + (4512))*r + ((-2304)*c + (368)))))

def conU (b p r c : R) : R :=
  (((((-58320)*p + ((-291600)*r + (34992)))*b + (((94770)*p + ((170100)*r + ((116640)*c + (-217728))))*p + (((-1166400)*r + (-552096))*r + ((-69984)*c + (115344)))))*b + ((((-37260)*p + (((7290)*r + (196020))*r + ((-111780)*c + (162405))))*p + (((1127520)*r + ((189540)*c + (-235872)))*r + ((388800)*c + (-219456))))*p + ((((-1632960)*r + (-2371680))*r + ((660960)*c + (-54432)))*r + (((-349920)*c + (-257904))*c + (94176)))))*b + ((((((-4860)*r + (-114210))*r + (-12420))*p + ((((14580)*r + (-85050))*r + ((-165240)*c + (442800)))*r + ((-113400)*c + (43605))))*p + ((((1419120)*r + ((29160)*c + (886140)))*r + ((233280)*c + (-535248)))*r + (((116640)*c + (274752))*c + (-50112))))*p + (((((-933120)*r + (-2721600))*r + ((1477440)*c + (-1078272)))*r + (((-699840)*c + (254016))*c + (206496)))*r + (((-225504)*c + (-162432))*c + (18864)))))*b + (((((((-7290)*r + (-88290))*r + (-19035))*r + (-1035))*p + (((((3645)*r + (-250290))*r + ((7290)*c + (294030)))*r + ((-144180)*c + (64305)))*r + ((-15795)*c + (3195))))*p + (((((466560)*r + (1130760))*r + ((-578340)*c + (-283284)))*r + (((364500)*c + (301968))*c + (-71892)))*r + ((((-87480)*c + (-19440))*c + (32832))*c + (-3264))))*p + ((((((-186624)*r + (-777600))*r + ((466560)*c + (-1121040)))*r + (((-233280)*c + (1127520))*c + (77760)))*r + (((-874800)*c + (-160704))*c + (26496)))*r + ((((349920)*c + (23328))*c + (-16848))*c + (1104))))

theorem divisionU (b p r c x : R) :
    valU b p r c x = cubic b p r c x * quoU b p r c x +
      (row4 b p r c*x^2 + 3*row5 b p r c*x + conU b p r c) := by
  unfold valU cubic aa bb cc quoU conU row4 row5 lam
  ring

variable {F : Type*} [Field F]

theorem quadratic (x y z a d e : F) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : a*x^2+d*x+e=0) (hy : a*y^2+d*y+e=0)
    (hz : a*z^2+d*z+e=0) : a=0 ∧ d=0 ∧ e=0 := by
  have h : a*(x+y)+d=0 := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr xy)
    linear_combination hx-hy
  have k : a*(x+z)+d=0 := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr xz)
    linear_combination hx-hz
  have ha : a=0 := by
    apply mul_left_cancel₀ (sub_ne_zero.mpr yz)
    linear_combination h-k
  have hd : d=0 := by simpa [ha] using h
  exact ⟨ha, hd, by simpa [ha,hd] using hx⟩

theorem simpleRoots (x y z a d e : F) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : x^3+a*x^2+d*x+e=0) (hy : y^3+a*y^2+d*y+e=0)
    (hz : z^3+a*z^2+d*z+e=0) : disc a d e ≠ 0 := by
  obtain ⟨ha,hd,he⟩ := quadratic x y z (a+(x+y+z)) (d-(x*y+y*z+z*x))
    (e+x*y*z) xy xz yz (by linear_combination hx)
    (by linear_combination hy) (by linear_combination hz)
  have va : a=-(x+y+z) := by linear_combination ha
  have vd : d=x*y+y*z+z*x := by linear_combination hd
  have ve : e=-(x*y*z) := by linear_combination he
  have h : disc a d e=(x-y)^2*(x-z)^2*(y-z)^2 := by
    rw [va,vd,ve]
    unfold disc
    ring
  rw [h]
  exact mul_ne_zero (mul_ne_zero (pow_ne_zero _ (sub_ne_zero.mpr xy))
    (pow_ne_zero _ (sub_ne_zero.mpr xz))) (pow_ne_zero _ (sub_ne_zero.mpr yz))

theorem sameValues [CharZero F] (b p r c x y z k v u : F)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : cubic b p r c x=0) (hy : cubic b p r c y=0) (hz : cubic b p r c z=0)
    (kx : valK b p r c x=k) (ky : valK b p r c y=k) (kz : valK b p r c z=k)
    (vx : valV b p r c x=v) (vy : valV b p r c y=v) (vz : valV b p r c z=v)
    (ux : valU b p r c x=u) (uy : valU b p r c y=u) (uz : valU b p r c z=u) :
    False := by
  have good := simpleRoots x y z (aa b) (bb b r c) (cc b p r c) xy xz yz hx hy hz
  have h3 : (3 : F) ≠ 0 := by norm_num
  rw [divisionK, hx, zero_mul, zero_add] at kx
  rw [divisionK, hy, zero_mul, zero_add] at ky
  rw [divisionK, hz, zero_mul, zero_add] at kz
  obtain ⟨_,d0,_⟩ := quadratic x y z 0 (3*row1 b p r c)
    (conK b p r c - k) xy xz yz (by linear_combination kx)
    (by linear_combination ky) (by linear_combination kz)
  have h1r := (mul_eq_zero.mp d0).resolve_left h3
  rw [divisionV, hx, zero_mul, zero_add] at vx
  rw [divisionV, hy, zero_mul, zero_add] at vy
  rw [divisionV, hz, zero_mul, zero_add] at vz
  obtain ⟨a1,d1,_⟩ := quadratic x y z (row2 b p r c) (3*row3 b p r c)
    (conV b p r c - v) xy xz yz (by linear_combination vx)
    (by linear_combination vy) (by linear_combination vz)
  have h3r := (mul_eq_zero.mp d1).resolve_left h3
  rw [divisionU, hx, zero_mul, zero_add] at ux
  rw [divisionU, hy, zero_mul, zero_add] at uy
  rw [divisionU, hz, zero_mul, zero_add] at uz
  obtain ⟨a2,d2,_⟩ := quadratic x y z (row4 b p r c) (3*row5 b p r c)
    (conU b p r c - u) xy xz yz (by linear_combination ux)
    (by linear_combination uy) (by linear_combination uz)
  have h5r := (mul_eq_zero.mp d2).resolve_left h3
  have h := identity b p r c
  rw [h1r,a1,h3r,a2,h5r] at h
  have zero : delta1 b p r c=0 := by
    apply mul_left_cancel₀ (by norm_num : (1669248:F) ≠ 0)
    simpa using h
  apply good
  rw [discriminant,zero,mul_zero]

def givenCubic (b r c l x : R) :=
  x^3+aa b*x^2+bb b r c*x+(54*b*c-3*l+27*r^2)

def givenK (b p r c l x : R) :=
  (x^2+3*b*x+9*c)*((x-3*r)^2-l)-p*(x^2+3*b*x+9*c)^2

def eqLinear (b p r c l : R) :=
  3*row1 b p r c+(lam b p r c-l)*(3*b-3*(1-p))

def eqConst (b p r c l : R) :=
  conK b p r c+(lam b p r c-l)*(9*c-3*quoK b p r c 0)

theorem inputDivision (b p r c l x : R) :
    givenK b p r c l x = givenCubic b r c l x*quoK b p r c x +
      ((lam b p r c-l)*x^2+eqLinear b p r c l*x+eqConst b p r c l) := by
  unfold givenK givenCubic aa bb eqLinear eqConst quoK conK row1 lam
  ring

theorem forceLambda (b p r c l x y z k : F)
    (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (hx : givenCubic b r c l x=0) (hy : givenCubic b r c l y=0)
    (hz : givenCubic b r c l z=0)
    (kx : givenK b p r c l x=k) (ky : givenK b p r c l y=k)
    (kz : givenK b p r c l z=k) : lam b p r c=l := by
  rw [inputDivision,hx,zero_mul,zero_add] at kx
  rw [inputDivision,hy,zero_mul,zero_add] at ky
  rw [inputDivision,hz,zero_mul,zero_add] at kz
  obtain ⟨eq,_,_⟩ := quadratic x y z (lam b p r c-l) (eqLinear b p r c l)
    (eqConst b p r c l-k) xy xz yz (by linear_combination kx)
    (by linear_combination ky) (by linear_combination kz)
  exact sub_eq_zero.mp eq

#print axioms identity
#print axioms discriminant
#print axioms fourthRoot
#print axioms divisionK
#print axioms divisionV
#print axioms divisionU
#print axioms quadratic
#print axioms simpleRoots
#print axioms sameValues
#print axioms inputDivision
#print axioms forceLambda

end ParabolaIdentity
