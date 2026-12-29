# 指定棱端点与棱外顶点同次

## G3516a　只用整数消去根

从 G3514b 的剩余情形取
$$
             f(S)+X+Y=0,\qquad f(0)\ne0,\quad \deg f=d\ge1,
$$
第三列为 $(\sigma,0,j)$，$\sigma j\ne0$。必要时用 $1/w$，令 $\sigma>0$。置 $\ell=\gcd(\sigma,j)>0,\ a=\sigma/\ell,\ b=j/\ell$。则
$$
    X=cP^x Q^y,\qquad Z=Y^a/S^b=c'P^r Q^s,\qquad
                   N=xs-yr\ne0 .
$$
这是由三行独立得到。后文允许交换 $P,Q$。记 $p=\deg P,\ q=\deg Q$，并令 $\rho=x p+y q,\ \tau=r p+s q$。本组着重处理 $a\ge2$。此时 $\gcd(a,b)=1$ 自动排除 $b=ad$，且 $b$ 不等于任何 $a$ 的整数倍。这一组不依赖 G3263。

## G3516b　临界参数

在三维环面令 $S=t$，记 $J=aS f'(S)+bY$。方程连同 $J=0$ 给
$$
   X=A(t)=\frac ab t f'(t)-f(t),\qquad
   Y=B(t)=-\frac ab t f'(t),\qquad Z=B(t)^a/t^b.             \tag{3516}
$$
$A,B$ 都有次数 $d$。$A(0)=-f(0)$，$B$ 在零处的阶 $m$ 正是 $f-f(0)$ 的阶。在 $f$ 的每个非零根处，$A,B$ 的公共阶恰为根重数减一，其他地方没有公共根。因此有 $A$ 的非零根不是 $B$ 的根。也有无穷多个 $t$ 使得 $t,A(t),B(t)$ 全不为零。
