# 由相对微分计算闭包的算术亏格

## G2060a　避免预设无穷处光滑

记 $\delta_{\rm fin}(C)$ 为曲线 $C\subset\mathcal S$ 在有限部分所有点的正规化余长之和，$\delta_{\rm all}=\delta_{\rm fin}+\delta_\infty$。取直纹面投影 $\pi$。有理相对微分 $dw$ 在第二图为 $T^m dZ$，沿无穷截面有二阶极。因此
$$
             \Omega^1_\pi\simeq\mathcal O(m f_0-2J_\infty).
$$
对 $\overline C$ 的局部方程取纤维方向的微分，在曲线本身上得到
$(\mathcal O(\overline C)\otimes\Omega^1_\pi)|_{\overline C}$ 的截面。因为方程乘单位后，其微分模方程只乘相同的单位。截面不恒零，因 $L$ 在曲线上非常值且特征零。

将截面拉到正规化。在每点取局部基线坐标及纤维坐标，由 G2033a，其零阶为该支的导子指数加到底的分歧阶。导子指数求和为 $2\delta_{\rm all}$，投影分歧阶求和为 $2g_C-2+2P_C$。按 G2055a 计算线丛次数，得
$$
        2g_C-2+2\delta_{\rm all}=
            2P_C B_C-mP_C^2+(m-2)P_C-2B_C.                  \tag{2060}
$$

## G2060b　将无穷余长全部消去

代入 (2058a)，并记 $\mathcal Q(C)=\mathcal Q(C,C)$，得
$$
 \begin{aligned}
   2g_C-2+2\delta_{\rm fin}(C)
      ={}&\mathcal Q(C)-P_C+(m-1)V_C\\
          &-Nu_C-(\sigma+1)v_C-(\sigma-1)\beta v_C .
 \end{aligned}                                                 \tag{2060a}
$$
右侧是偶数且至少为 $-2$。若在有限处还有交点数据，应用真实的余长下界，不能一律取零。自变量为一条全局不可约曲线，而该曲线在同一个源点上仍可有多个分析支。
