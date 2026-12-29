# 切线族经整指数单项式代换的排除定理

## G3123a　结论及另一种写法

取任意 $f,g\in\mathbb C[w]$，$\deg f\ge1,\ g'=wf'$。则 **不存在** 两个源有理函数 $\gamma,w\in\mathbb C(x,y)$，使得
$$
 \begin{gathered}
        X=f(w)+\gamma,\qquad Y=g(w)+w\gamma,\\
          P=X^iY^j,\qquad Q=X^sY^t,\quad
             i,j,s,t\in\mathbb Z,\qquad it-js\ne0
 \end{gathered}
$$
是多项式 Keller 对。任一输出另乘非零常数亦同。

事实上，对 $P$ 的一个素因子取阶，得到矩阵 $\left(\begin{smallmatrix}i&j\\s&t\end{smallmatrix}\right)$ 将某个整数列送到 $(1,0)^{\mathsf T}$。对 $Q$ 的一个素因子取阶得到另一个列，像为 $(0,1)^{\mathsf T}$。故矩阵的逆为整数矩阵。于是转为 G3114a。G3115–3117 将其化为两种符号，G3118–3120 和 G3121–3122 分别给出矛盾。

## G3123b　适用边界

这排除了任意次数的上述切线族在二维中的一种有理构造，包括位移和斜率都有分母的情形。没有证明任意有限中间扩张由这样的切线族生成。把任意有理平面曲线的切向参数换成斜率，可能使原参数成为多值代数函数。一般的有理目标代换也不满足两列单项式假设。若反过来只假设 $X,Y$ 是 $P,Q$ 的高指数单项式且指数行列式的绝对值大于一，G3114b 的域等式也不能直接使用。
