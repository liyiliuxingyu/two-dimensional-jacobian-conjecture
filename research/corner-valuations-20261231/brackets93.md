# 行列式和两种微分

## G6063a　目标上的括号

用 $\{H,G\}=H_U G_V-H_V G_U$。由 G6049 的定义，
$$
      \{H,G\}^\natural=\frac{Z}{nc}
               (H^\natural_Z G^\natural_W-H^\natural_W G^\natural_Z).
$$
所以对 $0\le\rho\le1$ 有
$$
      D_{\{H,G\}}(\rho)\le D_H(\rho)+D_G(\rho)-\rho
$$
并约定零元次数为负无穷。若各有唯一最高项 $aZ^{s+ki}W^i,bZ^{t+kj}W^j$，且 $sj-ti\ne0$，则必取等。最高项为
$$
            \frac{ab}{nc}(sj-ti) Z^{s+t+k(i+j)} W^{i+j-1}.
$$

## G6063b　与末根作括号

例如 $s>0$ 时 $\{E_s,\tau\}$ 对所有 $0<\rho<1$ 都有唯一最高项 $s Z^{s+k}/(nc)$。$s+k$ 确在 $S$，因为 $k$ 是最大缺口。反复与 $\tau$ 作右括号，则每次首次数增加 $k$，系数乘以上一次首次数再除以 $nc$。

相反，$\{U,V\}=1$ 的两项首角平行，上界不能取等。括号不等式本身并没有排除常雅可比。
