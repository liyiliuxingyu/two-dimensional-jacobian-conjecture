# 奇点处两种二阶行为

## G3385a　根方向二阶项不消失

若 $G_{YY}(0)\ne0$，则 $\deg(J_2/J)=L$。G3371 的对数导数公式中，乘积项次数 $2L-r$ 严格大于 $L$，故
$$
              2L-r\le p+q-2,\qquad 2r\le D\le L .
$$
这推出 $3L\le2(p+q-2)$，由 G3381 排除。注意首项点仍是奇点，此处真正的输入是 $G_{YY}(0)\ne0$ 及 G3384 的阶估计。

## G3385b　根方向二阶项消失

若 $G_{YY}(0)=0$，则 Hessian 可逆给 $G_{XY}(0)\ne0$。又 $G_{YYY}(0)\ne0$，否则四项对 $1,k,k^2,k^3$ 的加权和均零，与四个不同 $k$ 的 Vandermonde 矩阵可逆冲突。

由于 $G_Y$ 阶至少 $2r$ 且其线性部分为 $G_{XY}(0)X$，有 $\operatorname{ord}X\ge2r$，从而 $\operatorname{ord}Y=r$。$G$ 的二次项只含 $X^2,XY$，故 $D\ge3r$。$G_{YY}$ 的线性部分中 $G_{YYY}(0)Y$ 阶恰为 $r$，其余项更高。于是 $\deg(J_2/J)=L-r$。这一次乘积项次数 $2L-2r$ 也严格大于 $L$。得
$$
       2L-2r\le p+q-2,\qquad 3r\le D\le L,\qquad
                           4L\le3(p+q-2) .                  \tag{3385}
$$
另有 $\deg R_*+L=2L-D\le p+q-2-r$。故对每个最高次项 $i$，至少有一个轴因子同时使 $R_*,R_i$ 为单位，若都没有则 $P Q\mid R_* R_i$，与次数冲突。所选轴和因子允许依赖于 $i$。
