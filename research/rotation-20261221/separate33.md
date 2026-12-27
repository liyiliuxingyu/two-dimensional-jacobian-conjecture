# 剩余域里的三种可能项

## G766a　奇偶分离

此章在特征二的剩余域计算，省去上横线。令 $A=E+O$ 为偶次、奇次分解，尤其 $z^3\mid O$。置
$$
                  I=Z+AO+CA+\alpha z .
$$
则 $z^2\mid I$。将 $Z$ 代入 (765a)，利用 $\theta Z=Z_o$、$(A O)_o=E O$，左右同时消去 $A^2O^2$ 和 $CA^2O$，得
$$
        I^2+\alpha z I+CAI+\alpha z AO+\lambda z^2 A+\mu z^3
                         =A^2 I_o .                           \tag{766}
$$
这里和以下 $I_o$ 指完整奇次部分，保留 $z$ 因子。

若 $A$ 为常数，则 $A=C$，(766) 变为
$$
           I^2+\alpha z I+C^2 I_e+\lambda C z^2+\mu z^3=0 .
$$
若 $I\ne0$，其平方的次数至少四且严格高于其余各项，矛盾。故 $I=0$，从而 $\mu=\lambda C=0$。

## G766b　非恒定时也只有偶次

若 $d=\deg A\ge2$，则 $I=0$ 或 $\deg I\le d$。否则设 $\deg I=j>d$，比较 $2j$ 次。$A^2 I_o$ 仅有奇次项，$\alpha z AO$ 至多 $2d+1$，其余项也严格低于 $2j$，只有 $I^2$ 留下。不等式成立后，左侧总次数至多 $2d+1$。右侧若非零，则因 $z^3\mid I_o$ 至少 $2d+3$ 次，故 $I_o=0$。

因此对所有 $A$，(766) 的奇次部分都是
$$
       (\alpha z+C O) I+\alpha z O^2+\lambda z^2 O+\mu z^3=0 .
                                                               \tag{766a}
$$
常数 $A$ 已单独处理。特别当 $\alpha=0$ 时，$z^3$ 系数就是 $\mu$。
