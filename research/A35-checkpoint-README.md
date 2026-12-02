# 3/5 结点证书与接续入口

2026-12-02。主要结论见 JC-plane-A35-all-degrees.md。任意几何次数下，整条单参数族都不能作为完整非固有值集。一般二维雅可比猜想尚未证明。

解压后以本目录为当前目录，用 Python 3 和 SymPy（此次复算版本 1.14.0）运行

```sh
python3 verify_A35_checkpoint.py
python3 verify_A35_checkpoint.py --rebuild-braids
```

第一条从原始证书核验带标记的自由群词，重算消去式、判别式和代数数域上的重根分解，复验三/五阶交替关系，并检验较弱关系的三循环反例。第二条还从参数方程重做全部九条有理数分段认证，再对照原始 JSON 的每个字段。存放在 finite_35_quotients 的旧程序仅被导入提取自由群关系，入口不调用旧的置换穷举。几何论证见正文，不是代码断言。

- JC-plane-local-branches.md 证明任意 Keller 映射在同一目标点不同分析支的移动片不交。
- JC-plane-A35-other-components.md 给出其余分量经线的正规闭包必须传递的条件。
- JC-plane-A35-deformation.md 将标记论证延拓到七参数退化点的一个相对欧氏邻域。
- JC-plane-common-leading-coefficient.md 由 Chau 定理排除不同首项比的两束共存。运行 verify_common_leading_coefficient.py 复算参数恒等式。
- JC-plane-immersed-branches.md 给出全体有限分析支光滑时的纤维公式，并为有奇异支的情况保留局部次数余项。
- 两篇独立群论补记为 JC-plane-A35-finite-quotients-40320.md 与 JC-plane-A35-involutory-even.md，核验入口列在各篇。它们不作为 Keller 几何排除的假设。

仍待研究的是整个七参数退化集、其他不可约曲线的非浸入点、以及其余分量经线正规闭包已经传递的可约情形。复算包记录了本轮所需的旧证书输入；所有文件的 SHA-256 列在 SHA256SUMS。主笔记另附可编辑的 TeX 源码，与仓库中的 PDF 相对应。重新排版使用 Pandoc、XeLaTeX、ctexart 和 Fandol 字体。

```sh
python3 build_jc_research_pdf.py JC-plane-A35-all-degrees.md --tex-output JC-plane-A35-all-degrees.tex
```
