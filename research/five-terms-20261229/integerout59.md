# 第一类的整数限制不能满足二倍次数上界

## G3365a　把两轴高度代入本原关系

承 G3364，置 $\alpha=(A_0)_P-a_P,\ \beta=(A_0)_Q-a_Q$，均为非负整数。$P$ 轴有两个实际整数阶值 $t_0>t_1$，$Q$ 轴有唯一实际阶值 $t_Q$。令
$$
          \Delta=t_0-t_1,\qquad \sigma=C_Q+k t_Q-a_Q .
$$
由两条上边界链，$a_P=C_P+k t_0$，$C_P+k t_1=D_P+n t_1$，$a_Q=D_Q+n t_Q$。故 (3364) 的第一坐标为严格正的 $(n-k)(\alpha+k\Delta)$，定出正号。两坐标依次给
$$
      g_* e=(n-k)(\alpha+k\Delta),\qquad
      n\sigma=g_* d+(n-k)\beta .                            \tag{3365}
$$
特别 $\sigma\ge1$。在每条 $Q$ 分量上 $R_3$ 的阶都是 $\sigma$，故 $Q^\sigma$ 整除多项式 $R_3$。由 $dq=ep$ 得
$$
            L\ge\sigma q\ge \frac{g_*d q}{n}
               =\frac{g_*e p}{n}
               \ge\frac{k(n-k)}{n}p .
$$

## G3365b　最后的单位差

与 (3364a) 合用，
$$
           2<\frac{p+q}{L}
              \le\frac1k+\frac1{n-k}+\frac1\sigma .
$$
因为 $k\ge2$，若 $n-k$ 或 $\sigma$ 之中任何一个至少为二，右端都至多为二。故 $n-k=\sigma=1$，从而 $g_*=1$。由 $L\ge q$ 与 (3364a) 得 $p>q$，即 $d>e$。于是
$$
                         k+1-\beta=d>e=k\Delta+\alpha .
$$
只能有 $\Delta=1,\ \alpha=\beta=0$。这意味着 $A_0$ 的两个目标指数都不超过 $A_1$ 对应指数，且至少一个严格小。于是 $\deg A_0<\deg A_1$，与中央方向恰好选中 $A_0$ 矛盾。第一类也被排除。
