# 有理代入原平面的一个必要条件

## G2817a　允许函数域中间层

取平面坐标 $u,v$。设 $X,z\in\mathbb C(u,v)$，把满足 (2734) 的 Laurent 图代入，要求
$$
        U(X,z),V(X,z)\in\mathbb C[u,v],\qquad
             dU\wedge dV=c\,du\wedge dv,\quad c\ne0 .
$$
不假设 $X,z$ 是坐标，甚至不要求它们生成整个平面函数域。必要地两者代数独立，且
$$
                 \gamma X^{d-1}dX\wedge dz=c\,du\wedge dv .   \tag{2817}
$$
取任一仿射不可约曲线的阶 $\nu$，令 $r=\nu(X),\ t=\nu(z)$。在一般光滑点以局部参数 $w$ 定义该曲线。沿法向求导至多降一阶，沿另一方向不降阶，故
$$
                         d r+t\le1 .
$$
同一不等式可对任意 $z-c_0$ 代替 $z$ 使用，因二形式不变。

## G2817b　零点上不能有有限横向极限

若 $r>0$ 且 $t\ge0$，在此曲线的剩余域取 $X^A U=F(X,z)$ 的值，得到 $F_0(\bar z)=0$。若 $F_0$ 为非零常数直接矛盾。否则 $\bar z$ 是某个常数根 $\alpha$。于是 $\nu(z-\alpha)\ge1$，代入上一不等式得矛盾。故
$$
                      r>0\ \Longrightarrow\ t<0 .              \tag{2817a}
$$
这一步只用 $\mathbb C$ 代数闭、$d>0,\ A>0$ 及有限点处雅可比非零，不要求根重数大于一。
