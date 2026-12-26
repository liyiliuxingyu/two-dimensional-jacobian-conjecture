# 一个行列式积和一个线性和

## G712a　去掉截面一侧的首分量

用 (711) 消去全部有限部分，包括 $C_i$。链上矩阵变成
$$
             H=G-\operatorname{diag}
                      \left(\sum_{a(i)=j}R_i/n_j\right)_{j=1}^d ,
                  \qquad H n=0 .
$$
$H$ 在本章仅表示矩阵。两侧乘 $\operatorname{diag}(n)$，得到路径图的加权 Laplace 矩阵，边权 $n_j n_{j+1}$。删去首行列后，行列式等于各边权的乘积。可把相邻坐标差取作三角换基，不必引用一般的矩阵树公式。除回对角缩放，得到 $H$ 的该余子式是 $n_1/n_d=1/n_d$。乘回所有 $\beta_i$，(710) 在 $E_1$ 处给 $n_1^2=1$，故
$$
                         n_d=\prod_i\beta_i .                 \tag{712}
$$
更一般地，只取 $E_{j+1},\ldots,E_d$ 及连到它们的有限部分。相同计算给该主块的行列式为
$$
        \frac{n_j}{n_d}\prod_{a(i)>j}\beta_i
                          =\frac{n_j}{\prod_{a(i)\le j}\beta_i}.
                                                               \tag{712a}
$$
这是正整数。$j=d$ 时主块为空，结果为一。沿链合计的整除性强于 (711) 的单个整除性。

## G712b　另一种计算只用体积形式

给重数和体积形式的阶补边值
$$
         n_0=n_{d+1}=0,\qquad v_0=-1,\quad v_{d+1}=1 .
$$
截面给二阶极点，故 $v_0=-1$。另一端采用无附加除子的形式阶零，即 $v_{d+1}=1$。具体地，在各 $E_j$ 上用主除子 $f$ 和典范除子 $\operatorname{div}\omega$，再用伴随公式，
$$
 \begin{aligned}
   b_j n_j &= n_{j-1}+n_{j+1}+\sum_{a(i)=j}R_i,\\
   b_j v_j &= v_{j-1}+v_{j+1}+\sum_{a(i)=j}\lambda_i .
 \end{aligned}                                                \tag{712b}
$$
第二行可由 $K\cdot E_j=b_j-2$ 直接核对，少一条链邻边即将缺失的 $v-1$ 计为零。亦有 $v_1=(w-w_0)/h$，将第二行用 $G^{-1}$ 解出即可。

取相邻行列式 $L_j'=n_jv_{j+1}-n_{j+1}v_j$，由 (711a) 得
$$
       L_j'-L_{j-1}'=\sum_{a(i)=j}(n_j-r_i).
$$
左端初值 $L_0'=1$，末值 $L_d'=n_d$，故
$$
                 \boxed{\quad \prod_i\beta_i=n_d=
                        1+\sum_i(\beta_i-1)r_i .\quad}        \tag{712c}
$$
