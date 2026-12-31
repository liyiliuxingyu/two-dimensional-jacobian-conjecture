# 精确核对无穷系数的运动

## G5959a　导数行列式中的结式

对 G5940 考虑线性映射
$$
        (\delta X,\delta Y)\longmapsto X'\delta Y-Y'\delta X
$$
值域取次数至多 $m+n-1$ 的多项式。先用最高两次项去掉 $\delta Y$ 的最高两个系数，主元都是 $n$。剩余部分正是 $X',Y'$ 的 Sylvester 映射，故总行列式为 $\pm n^2\operatorname{Res}(X',Y')$。若公因子次数为 $k$，核由 $(X'/H,Y'/H)$ 乘以次数小于 $k$ 的多项式给出，$H$ 为最大公因子。除以 $X'$ 并代入归一反演给可逆三角变换，故 Laurent 系数的微分有相同的秩。

## G5959b　次数六与四

试取 $X=u^6+u,\ Y=u^4$。消去式的行列式按脚本的列序是 $36864$。对于 G5941 的参数 $\lambda$，由 G5942 的恒等式逐阶线性求解，先得到
$$
 \begin{aligned}
 X_\lambda&=X+9u^2\lambda-81u^3\lambda^2+1458u^4\lambda^3
                                   +O(\lambda^4),\\
 Y_\lambda&=Y+6\lambda-54u\lambda^2+972u^2\lambda^3
                                   +O(\lambda^4).
 \end{aligned}
$$
在 [jetmotion91.py](jetmotion91.py) 中用有理数算到六次，并重代行列式至模 $\lambda^6$。有限项只用于检验系数，解析族的存在由 G5940 给出。
