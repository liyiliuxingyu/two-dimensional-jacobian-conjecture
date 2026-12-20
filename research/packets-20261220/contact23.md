# 用共同前缀表示矩阵

## G425a　早一层和晚一层

回到 G416 的独根情形，仍允许另一方向的分歧像。只选 $t$ 极轴中的真分歧轴为行。假设无序片对传递。采用 G423，令
$$
       \lambda_0=1-l/N,\qquad
                 \lambda_i\ge 1-1/N .
$$
较晚截断须满足 G421c 的局部结论，必要时可以将所需的双盘再缩小。G422 总能给出允许的选择。按 $U^{-1}$ 计，令 $\delta_{aa'}$ 为第 $a$、$a'$ 两个细截断的首差阶，同一个时取正无穷。定义
$$
 \begin{aligned}
     C&=-\sum_{a,a'}\min(\delta_{aa'},1),\\
     Z_*&=\sum_{a\ne a'}\max(0,\delta_{aa'}-\lambda_0),\\
     C_0&=C+l/h+Z_* .
 \end{aligned}                                                \tag{425}
$$
此处 $a,a'$ 遍历 $N/h$ 个细截断。记 $\mathbf n=(n_i)_i$，$n_i=hK_i/B$。每个细截断在第 $i$ 行有 $n_i$ 个高度，所以 $I^0=C_0\mathbf n\mathbf n^{\mathsf T}$。细截断不同的高度对给 G424 的长度矩阵贡献恰为 $Z_*\mathbf n\mathbf n^{\mathsf T}$，因为它们的首差早于 $1-1/N$。其余来自相同细截断，记为
$$
                  E=(C+l/h)\mathbf n\mathbf n^{\mathsf T}-I .
$$
$E$ 正半定，因为它是每个细截断内分别合并的例外组合的 Gram 矩阵之和。

由 G418c，取 $m=h\alpha$ 的片集，则 (424) 给
$$
    \boxed{\quad
       \operatorname{diag}(A_i)
          \succeq C_0\mathbf n\mathbf n^{\mathsf T}
                       +(\Gamma-1)E,\qquad
                      \Gamma=\gamma(m).\quad}                 \tag{425a}
$$
确实细截断相同给投影内积 $\Gamma$，不同而同过较早标记点则给一。若有选定行，必有 $m\ge2$。即使 $\Gamma<1$，原始形式 $\operatorname{diag}(A_i)-I\succeq\Gamma E+Z_*\mathbf n\mathbf n^{\mathsf T}$ 仍有意义。

## G425b　二重轴的改进

在 G419 下，可改用
$$
            \Gamma=1+\frac{\gamma(P_a)-1}{g},\qquad
                  P_a=m/g .
$$
这里每条轴单列，标记为一个换位，必落在 G420 的一个圆盘内。竖盘的基本群在局部补集的基本群中的像是正规子群。确实投向穿孔底盘是局部平凡纤维丛，各个像支的高度随底点在小盘内部运动，彼此不交，故纤维群的像是到底盘群之核。因而整个局部群保持竖盘群的轨道划分，所需的内部片组正是 $g$ 个圆盘的轨道。G424b 的平均投影适用。它相对 $\gamma(m)$ 的增加量为
$$
       (M-1)(M-2)\left(\frac1{g(P_a)_2}-\frac1{(m)_2}\right)
                           \ \ge\ 0 .
$$
只有一个圆盘时两者相同。不需各圆盘的单值群独立。

## G425c　显式的首项下界

记 $b=B/h,\ v=l/h$。则
$$
   \boxed{\quad C\ge(pq-p-q)b^2+
              v\{b-\gcd(b,v)\}\ \ge\ (pq-p-q)b^2+b-1 .\quad}   \tag{425b}
$$
固定一个细截断。其余截断中 $pb-b$ 个在首项就分开，阶为 $-q/p$。至多 $\gcd(b,v)$ 个包括自身在内能同时保持首项及 $c_{N-l}$ 项。因为 $pb$ 个截断按 $U^{-1/(pb)}$ 的旋转取值，这两项的指数为 $-qb$ 和 $pb-v$。故其余 $b$ 个中至少 $b-\gcd(b,v)$ 个首差不晚于 $1-l/N$。其余用上界一。乘回 $pb$ 即得第一界。第二界由 $1\le v<b$ 及 $v(b-v)\ge b-1$。本式没有把 $H^-$ 和 $h$ 混用。

## G425d　多叶二重轴的精确核

设 G419 下有至少两个末组，故全部 $K_i<B$。此时每一高度的 $U^{-(1-1/N)}$ 项为零，因 $pK_i<N$ 而该幂的最小分母为 $N$。在 $1-1/N$ 与一之间也不可能有项。$U^{-1}$ 项为零，因为它在本原像的所有共轭上系数相等，而全部共轭之和是 $U$ 的多项式。于是两个有相同细截断的高度，其首差阶至少为
$$
                    1+1/\max(pK_i,pK_j).
$$
这仅用两套分母，不要求计算第一次非零差的系数。

采用 (422a)，两者所选截断的较小者恰为此值。因此
$$
         I=C\mathbf n\mathbf n^{\mathsf T}-L,\qquad
         L_{ij}=\min(n_i,n_j),\qquad
         E=(l/h)\mathbf n\mathbf n^{\mathsf T}+L .
$$
确实相同细截断的高度对一共有 $pb\,n_i n_j$ 个。代入 (425a) 得
$$
 \boxed{\begin{aligned}
  &\operatorname{diag}\big((M-1)(M-4)+(M-1)(M-2)c_i\big)\\
  &\qquad\succeq
      (C+Z_*+\Gamma l/h)\mathbf n\mathbf n^{\mathsf T}
                         +(\Gamma-1)L .
 \end{aligned}}                                               \tag{425c}
$$
矩阵 $L$ 的正半定性也可由区间 $[0,n_i]$ 的指示函数看出。$c_i$ 是第 $i$ 条轴的像在有限参数处的切向消失总阶。若若干轴同像，其 $c_i$ 相同。这里没有把这些轴合成一行，故可使用圆盘内部片对的平均。用 G389 的联合片集时，一个标记可能跨越若干圆盘，需另算投影。

系数 $C+Z_*+\Gamma l/h$ 可直接以 (425b) 的下界再加 $\Gamma l/h$ 代替，仍是必要条件。公式只涉及原矩形、各极轴、群次数与有限奇点，即使有其他方向分歧像也可使用。
