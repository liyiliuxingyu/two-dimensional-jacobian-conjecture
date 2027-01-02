# 两个等价的进位代价

## G4458a　按列相加

令 $n_i,k_i,y_i$ 为第 $i$ 个低位数码，个位从 $i=0$ 开始。记
$$
 n_i=2c_i+\delta_i,\qquad \delta_i\in\{0,1\},\qquad g=(\pi-1)/2.
$$
从 $k+k+y=n$ 读进位 $\gamma_i$，有
$$
       2k_i+y_i+\gamma_i=n_i+\pi\gamma_{i+1},\qquad
       \gamma_0=0,\quad \gamma_i\in\{0,1,2\}.
$$
只有有限多个非零位。数位等式相加给
$$
            2s_\pi(k)+s_\pi(y)-s_\pi(n)=(\pi-1)\sum_{i\ge0}\gamma_{i+1}.
$$

## G4458b　消去不同的数位

记 G4457 右边的代价为 $L$。令 $w_i=1+zP_i$。由上段，消去 $s_\pi(y)$ 得
$$
               L=\sum_{i\ge0}\big((\pi-1)\gamma_{i+1}-w_i k_i\big).
$$
若反过来消掉 $s_\pi(k)$ 和 $k$，则
$$
       2L=\sum_{i\ge0}\big((\pi-1)\gamma_{i+1}+w_i(y_i-n_i)\big).
$$
前式在 $z\le0$ 时容易控制。后式适于 $z>0$，此时 $w_i$ 严格为正，先不检查能否恢复出 $k_i$，可以得到一个只有两种取值的最小化问题。必须在最后验证最小配置确实能恢复。
