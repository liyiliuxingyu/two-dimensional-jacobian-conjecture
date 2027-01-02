# 跨层还要检验相反符号的交数

## G6127a　把同层行先合并

只看所选行。对每个非空层定义
$$
         P_j=\sum_{\lambda\in j}B_{1,\lambda}a_\lambda^2,\qquad
         Z_j=\sum_{\lambda\in j}a_\lambda^2/\mathcal A_\lambda .
$$
设 $K_{jj}=k_j$，$j<l$ 时
$$
             K_{jl}=K_{lj}=b_j b_l(w+C_j+\alpha_{j+1}/b_j).
$$
则 G6124 和 G6117 各自等价于
$$
        K+\operatorname{diag}(M/P_j)\succeq0,\qquad
         \operatorname{diag}(1/Z_j)-K\succeq0 .
$$
确实给定各层 $y_j=\sum_{\lambda\in j} a_\lambda x_\lambda$，由加权 Cauchy 不等式，二次型对角部分 $\sum x_\lambda^2/B_{1,\lambda}$ 的最小值是 $\sum y_j^2/P_j$，另一种对角的最小值同理。各层都可分别取等。

## G6127b　一个必须留出的严格余量

任取两层 $j<l$，由 G6119 有 $K_{jl}^2>k_j k_l$。第一个条件给
$$
   M^2+M(k_j P_j+k_l P_l)
                  \ge (K_{jl}^2-k_j k_l)P_j P_l .
$$
第二个条件则给 $(1/Z_j-k_j)(1/Z_l-k_l)\ge K_{jl}^2$。不能把 $K$ 当成正半定核。特别是 G6119 的非负向量检验没有涵盖第一个条件中两个层系数异号的情形。

[SheetBounds.lean](SheetBounds.lean) 的[九条定理](sheetboundslean.log)及 [sheetcost93.py](sheetcost93.py) 的[精确计算](sheetcost.log)核对了矩阵化简及片数界中的部分等式与不等式。两组条件都以有限中间覆盖的实际支撑为输入。还缺少把层数据、树型和高次奇异参数一起排完的论证。以上结果未给出二维雅可比猜想的一般解答。
