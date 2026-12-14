# 无穷远的匹配尺度与四阶候选的分类

2026 年 12 月 14 日。研究对象是复平面 Keller 多项式映射的非固有值集，固定其中的参数曲线 \(B=(s^6+s^2,s^9+3s^5/5)(\mathbb C)\)。一般二维雅可比猜想仍未解决。

## 结论与范围

本卷前两章利用逆像首项给出必要条件。设另一条匹配分量的本原参数横坐标次数为 \(6m\)，同一横坐标处与 \(B\) 的高度差以 \(ct^{-r}\) 为首项。若 \(B\) 属于非固有值集，至少还有一条不可约分量，且其余每条不可约分量都与 \(B\) 匹配并满足 \(r/m>5\)、\(r\ne6m\)。如除 \(B\) 外只有一条分量，则它的横坐标次数至少为十二。当其余分量有多条时，尚未排除六次七阶分量。

第二章还有一个不指定曲线的结论。若一支无穷远高度展开中指数大于 \(-1\) 的非零项非空，记这些指数的最小公分母为 \(D\)，则 \(D\mid \deg F_1\) 且 \(\deg F_1\ge 3D\)。

第三、四章独立处理唯一六次匹配的四阶余项。前卷的 1740 组上界精确为 724 组归一化五元组，分成 392 组单一非普通尖参数与 332 组双普通尖参数。两类分别由一个代表的横截交点、系数共轭和目标对称排除。附录 A 证明所需的局部次数一与目标支光滑性的关系。

## 续研入口

正文主线可从 JC-plane-blocks.md 的一般纤维计数和末节继续。若各分量的本原横坐标次数为 \(6m_i\)，包括 \(B\) 在内，写 \((\deg F_1,\deg F_2)=(6M,9M)\)，则 \(M\ge 1+\sum_i m_i\ge 4\)。第五章 JC-plane-fiber-degree.md 进一步给出 \(M\ge 1+3f m_i\)，其中 \(f\) 是支配第 \(i\) 条分量的边界曲线到该分量的映射次数。该章续节 JC-plane-five.md 再排除五倍和六倍，得到 \(M\ge7\)。故只要 \(B\subset S_F\)，无论分量数目如何，都有 \(\deg F_1\ge42\)、\(\deg F_2\ge63\)。

第六章补记 JC-plane-126.md 在引用外部分类时进一步得到 \(M\ge14\)，即 \(\deg F_1\ge84\)、\(\deg F_2\ge126\)。此推论依赖补记注明的外部分类，前五章的独立论证未使用该分类。多条匹配分量同时存在以及次数较高的匹配分量仍待研究。

附录 B 对应 JC-plane-weighted-degree.md，是不预设 \(B\) 的独立拓展。它沿用第一章的逆像展开，考察任意正整数权 \((a,b)\) 下 \(F_1\) 的权次数 \(N_{a,b}\)，提出 \(D\mid N_{a,b}\)、\(N_{a,b}>(a+b)D\) 以及最高权齐次部为完整 \(D\) 次幂的论证。此处截断为空时约定 \(D=1\)。

附录 C 对应 JC-plane-weighted-short.md，沿用第五章的方向多项式，给出另一证明。它在第二章的非空截断假设下得到 \(N_{a,b}\ge(a+b+\min(a,b))D\)，并讨论整除和最高权齐次部。

**附录 B、C 的附加结论待独立审阅。** 宜先核对给定坐标的首项在有限非零标号上方是否可能有极点，再检查由顶点整除推出零标号传递的步骤。第六章第二节使用附录 C。其余正文与附录 A 不依赖正权推广。程序核验不覆盖这部分数学论证。

## 工程入口

阅读文件为 JC-plane-contact-20261214.pdf。可直接编辑同名 .tex 文件，也可按 chapters.tsv 所列顺序在逐章 Markdown 文件和 frontmatter.tex 中修订，再运行 make_report.py。请保留一份原始压缩包，先完成摘要核验，再对副本作修改。

prior-source/JC-plane-fourth-marked-20261212-project.zip 是上一卷原包，SHA-256 为 7dd2dea78c322b8c3888e25ba65f960b27ef4eaf916aed617ca612a101cd14d7。再前各卷及标记辫证书逐层收入原有压缩包，不重复放置。verify_project.py 会在临时目录展开所需层次，不必手工配置模块路径。

## 离线核验

本卷使用 Python 3.12.16、SymPy 1.14.0、NumPy 2.3.5。安装同版本依赖后，在解压目录运行下面任一命令。第一条校验本卷摘要和全部新算例，第二条再做前卷常规核验，第三条还从原参数式重建 5,115 段标记辫证书并逐字段比较。请启用 Python 的断言。

    python3 -B verify_project.py
    python3 -B verify_project.py --prior
    python3 -B verify_project.py --rebuild-braids

投影程序验证理想行约化、不变单项式计数、特征多项式和不可约性。代表程序用带向外误差界的计算核验方程解、临界参数、横截交点和路径。程序没有形式化验证局部解析延拓、拓扑输送和几何证明，相关论证请查正文。

## 重新编译

TeX 文件可用 XeLaTeX 和 TeX Live 的中文、数学支持编译，所用包包括 ctexbook、xeCJK、Fandol 字体、Latin Modern Math、unicode-math、mathtools、booktabs、hyperref 及 bookmark。仅从 Markdown 重建 TeX 时还需要 Python 3 和 Pandoc 3。

    python3 -B make_report.py
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error JC-plane-contact-20261214.tex
    xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error JC-plane-contact-20261214.tex

第二次编译用于生成目录和交叉引用。修改文件或重新编译会改变交付版本的摘要。
