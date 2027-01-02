# 负极阶在曲线自身的无穷点发生

## G4307a　唯一的极点

$\theta$ 在 $\bar C$ 上非零，有理微分的除子次数为 $-2$。故 $P_*$ 是唯一极点。设有限缺点数为 $k$。由 G4306，
$$
           -\operatorname{ord}_{P_*}\theta
                          \ge 2+k+m\sum_{o\in C\cap B} d_o .
$$
在曲线的仿射参数 $\tau$ 上，$\theta/d\tau$ 是多项式，根恰为这些有限缺点。这一陈述不要求 $x(P_*)=\infty$，后者另证。

## G4307b　根之间的差

在 G4299 的坐标中，$\theta=dx/f_b$。取 $x=\infty$ 上某个点，$x$ 在该点的极阶为 $d$，对应 $d$ 个共轭根。对其中一根 $b_i$ 置
$$
       W_i=\sum_{j\ne i}\deg_x(b_i-b_j).
$$
这里的次数为 Puiseux 首指数，可以为负。因 $f$ 首一，$f_b(x,b_i)=\prod_{j\ne i}(b_i-b_j)$。$dx$ 在该点的阶为 $-d-1$，所以
$$
              \operatorname{ord}\theta=d(W_i-1)-1 .
$$
因此每个有限缺点的根轨道必须满足 $W_i\ge 1+m+2/d$。沿根的导数即使包含很高阶的消去，也应在计算各根差时一次计入。
