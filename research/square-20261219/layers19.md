# 逐层相容条件与新增参数

## G271a　每一层的线性余维

固定 [G264](leading19.md) 的 $(A,B)$ 和 $R$。解第 $j$ 层时写右侧为 $F_j(k)$，已经移去正层之间的二次项。真实的目标空间为次数至多
$$
                         M=\lfloor(10r+2-j)/r\rfloor
$$
的多项式空间。这从 $L^i w^{10r+2-j-ri}$ 的非负幂条件得出。对 $j\ge r+2$，写 $j=tr+u,\ 2\le u\le r+1$，记 $e=0$ 若 $u=2$，否则 $e=1$。于是
$$
                  M=10-t-e,\quad
        \deg C\le a-t-e,\qquad \deg D\le b-t-1 .
$$
负上界对应零空间。由 G265、G267，核维数 $\kappa_j$ 为零，唯独 G267d 所列目标操作首次出现时为一。故线性像的余维为
$$
 \begin{array}{c|c}
   \text{层号}&\text{余维}\\ \hline
   r+2\le j\le q&t-1+\kappa_j\\
   q<j\le p&b-1+\kappa_j\\
   p<j\le10r+2&M+1 .
 \end{array}                                                 \tag{271}
$$
最后一段是无未知量的检验。第一段中 $j\le2r+1$ 时除第二行的 $j=2r$ 外都为同构。这里余维指在任意右方的线性空间中计数，没有声称代入此前各层生成的右方后给出同样数目的代数独立约束。

## G271b　相容性只需小矩阵

当 $1\le j\le p$，设 $m$ 为 $\deg C$ 的上界。先指定 $C(0)$ 和全部允许的 $D$ 系数。因 $q B(0)\ne0$，在 (264b) 的 $k^i$ 系数中，未知 $[k^{i+1}]C$ 乘 $q(i+1)B(0)$，余项的 $C$ 下标至多 $i$。依次解 $i=0,\ldots,m-1$ 即得 $C$。前 $r+1$ 层实际值域取九次上界，此后取 (271) 的 $M$。剩余方程数为 $b$，前段用 $10-(a-1)=b$，后段用 $M+1-m=b$。所以最大只要处理四行的线性方程。这里的小矩阵只处理每一层的求解，最终仍要验全部方程。

## G271c　首个非零线性系数

下文将多项式归一成常数项一，记 $\widehat B=B/B(0)$，$u_1=[k]\widehat B$。两种情形恒有 $u_1\ne0$。第二行由 G265b。第一行由 G266 的 $e=28$ 对角块可直接判定。其行列式整除 $\mathcal E$ 的 $z^{180}$ 系数，后者由 G267a 可知在所取 $t=p/q$ 非零。若 $u_1=0$，则 $f_8,f_9,f_{10}$ 只需取最高权部分。该块已占满所有权二十八的列，因此代入的全部权二十八单项式都为零，矛盾于四次系数的七次幂非零。此处只用首项约束，没有假设额外的核或差商方程。

## G271d　某个参数第一次出现时

改用 $s=1,\ldots,5$ 表示 $R$ 中 $L^{5-s}$ 的系数编号，即依次 $\eta,\delta,\gamma,\beta,\alpha$。它第一次出现于
$$
      j=sr+1,\qquad N=11-s,\qquad d=p+q-j=Nr+2 .
$$
若在两解中此前层及此前参数都相同，令这一参数的差为 $\Delta$，该层差为 $C,D$，则
$$
           \mathcal L_j(C,D)=2\epsilon\Delta k^{N-1},
               \qquad \deg C\le a-s,\quad \deg D\le b-s .    \tag{271a}
$$
这里 $R^2$ 中含本参数的各项权更低。次数界由支撑直接给出，唯有第一行 $r=1$ 时支撑还可能允许 $[k^{a-s+1}]C$。但 (271a) 的 $k^N$ 系数只含这一项，所乘系数为 $q(a-s+1)-b(p-j)=a-s+1\ne0$，故它必为零。沿 G264c 作变换，
$$
          \Xi=(q B C-p A D)/\epsilon,\quad
          \Theta=(A'D-B'C)/\epsilon .
$$
有 $\deg\Xi\le N,\ \Xi'+d\Theta=2\Delta k^{N-1}$，且 $B'\Xi+qB\Theta=k^{10}D$。令 $z=d/q$，则
$$
     \Xi'-z(B'/B)\Xi
             =2\Delta k^{N-1}-z k^{10} D/B .
$$
在零处乘 $\widehat B^{-z}$ 并积分得
$$
    \Xi\equiv \widehat B^z
         \left(c+2\Delta\int_0^k u^{N-1}\widehat B(u)^{-z}du\right)
                          \pmod {k^{11}},\qquad c=\Xi(0).
$$
设 $H_i=[k^i]\widehat B^z$。若 $s\ge2$，比较 $k^N,k^{N+1}$ 得
$$
       [k^N]\Xi=cH_N+2\Delta/N,\qquad
       0=cH_{N+1}+\frac{2\Delta z u_1}{N(N+1)}.              \tag{271b}
$$
这两个标量关系同时覆盖核消失和有剪切自由度的情形。
