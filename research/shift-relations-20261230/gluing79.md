# 交环给出的光滑仿射曲面

## G4973a　直接写出方程和两张图

以下几何论证取 $K=\mathbb C$。置 $S=X/2$。在 $\mathbb A^4$ 的坐标 $w,H,T,a$ 中令 $\mathcal X$ 由
$$
            wT=H^2,\qquad Ha=T(T-1),\qquad wa=H(T-1)
$$
定义。第一张图 $\mathbb A^2_{w,S}$ 取 $H=wS,\ T=wS^2,\ a=(T-1)S$。第二张图 $\mathbb A^2_{a,b}$ 取 $T=1+ab,\ H=bT,\ w=b^2T$。

当 $T\ne1$，用 $S=a/(T-1)$ 和三个关系恢复第一张图。当 $T\ne0$，用 $b=H/T$ 恢复第二张图。前者遗漏的第一图部分 $T=1$ 有 $H\ne0$，可用 $S=T/H$。后者遗漏的第二图部分 $T=0$ 有 $a\ne0$，可用 $b=(T-1)/a$。这些等式在对应交叠处相容。

## G4973b　过渡函数

两图相交处 $S\ne0,\ b=1/S$，令 $x=a+cb$，有
$$
                         w=b^3 x+b^2-cb^4 .
$$
因两图覆盖，$\mathcal X$ 光滑不可约。四个坐标正是 [G4782](../adjacent-coefficients-20261230/generator77.md) 的生成元，第一图稠密，故其坐标环为相应交环。两图中定义 $\mathcal E$ 的方程分别为
$$
            L=wS^4-S^2+c=0,\qquad x=0 .
$$
交上 $x=bL$，且 $S=0$ 时 $L\ne0$，所以 $\mathcal E$ 是由 $b$ 参数化的一条完整仿射直线。
