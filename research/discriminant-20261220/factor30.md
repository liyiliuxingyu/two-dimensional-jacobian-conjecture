# 特征三的公因子分解

## G620a　换一条独立路线

本章返回 [G591–592](../reconstruction-20261220/bound29.md)。以下 $q$ 指剩余域的多项式，用 $q_{\rm geo}$ 表示几何次数。工作在特征三的代数闭域。对 $l\ge1$，要检验
$$
  \begin{gathered}
  \deg t=l,\quad\deg v\le l,\quad\deg q=2l+1,\quad
  q(0)=-1,\quad v(0)=0,\quad t\mid qv,\\
           q(1+q)+t(zv^3+z^2 t^3)=0.
  \end{gathered}                                              \tag{620}
$$
按 G592a 先使 $t$ 首一。令 $M=2l+1$，$q$ 的首系数 $c$ 满足 $c^2=-1$。取非零 $\rho$ 使 $c\rho^M=1$。换成 $q(\rho z),\ \rho^{-l}t(\rho z),\ \delta v(\rho z)$，其中 $\delta^3=\rho^{l+1}$。因 $\rho^{2M}=-1$，仍写 $q,t,v$ 时，二者首一且
$$
             q(1+q)=zt(zt^3-v^3) .                           \tag{620a}
$$
零点及整除条件保持，$qv/t$ 在零点是否消失也不改变。这里不需要取根的唯一性。

## G620b　把四次因子分到两边

令 $c_0=\gcd(t,v)$ 首一，$d=\deg c_0$，写 $t=c_0T,\ v=c_0 V$。由 $T\mid q$，置 $Q=q/T$。于是
$$
                Q(1+TQ)=c_0^4 z(zT^3-V^3) .
$$
两个左因子互素。故可写 $c_0=AB$，使 $A^4\mid Q,\ B^4\mid(1+q)$，其中 $A,B$ 均首一。置 $Q=A^4 R,\ 1+q=B^4 S$，则
$$
        B^4 S-T A^4 R=1,\qquad
                  RS=z^2T^3-zV^3 .                           \tag{620b}
$$
$T,A,R$ 在零处都非零。若 $B(0)=0$，仍有 $z\mid S$，称 $j=1$。若 $B(0)\ne0$，则 $V(0)=0$，故 $z^2\mid S$，称 $j=2$。若已知 $(qv/t)(0)=0$，因 $T(0)\ne0$、$q(0)=-1$，无论 $B(0)$ 如何都可要求 $z^2\mid S$。检验 $j=2$ 时允许 $B(0)=0$，放松条件后若仍无解就足够。

取 $i=\deg A,\ k=l-d$，则
$$
 \deg T=k,\quad \deg B=d-i,\quad
 \deg R=l+d+1-4i,\qquad \deg S=2l+1-4(d-i).
$$
只需 $0\le i\le d\le l,\ \deg B\ge2-j,\ \deg R\ge0,\ \deg S\ge j$。对 (620b) 第二式只保留模三不余一的次数，即可消去 $V$。这些都是原问题的必要条件，不把放松后的解直接当成 (620) 的解。
