# 全部单轴组的交换化像

## G2634a　闭式公式

固定 G2632 的一个像，用 $\lambda$ 标记各族，第 $\lambda$ 族有 $a_\lambda$ 个陪集，模数为 $b_\lambda$。对 $e\mid d$ 定义
$$
                    B_e=\operatorname{lcm}_{\lambda:\ e\mid a_\lambda}
                                     b_\lambda ,
$$
空集取一。则 (2631) 中该像的交换化部分为
$$
          \boxed{\quad
            \operatorname{im}T\simeq
                 \prod_{e\mid d} (C_{B_e})^{\varphi(e)} .\quad}        \tag{2634}
$$

## G2634b　同时取对偶基

把经线整数向量 $z$ 视作 $V$ 上的线性函数，以求和配对。每族给出的坐标恰为限制到 $V_{a_\lambda}$ 后，在陪集基上读出的模 $b_\lambda$ 值。按 G2633 逐族作整数可逆基变换。对任一 $\mathcal B_e$ 中的基向量，它的整数值可任意指定，它恰出现在所有 $e\mid a_\lambda$ 的族上。不同族中只需对同一个整数分别取模，故像为阶 $B_e$ 的循环群。不同基向量的值互相独立，得到 (2634)。

因此每一像对群阶的附加因子为 $\prod_{e\mid d}B_e^{\varphi(e)}$。若未选齐各组，G2631 的整数矩阵法仍适用，不能直接套用缺行前的阶。
