# 任意多个单轴块的联合群公式

## G2631a　剩下一个高度关联矩阵

记 $\mathcal S=\bigcup_i S_i$，定义
$$
         T:\mathbb Z^{\mathcal S}\to\prod_i C_{b_i},
                 \qquad T(z)_i=\sum_{s\in S_i} z_s\bmod b_i .
$$
以 $\nu_i:G_i\to C_{b_i}$ 表示 G2627 的交换化，公共原点按各类各自选择。则在 G2626 的假设下
$$
       \boxed{\quad G=\{(g_i)\in\prod_i G_i:
                    (\nu_i(g_i))_i\in\operatorname{im} T\} .\quad}    \tag{2631}
$$
事实上正向经线生成基本群，各列给出其交换化像。由 (2630)，给定这些像后其余分量可任意调整。

## G2631b　群阶及单独实现

因此
$$
             |G|=|\operatorname{im}T|\!
                    \prod_{i:\ t_i>1} L_i^{n_i-1}\frac{n_i!}{2}
$$
其中每个因子按 $L_i^{n_i-1}(n_i!/2)$ 计。给定高度集合和模数，可把关联矩阵同对角列 $\operatorname{diag}(b_i)$ 并列，取整矩阵 Smith 标准形。其满秩不变因子之积是 $\operatorname{im} T$ 在目标中的指数。

若只要求固定所选的其他各类，每类均可单独实现其 $Q_i$，以及交换化坐标中其余分量为零的一切允许值。若还需逐点固定未选轨道，(2631) 给出必要条件，充分性另需检验那些轨道。
