# 任意横截指数的联合指标矩阵

## G385a　每条轴各有一行

采用 G382–384。另假设 $G$ 在无序二元子集上传递，按 [G371](../orbits-20261220/giant21.md) 的手证，这在本原情形成立。写 $(a)_2=a(a-1)$。对每条轴 $C_i$ 用
$$
 t_i=M-s_i,\quad d_i=\frac{(s_i)_2}{(t_i)_2},\quad
       \rho_i=\frac{(M-1)(M-2)}{(s_i)_2(t_i)_2}.
$$
有 $s_i\ge2$，且 $t_i\ge2$。若另有一条轴，直接用 (368)。若只有一条，则由 G368b–c 有 $2s_i\le M$。记
$$
 \begin{aligned}
   T_{ii}
      &= \frac{h_{B_i}}{d_i}-2\delta_{B_i}
            +\left(1-\frac1{d_i}\right)\frac{\Delta_i}{s_i}
            +\frac{\rho_i}{d_i}\Omega_i,\\
   T_{ij}&=-I_{B_iB_j}\qquad (i\ne j).
 \end{aligned}
$$
则
$$
                     \boxed{\qquad T\succeq0 .\qquad}          \tag{385}
$$
用 G384b 的上界替换各 $\Omega_i$，仍给一个只依赖列明的局部数据和标记高度的必要条件。若两条轴同像，混合项是 $-b_B$，不要求该数非正。

取四个互异有序标号 $a,b,c,d$，定义
$$
       Z(S)=({\bf1}_{a\in S}-{\bf1}_{b\in S})
             ({\bf1}_{c\in S}-{\bf1}_{d\in S}) .
$$
对每一条轴，$\sum_S Z(S)D_{C,S}$ 推到 $X$ 为零。事实上各对标号同时被包含的加权次数都相等，由传递性和 (383) 的标记在整体共轭下同步变化得到。故对任何实数 $u_i$，
$$
             \sum_i\frac{u_i}{(s_i)_2}\sum_S Z(S)D_{C_i,S}
$$
在 $Z'$ 上与目标充足类的拉回正交。数值拉回新增的例外曲线在目标上推为零。由指标定理，其平方非正。

## G385b　对全部有序四标号取平均

置 $P=M(M-1)(M-2)(M-3)$。若 $S,T$ 不交且大小为 $s_i,s_j$，则 $\mathbb E[Z(S)Z(T)]=4(s_i)_2(s_j)_2/P$，由两对标号各有一个进入 $S$、另一个进入 $T$ 得证。故 G383b 使不同轴的混合项只涉及 $I_{B_iB_j}$。

若 $|S|=|T|=s,\ t=M-s,\ a_0=|S\cap T|$，则
$$
       \mathbb E[Z(S)Z(T)]=\frac{4(s)_2(t)_2}{P}K(a_0),
$$
其中略去轴下标，有
$$
 \begin{aligned}
 K(a_0)&=\frac{(a_0)_2}{(s)_2}
            -\frac{2a_0(s-a_0)}{st}+\frac{(s-a_0)_2}{(t)_2}\\
       &=1+(d_i-1)\frac{s-a_0}{s}-\rho_i a_0(s-a_0).
 \end{aligned}                                                 \tag{385a}
$$
确实把四标号权写为行和为零的对称边权在集合内的和。给定 $S$，均匀取交集大小为 $a_0$ 的 $T$，则 $S$ 内、横跨、外的总权分别为 $Z(S),-2Z(S),Z(S)$，各乘相应边被选中的概率即第一行。同时平均四标号与固定四标号后同时重排两个集合等价。又 $\mathbb E Z(S)^2=4(s)_2(t)_2/P$。第二行直接通分。

最后由 (384a–b)，
$$
 \begin{aligned}
 \sum_{S,T} K(a_{ST})J_{ST}
      &= b_B+(d_i-1)(2\delta_B-\Delta_i/s)-\rho_i\Omega_i\\
      &=-d_i T_{ii}.
 \end{aligned}
$$
故前节的平均平方为 $-4g\,u^{\mathsf T}T u/P$，证明 (385)。全部标记权都在**同一个**四标号下计算。如果各行独立重排，混合项会错误地变成零。

## G385c　核对旧公式

像的各支都光滑时，每轴 $f=1,\ \Delta=\Omega=0$，故只剩 $h_B/d_i-2\delta_B$。这与 [G10](../seven-20261214/immersed4.md) 选择一条轴时一致。若同像有多条轴，G10 使用整条像的支撑，(385) 使用不同轴的独立权，二者都可检验。

若某像上只有一个二重轴，$s=2,\Delta=0$，记 $c_B=\sum_\alpha(r_\alpha-1)$。则
$$
            T_{ii}=\binom{M-2}{2}h_B-2\delta_B
                             +(M-1)(M-2)c_B .
$$
与 (376b) 完全相同。若有多个二重轴，(385) 尚未保留同时跨两轴的端点对，还可增加权。
