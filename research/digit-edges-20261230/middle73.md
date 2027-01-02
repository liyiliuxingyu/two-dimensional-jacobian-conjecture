# 至多一列需要比较两种代价

## G4461a　上方数位的奇偶性

设 $\eta_i=\lfloor n/P_i\rfloor\bmod2$，则 $\eta_i\equiv\delta_i+\eta_{i+1}\bmod2$。在 $zP_i>1$ 的连续高位，由 G4460 从高向低推出 $\gamma_{i+1}=\eta_{i+1}$。低位 $zP_i<r$ 已有 $\gamma_{i+1}=0$。

因 $\pi r>1$，至多一个下标 $i$ 满足 $r\le zP_i\le1$。若没有这样的下标，所有进位和 $y_i$ 都确定，不会有并列的最小项。

## G4461b　中间列的选择

若有这样的 $i$，则 $\gamma_i=0,\ \gamma_{i+2}=\eta_{i+2}$。当 $\gamma_{i+1}=0$ 时，$(y_i,y_{i+1})=(\delta_i,\eta_{i+1})$，改变为一时这两位取反。因此一相对零的代价差为
$$
        \pi-1+(1-2\delta_i)w_i+(1-2\eta_{i+1})w_{i+1}.
$$
若 $\eta_{i+1}=0$，差严格为正。若 $\eta_{i+1}=1$，则差是
$$
      \begin{cases}
        (\pi-1)(1-zP_i), &\delta_i=0,\\
        (\pi+1)(r-zP_i), &\delta_i=1 .
      \end{cases}
$$
所以只有上方奇且相应差为零时，才有两个最小配置。这里 $\eta_{i+1}$ 使用的是整个高位整数的奇偶性，仅取 $n_{i+1}$ 的奇偶性会误判。
