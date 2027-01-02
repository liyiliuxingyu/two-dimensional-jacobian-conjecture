# 首层障碍旁边的两个系数

## G4084a　连续项不同时为零

定义 $C_j(\theta)=[t^j]F^\theta$，$j<0$ 时取零。由 $F (F^\theta)'=\theta F' F^\theta$ 得
$$
     j C_j(\theta)=(\theta-j+1)C_{j-1}(\theta)
                         +b(2\theta-j+2)C_{j-2}(\theta).
$$
若 $2\theta$ 非整数，两个相邻非负下标的系数不可能同时为零。否则向下递推到 $C_0=0$，与其为一矛盾。

## G4084b　归一化三联项

由 G4083，$C_n(\alpha)=0$。置 $l=C_{n-2}(\alpha-1)$。利用
$$
             (F^\alpha)'=\alpha(1+2bt)F^{\alpha-1},
               \qquad F^\alpha=F F^{\alpha-1}
$$
得 $C_{n-1}(\alpha-1)=-2bl$，$C_n(\alpha-1)=bl$。因 $3\nmid h$，$2(\alpha-1)$ 非整数，故 $l\ne0$。

以后记 $A=F^{\alpha-1}/l$，则按下标 $n-2,n-1,n$，
$$
                        (A_{n-2},A_{n-1},A_n)=(1,-2b,b).
$$
且 $A_n A_{n-2}-A_{n-1}^2=b(1-4b)\ne0$。后文所有 $Z_i$ 可统一除以 $c_0\alpha l$，此操作只用于零或非零的判断。
