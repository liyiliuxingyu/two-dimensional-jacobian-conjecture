# 用最高的四个系数消去第二个目标

## G849a　三个未知多项式和一个常数

沿 G848，允许将 $V$ 减去常数倍的 $U$ 使 $d'(0)=0$，再平移使 $c(0)=m(0)=0$。用 $a,b,c$ 和 $g_3$ 作输入，$a'(0)=0$，$g_1,g_2$ 按 (848a) 定义。由 (848) 唯一求得 $d$，包括 $d(0)=a(0)$。接着取 $f^4,f^3$ 系数，
$$
 \begin{aligned}
    (2-3\theta)e&=-g_2-(4\theta-1)b+2ad'-3da',\\
    (1-3\theta)l&=-g_3-4\theta c+2ae'+bd'-3db'-2ea' .
 \end{aligned}                                               \tag{849}
$$
两行在每个非负整数次数上可逆。再令
$$
         K=-2al'-be'+3dc'+2eb'+la' .
$$
$f^2$ 一行恰为 $3\theta m=K+g_4$，所以 $g_4=-K(0)$，非恒定部分逐次给出 $m$。

## G849b　最后两行

只需再检验
$$
 \begin{aligned}
         -2am'-bl'+2ec'+lb'&=-g_5,\\
                    -bm'+lc'&=-g_6 .
 \end{aligned}                                               \tag{849a}
$$
即两个左端都为常数，且第二个不为零。反代便恢复 G848 的全部输入。反向构造允许任意次数。必要方向还有
$$
 \begin{gathered}
        \deg a\le r+1,\quad\deg b\le2r+1,\quad\deg c=3r+1,\\
        \deg d\le r+1,\quad\deg e\le2r+1,\quad
                  \deg l\le3r+1,\quad\deg m=4r+1 .
 \end{gathered}                                               \tag{849b}
$$
其中等号由 G847a 关于 $T$ 的最高系数给出。以上递推没有把 $g_1$、$g_2$ 或某个中间式当作非零常数。
