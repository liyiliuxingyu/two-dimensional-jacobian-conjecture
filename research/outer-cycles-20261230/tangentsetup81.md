# 不限第一坐标的同像计数

## G5108a　一个一般曲线问题

取平面曲线的本原多项式参数 $\phi(u)=(f(u),g(u))$。本原指 $\mathbb C(f,g)=\mathbb C(u)$。第一坐标非常数，记
$$
  n=\deg f,\qquad m_u=\operatorname{mult}_{\phi(u)}(\phi\text{ 的该支}),
       \quad a_u=\operatorname{ord}_u(f-f(u)).
$$
令 $A_u=a_u-m_u$，称为第一投影的超额。它可以为正，即使曲线光滑。置
$$
       K=\sum_u(m_u-1),\quad P=\sum_u A_u=n-1-K .
$$
最后一步由 $f'$ 的有限零点总数得到。另记
$$
          M_y=\sum_{\phi(u)=y}m_u,\qquad
          A(x)=\sum_{f(u)=x} A_u .
$$

## G5108b　先提出要加强的地方

[G5051](../ramification-traces-20261230/imagegroups80.md) 只在一次模型上比较两个结果式，且略去对角点和同一第一坐标下不同高度的项。下面不预设曲线来自哪种覆盖，直接用正规化上的一个有理函数，把所有项写成等式。还允许两条不同的像曲线。

先复核 [G5050](../ramification-traces-20261230/localdrop80.md) 中同时分歧的交长。平移第二坐标可以把高度不同的一对搬到同一点，但要保留平移前后两种计数的区别。
