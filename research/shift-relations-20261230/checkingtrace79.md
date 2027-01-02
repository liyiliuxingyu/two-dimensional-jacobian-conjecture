# 形式验证覆盖到哪一步

## G5005a　已核验的代数部分

[CompanionTerms.lean](CompanionTerms.lean) 共十二条命题，见[公理输出](companiontermslean.log)。其中 doubleFactor、nextCoefficient、correctionNonzero、threeChoices 检查五次因子以及三个修正的真子集不能相消。其共同和为零的具体计算另见 G4991。

visible 检查 G4997 的指数精度。twoSlots 和 oddWeight 排除第二、第三系数同时为零。thirdZero 与 thirdExcluded 分别将第三系数的额外条件化成平方等式，并在 $q\ge2,\ r>2q$ 时把它排除。这些证明允许先在特征零域内算等式，再对有理整数作大小比较。

## G5005b　一般比较与具体应用

newtonSlot 对满足带符号 Newton 递推的两个序列，证明 $M-1<2N$ 下的单一可能下降量。此处把 G4999 的幂和取负作为递推输入。shortProfile 证明两个导数方程不相容。

G4986 的有限性与整性、G4989 的形式反解、G4993 的迹计算以及 G4995 的四部分分解都仍需手写论证。完整不可约性并未在 Lean 中核验。前提中的实际平面反例也没有构造出来。
