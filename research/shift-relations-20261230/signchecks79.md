# 分开核验不等式与系数

## G4950a　形式核验的输入边界

[CentralBounds.lean](CentralBounds.lean) 验证 $v,w$ 的有理不等式、四阶配对差的上下界、余集的两权和、三权和及单点加权估计。pairSum 以有序异标号的和除以二，tripleSum 允许在重复坐标上把被加数取零。[十五条输出](centralboundslean.log)均逐条列出公理。

[LeadingRange.lean](LeadingRange.lean) 的 inductionBound 允许任意带自然数次数的指标类型，给定线性项和二次项的非负权、低次依赖及 G4949a 的三个比较界，形式推出 G4949b 的系数范围。见[五条输出](leadingrangelean.log)。两份文件没有形式化由积分至 G4947 的计数，也没有在 Lean 中将具体系数族实例化到该抽象定理。

## G4950b　另一套递推

[momentcheck79.py](momentcheck79.py) 对 287 个有理权配置从 $S_*^2$ 的系数直接解出 $[I]S_*$，另算 $[I]L$，比较其比值。单变量则令 $P=S_*^2$，在已知前四次系数的情形用 $2P S_*'=P' S_*$。设系数为 $p_i,s_i$，有
$$
                2n s_n=\sum_{i=1}^{\min(4,n)}(3i-2n)p_i s_{n-i}.
$$
用这个短递推取十一种单权，最大测试至 2000 阶，见[实测](momentcheck.log)。早期逐项平方的高阶试算耗时过长，已改用此式。有限检验用来发现系数和计数差错，任意次数的结论依赖前面的归纳。
