# 首值趋一的额外零点与最低阶的真实取值

## G2232a　用各近支的实际阶

仍取 $\xi^N=1/w_*$。由 [G2207](../boundary-orders-20261226/both50.md) 各普通分量上 $w-w_*$ 都不恒零。因此
$$
                 h_\rho=\operatorname{ord}_{\xi}(w_\rho/w_*-1)
$$
为有限整数，且 $h_\rho\ge H_0$。G2218 还说明，当且仅当 $D(\rho)\ne D(1)$ 时 $h_\rho=H_0$。令 $H_C=\min_{\rho\in I} h_\rho$，空集取无穷大。G2231 的证明只需 $kH_C>h$。若 $H_C>h$，则从 $k=1$ 起就可使用 (2231)，故
$$
                         S_1=\cdots=S_{\lfloor h/N\rfloor}=0 .
$$
这里 $k=1$ 时包含 $c_i=1$ 的项。此时至少有 $\lfloor h/N\rfloor+1$ 个互异首值。

## G2232b　按有限零点总阶写成等式

令 $R$ 为 $c_i=1$ 的标号数，$Z_C$ 为 $w-w_*$ 在有限处的总零阶。在 $c_i=1$ 处设 $e_i=\operatorname{ord}_{\xi}(w_i-w_*)$。G2186、G2189 给 $0\le e_i\le h-N$。则
$$
      N(b_0-R)= Z_C+\sum_{\rho\in I}(h_\rho-N)
                            +\sum_{c_i=1}e_i .                 \tag{2232}
$$
全式只用完备正规化上主除子的次数为零。特别 $D(\rho)=D(1)$ 的每个标号至少多耗一个零阶。若使用 (2231) 的严格不等式作为排除条件，应先检查 $kH_C=h$ 的边界，此时近支可能贡献同阶项。
