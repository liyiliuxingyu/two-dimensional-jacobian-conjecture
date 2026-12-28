# 两种横向参数的首项

## G2656a　范数的首项公式

在指定块轴点处，用 $Y_s$ 为参数写
$$
             W-W_P=\lambda_s Y_s^{\delta E}+\cdots .
$$
在 $\mathcal Y$ 选局部参数 $z$ 使 $z^E=W-W_P$。则在 $\mathcal D$ 可取 $w$ 使 $z=w^\delta$，$Y_s=cw+\cdots$ 且 $c^{\delta E}=\lambda_s^{-1}$。将各 $\delta$ 次单位根给出的 $Y_s$ 相乘，得
$$
         \left.\frac{F^E}{W-W_P}\right|_{\mathcal Y,P}
                      =(-1)^{(\delta-1)E}\lambda_s^{-1}.       \tag{2656}
$$
此式不需要在原块上把与单值交换的旋转写成精确的 $Y_s$ 乘单位根。

## G2656b　候选块的同一高度

在选入轴 $i$ 的轴点取 G2143 的参数 $\rho$，$X=\rho^{a_i}$，记 $W-W_P=\lambda_i\rho^{e_i}+\cdots$。由 G2655 和 (2656)，在拉回函数上有
$$
       \left(\left.F/\rho^{e_i/E}\right|_P\right)^E
                         =(-1)^{(\delta-1)E}\lambda_i/\lambda_s .
$$
而 G2143 给 $|\lambda_i|\asymp |S|^{1/D_i}$，$|\lambda_s|\asymp |S|^{1/g_s}$。第二个式子在指定块的开根图上应用，底变量 $Y_s$ 在该点一阶，末线上的次数为 $g_s$。故
$$
               \left|F/\rho^{e_i/E}\right|_P
                  \asymp |S|^{(1/D_i-1/g_s)/E}.               \tag{2656a}
$$
