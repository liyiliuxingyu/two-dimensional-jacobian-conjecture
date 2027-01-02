# 两个负向三角形的五项标准式

## G3339a　两条本原关系

现在恰有五项，每四个指数点仿射无关，每条棱两端的 $k$ 不同。由 G3338 按 $k$ 严格递增排序。将 $F$ 除以第 2 项，把新指数仍记为 $u_i$，有 $u_2=0$。方程写成
$$
        1+A W^{-a}+B W^{-b}+C W^c+D W^h=0 ,
        \quad a>b>0,\quad h>c>0 .                             \tag{3339}
$$
$A,B,C,D$ 是含非零常系数的 $s,z$ 单项式。此处重新使用字母 $A,B$。取
$$
 \begin{aligned}
  &a=g_1 U,\quad b=g_1 V,\quad L=U-V,\quad \gcd(U,V)=1,\\
  &c=g_2 E',\quad h=g_2 T,\quad R=T-E',\quad \gcd(E',T)=1 .
 \end{aligned}
$$
为区别于源函数域，这里用 $E'$ 表示正整数。由 (3335b)，令 $v=(e,-d,0)$，则
$$
                  V u_0-U u_1=\sigma v,\qquad
                 -T u_3+E' u_4=\theta v,                    \tag{3339a}
$$
其中 $\sigma,\theta$ 各为 $1$ 或 $-1$。写 $\epsilon=-\sigma\theta$，则
$$
                  m=(V,-U,L+\epsilon R,-\epsilon T,\epsilon E')
                                                                \tag{3339b}
$$
生成矩阵 $(1,u_i)$ 的整数核。两段零和以及 (3339a) 保证它在核中，首两项互素保证本原性。每四点仿射无关保证 $m_i$ 均非零。

## G3339b　临界平面和五条线

沿用平移后的单项式 $Z_i$ 及系数 $c_i$。将 $(Z_0:\cdots:Z_4)$ 看作射影坐标。临界平面
$$
              H=\{\textstyle\sum z_i=\sum k_i z_i=0\}
                    \subset\mathbb P^4
$$
中五条坐标线 $L_i=\{z_i=0\}\cap H$ 两两不同且无三线共点。因为余下两列的 $k$ 不同，三项为零就迫使五项全零。记 $p_{ij}=L_i\cap L_j$。
