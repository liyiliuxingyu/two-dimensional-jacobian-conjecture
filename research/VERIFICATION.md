# 验证记录 · 2026-12-14

## 可复算入口

以下命令以仓库根目录为起点。Python 3.12.16，SymPy 1.14.0，NumPy 2.3.5，mpmath 1.3.0。启用断言，未用 -O。SageMath、Singular、GAP 在本轮命令路径中未找到，未作为证据。

```sh
python -m pip install -r requirements.txt mpmath==1.3.0
python -B baseline/verify_project.py --rebuild-braids
python -B research/contact-20261214/verify.py
python -B research/contact-20261214/inventory.py
```

- [原卷和五层前卷日志](contact-20261214/rebuild.log) 对应第一条复算，退出码 0。24 个本卷摘要匹配，K98 模 757、K83 模 227 不可约性和代表射线复算通过，逐层重建 5,115 段标记辫，所有字段一致。脚本还检查了前卷校验清单。日志不能认证拓扑输送。
- [新增计算日志](contact-20261214/verify.log) 对应第二条复算，退出码 0。audit.py 复算高度和有理模型。verify_m2.py 检查 88 个不同的实中心、复多圆盘上的收缩、非零第十三项及第十一项的统一扰动界。general.py 验证结点模型及 492 个部分分式样本。realize.py 精确构造 C7 首例的全多项式恒等式。companions_extra.py 也运行 companions.py，覆盖域范数、实高、旋转射线和第八、九阶符号。
- [原树清单](contact-20261214/inventory.log) 的生成另向 inventory.py 传入临时文本目录，需 pdftotext 和历史提交 1252503。无参数时仅输出 Git 清单统计及 ZIP 树摘要、检查全部内部 CRC。公开副本的 KIT-SHA256SUMS 记录原版，修改研究记录后可用 git show 从基准提交取原字节核对。未重写旧摘要。
- 双精度 [search_real.py](contact-20261214/search_real.py) 只用于发现实起点。搜索输出可能随平台而变，证书使用固定 [seeds.txt](contact-20261214/seeds.txt)。mpmath 仅提议中心和逆矩阵，验收测试 全用整数向外舍入。程序没有枚举全部复解。

## Lean

Lean 4.37.0-rc2，Mathlib 提交 `f1d23bf8abfec4356d6244d4312d37a6d53bc89a`。本轮用预编译库，将 Mathlib 与其依赖的构建目录加入 LEAN_PATH 后执行。也可在相同版本且已构建的 Mathlib 项目中用 lake env lean 后接源文件的绝对路径。

```sh
lean research/contact-20261214/Audit.lean
lean research/contact-20261214/Certificate.lean
```

[Lean 输出](contact-20261214/lean.log) 中两个文件均成功。Audit 只需 Std，证明根重符号和自然数分母增长。Certificate 用 Mathlib，证明在完备赋范加法群中，给定单射、中心位移及 Lipschitz 界后，闭球中方程有唯一根。五条定理的 #print axioms 只列 propext、Classical.choice、Quot.sound。无跳过证明或自设公理。区间程序的正确性、导数界到 Lipschitz 界的桥接、复几何、拓扑和主猜想都没有由 Lean 验证。

## 中文续卷

```sh
cd research/contact-20261214
python -B make_chapters.py
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error book.tex
```

[中文续卷](contact-20261214/book.pdf) 使用 ctexbook、Fandol 字体和 TeX Live 2026。make_chapters.py 从分章 Markdown 生成局部 TeX 文件，另直接输入 degree12.tex。此机旧格式与更新后的宏包版本不一致，首次编译中止。在临时目录用下列命令按现有宏包重建专用格式，将该目录放在 TEXFORMATS 搜索路径前端后编译成功，未改动系统安装。

```sh
xetex -ini -etex -no-shell-escape -jobname=xelatex -progname=xelatex -interaction=nonstopmode -halt-on-error xelatex.ini
```

核对了 PDF 文本和渲染页，修正目录标题与长公式换行。环境和字体版本变化会影响 PDF 字节。原卷和本轮数学复算均不依赖本地历史目录。

## 复核边界

查阅 Chau 定理 1 的次数和源坐标假设，Orevkov 引理 2.1 的链端点及引理 5.2 的局部次数相等前提，Favre–Ruggiero §5.1 的循环商描述，链接见[依赖表](PROOF_DEPENDENCIES.md)。保留这些外部依赖。没有重算 Guccione 等人的分类，没有逐篇复证历史 PDF，也没有把局部分支模型识别为真实 Keller 反例。
