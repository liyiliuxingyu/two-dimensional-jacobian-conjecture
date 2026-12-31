# 非对角的第一次变化不能消失

## G5832a　先用实际根相减

令 $S=u_\lambda+u_\mu,\ D=u_\lambda-u_\mu$。因 $n$ 为奇数，G5831 左边等于
$$
    (S+\Delta_\mu)(D-\Delta_\mu)^n
         -(S+\Delta_\lambda)(D+\Delta_\lambda)^n .
$$
零次项严格相消。一次项为
$$
    D^{n-1}\big[D(\Delta_\mu-\Delta_\lambda)
                    -nS(\Delta_\mu+\Delta_\lambda)\big] .
$$
两个或更多 $\Delta$ 的项至多 $n+1-6=n-5$ 次，因为每个都把一次的根换成负二次的差。此处先用实际 $S,D$，没有把两个大项分别截到首项再相减。

## G5832b　由根的首项读出矛盾

除以 $r^{n-2}$ 取极限，一次项给
$$
 -\frac{2b}3(\lambda-\mu)^{n-1}
           \big((\lambda-\mu)^2+n(\lambda+\mu)^2\big).
$$
不同三次单位根满足 $\lambda^2+\lambda\mu+\mu^2=0$，故括号等于 $(n-3)(\lambda+\mu)^2$。因 $b\ne0,\ n=2m-1>3$，该值非零。G5831 右边经同样除法趋于零，矛盾。

由此排除 G5829 的所有二倍数。论证只比较两条对应的三次参数线，不使用 G5816 的零点上界或 G5820 的行列式。
