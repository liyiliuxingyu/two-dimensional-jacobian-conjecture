# 形式核对系数递推和整闭下降

## G6746a　最高项的选取也需证明

[CriticalRecurrence.lean](CriticalRecurrence.lean) 在多项式环 $K[X]$ 中把 $f$ 视为 $v$，$g$ 视为按 $T$ 对系数求导后的多项式，从面积多项式等式直接取系数。先得 $v_1 A'=1$，再得 G6743 的整组递推，用有限区间上的最大指标找出 $j$ 并证明 $v_{(j+1)a+1}=0$。另验从 $f^a=c C^{ja+1}$ 到 $(f/C^j)^a=c C$ 的等式，见[输出](criticalrecurrencelean.log)。

## G6746b　整闭环和逆坐标

[VertexDescent.lean](VertexDescent.lean) 从首一多项式在分式域内的根出发，核对根以及 $z+r^a$ 都降回整闭环，也核对一个正幂正则时的下降。在特征零域的一元多项式环内，从 $L A' P=1$ 推出 $L,P$ 零次和 $A$ 一次。最后检查显式逆确实恢复原坐标，见[输出](vertexdescentlean.log)。

共九条定理。面积多项式的微分解释、从递推到有理函数原根、积分核张成性及首一方程的构造仍由手证衔接，未宣布 G6741 已逐步完整形式化。
