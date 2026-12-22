# 不开根的端点证明

## G795a　在任意特征二的域中作 Bézout 组合

对 G793 给出第二个证明。令 $B'=O/z$，$P=a+h E B'$。仍取 $y=E_*,v=O_*$。以 $\mathcal R$ 表示 (793) 的右侧。考虑
$$
      C=h E y A+h O^2v+h A(y^2+v^2)+a z(O+v) .
$$
在特征二中直接展开，
$$
               \mathcal R=a z O^2+z P O(y+v)+A C .           \tag{795}
$$
$P$ 与 $z$、$B'$ 分别互素。因为 $B'$ 是 $z$ 的倍数，取 $a$ 的逆，把 $P=a+hE B'$ 分别写成与它们的 Bézout 关系即可。故 $P$ 与 $azO^2$ 互素。再代 $\mathcal R=0$，得 $A,P$ 互素。与 G793b 一样，$A^2\mid B'^2$，次数比较即得 $B'=0$。

## G795b　形式化的输入层次

[Rotation.lean](Rotation.lean) 的 residue_combination 在 $2=0$ 的交换环中证明 (795)，residue_bezout 直接给互素性。critical_odd 在域的多项式环上将该式、(770a) 第一式与次数比较合并，证明 $B'=0$。其中使用 $\deg O\le\deg A$ 和 $z\mid B'$，并以 $z^3W_1$ 写 $W$。fourth_one_class 在 $E\ne0,\ h\ne0$ 时消去 (793) 剩余的非零因子。此处没有把对二进绝对值的延拓、尺度的选择和投影到指定剩余类的步骤同时视为已形式化。
