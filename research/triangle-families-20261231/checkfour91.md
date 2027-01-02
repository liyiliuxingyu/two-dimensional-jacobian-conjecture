# 四次情形的交叉复核

## G5896a　把除法和整系数计算分开

[quartictri91.py](quartictri91.py) 从任意 $a,b,p$ 计算 $P,Q_i$，代回原参数，单独检查 $p=1,k=0$ 的消元。对 $k\ne0$，用含 $v^{-1}$ 的变换，约去两个已知非零分母，求 $E$ 和两个除式。按 G5892b 解出 $c$ 后得到
$$
 \begin{aligned}
   R&=\frac{-4r(25r-4)(675r^2-108r+4)}{10r-1},\\
   (10r-1)\Delta&=27r^2(25r-4)(75r-8)R .
 \end{aligned}
$$
见[符号输出](quartictri.log)。[TriangleTest.lean](TriangleTest.lean) 在特征零域中保留 $c$，不解出它，验证 G5893a 的整系数恒等式、非零条件、若干系数比较和根差公式。九条局部定理的[依赖](triangletestlean.log)逐条保存。

## G5896b　另从给出的三个参数复查

[triangle91.py](triangle91.py) 只用精确有理数及 $\sqrt2$，检查三条曲线、判别式分解、两个因子的分离条件和各对相交。见[输出](triangle.log)。两种复核分工不同。判别式的局部几何解释及参数规范化仍为手证，不能由脚本的通过推导一般性。
