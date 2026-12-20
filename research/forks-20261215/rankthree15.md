# 桥长一的秩三与两张图

## G204o　四种中心配置

本章接 G204h–k，假定这些几何和极阶条件，取 $n=1,b_R=3$。四种分组在交换 $B,C$ 后只有两类水平对 $AB,BC$。在 $AB$ 类中指定 $A$ 沿 $B$ 方向过两次中心。记 $\sigma\in\{-1,0\}$ 是两图位置不同的有限根，$\tau=-1-\sigma$ 是两图位置相同的有限根。这里的有限根只在 $0,-1$ 两者中选。$\sigma=-1$ 分别对应 $AB\mid -$ 或 $BC\mid -$，$\sigma=0$ 对应 $A\mid B$ 或 $B\mid C$。

采用 G204i 的坐标和符号，按 G204j 平移 $Y$ 取 $t_2=0$，平移 $X$ 使 $l=0$（$F$ 增加常数倍的 $u^3p$）。写
$$
  \theta=(\beta-r)/2,\qquad D=\Delta_+,\qquad
  E=\begin{cases}0&AB,\\ \Delta_-&BC.\end{cases}
$$
令 $h_B=t^2+(\theta+D)t+y$。在 $AB$ 类中 $h_A=t^2+\theta t+x$，在 $BC$ 类中 $h_C=-t^2+(-\theta+E)t+x$。由两个首臂上的 $p_1$ 条件和图的交点得
$$
 \begin{aligned}
     c&=\gamma-2\theta+D-E,\qquad h=D+E,\\
     AB:\quad h_B-h_A&=D(t-\tau),\qquad y=x-\tau D,\\
     BC:\quad h_B-h_C&=2(t-\alpha)(t-\tau),\\
             E&=2\theta+D+2(\alpha+\tau),\qquad x=y-2\alpha\tau .
 \end{aligned}
$$
确实 $AB$ 两图在 $T_1$ 上已有一次共用中心，另一交点在 $\tau$。$BC$ 两图在 $\alpha$ 和 $\tau$ 各有一次共用中心。

对 $v=0,-1,\alpha$ 都置
$$
 b_1=h_B(v),\qquad S_v=-L/(v-\beta),\qquad b_2=S_v-b_1,\qquad B_v=b_1 b_2 .
$$
如 G204j，$T(v,U)=(v-\beta)(U-b_1)(U-b_2)$，在 $\sigma$ 根 $b_2$ 是另一图的值。由此解出
$$
 \begin{aligned}
  AB:\qquad x&=S_\sigma/2-\sigma^2-\sigma(2\theta+D)/2+\tau D/2,\\
  BC:\qquad y&=S_\sigma/2-\sigma(D+E)/2+\alpha\tau .
 \end{aligned}
$$
在 $AB$ 类，因 $A$ 仍是水平线，$\alpha$ 根的 (204j) 不变。在 $BC$ 类，$A$ 是竖直末线，$b_2$ 所生线就是 $A$。故 $P(\alpha,U)=(\alpha-\gamma)(U-b_1)^2(U-b_2)$，因为在 $b_1$ 要消去极阶二，在 $b_2$ 只须降为一。这里允许 $b_1=b_2$。若 $A$ 是在首例外与根的交点插入的重二分量，第二赋值对 $(t-\alpha,U-b_1)$ 的权为 $(2,1)$。极阶分别要降为一、零，故 $P,T$ 的权至少三、二，限制到该根后恰给上述三次式和二次式的全重根情形。本侧水平留数在 $\alpha$ 均至少有一阶零，沿新线一般点不贡献极部。比较相应系数得
$$
  a\alpha+b=(\alpha-\gamma)
   \begin{cases}
      h_A(\alpha)-2S_\alpha & AB,\\
      -h_B(\alpha)-S_\alpha & BC .
   \end{cases}
$$
于是 G204i 的一次临界条件关于 $L$ 为仿射式，且主元为非零常数，程序逐型核验。

## G204p　求出节点所需系数

在 $B$ 方向，G204k 给出
$$
       d+k=-3\theta^2-\theta(c-3\gamma)-a-2y+2D(2-3\alpha)-E^2 .
$$
若 $C$ 竖直，右端没有对侧分式的贡献，故上式中用 $E=0$。在负向所生的 $C$ 末线还有一阶极，不可另加二阶消失条件。保留 $d$ 待求。若 $C$ 水平，再有
$$
       -d+k=3\theta^2+\theta(c-3\gamma)-a-2x+2E(2-3\alpha)+D^2 .
$$

对 $v=0,-1$，以及 $BC$ 类的 $v=\alpha$，利用 $P(v,U)$ 含两中心的因子，得
$$
       [U]P(v,U)=(v-\gamma)B_v-S_v\big(av+b+(v-\gamma)S_v\big).
$$
$AB$ 类在 $\alpha$ 用 G204k 的另一式 $(\alpha-\gamma)((h_A(\alpha)-S_\alpha)^2+2B_\alpha)$。在三个底值插值
$$
 \begin{aligned}
    et^2+ft+g&=[U]P(t,U)+t^5-ct^4-dt^3,\\
    mt^2+nt+j&=T(t,0)+t^5-rt^4 .
 \end{aligned}
$$
此时 G204i 的 $F,G$ 中只剩 $F$ 的 $V$ 常数项里 $u^4$ 及以上各项未知。按 G204k 的单项式指数公式，这些项从第六层才参与，水平分式也从第六层才参与。

## G204q　四次和五次的互素检验

本案 $\delta=16$，故 $z$ 对 $u^{1/2}$ 的首奇指数三十三，$Z=z/u^2$ 的两根差平方被 $u^{29}$ 整除。按 G204k 定义 $J_j$，在 $\lambda=a/2$ 处平移 $Z$ 两次，使临界方程的 $u$ 一、二次项依次为零，每次主元为四。临界点误差三阶只在六阶起影响临界值，记所得二至五阶临界值系数为 $V_2,\ldots,V_5$。在两类中均用变量 $H=\theta+D$ 代替 $D$。

* $AB$ 类，$V_3$ 对 $d$ 为一次，主元为 $81\sqrt{-2}/64$。消去 $d$ 后，$V_2$ 对 $\theta$ 为一次，主元为非零常数，解出后 $V_4,V_5$ 给 $H$ 的四次、五次式。
* $BC$ 类，$d$ 已知，$V_2$ 对 $H$ 为一次且主元为非零常数。解出后 $V_3,V_4$ 给 $\theta$ 的四次、五次式。

[精确程序](rankthree15.py) 对四种分组在 G204k 的双二次域上分别给出首一最大公因式一。没有用待定参数作分母。故在 G204h–i 和本章的前提下排除桥长一的秩三情形。
