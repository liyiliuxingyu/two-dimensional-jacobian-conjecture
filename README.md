# Two-Dimensional Jacobian Conjecture

本仓库汇集二维雅可比猜想的三路研究材料，包括论文、计算源码、核验记录和续作工程。

## 最新续稿 · 接近方程与局部切片

**二维雅可比猜想仍未解决。** 本轮从 2026-12-14 原卷出发，保留原稿及全部历史。

[24 页中文续卷](research/contact-20261214/book.pdf) · [TeX 与证书](research/contact-20261214/) · [当前结论](research/STATUS.md) · [下一轮起点](research/NEXT_TASK.md)

- 复核比较引理及接近阶界，证明固定完整截断及横次数后，归一化本原参数只有有限多组，包括非浸入情形。
- 对指定曲线的十二次接近方程，以区间证书构造至少 352 条十三阶曲线。十一阶的非零首系数固定在一般值时，至少有 704 条。这些是代数候选，尚未证明它们能出现在 Keller 映射中。
- 给出多条六次伴随分量的条件排除论证，并建立不指定目标曲线的局部 Milnor 数限制。给出秩一情形下一族有限解析芽的多项式实现。拓扑与局部输入的复核范围见[依赖表](research/PROOF_DEPENDENCIES.md)。

用下文环境执行 `python -B research/contact-20261214/verify.py`。另见[验证记录](research/VERIFICATION.md)、[进展](research/PROGRESS.md)、[未决问题](research/OPEN_PROBLEMS.md)和[失败记录](research/FAILED_APPROACHES.md)。

## 2026 年 12 月 14 日续卷

[阅读 32 页中文研究稿](baseline/JC-plane-contact-20261214.pdf) · [查看可编辑原稿和核验程序](baseline/) · [查看续研记录](research/STATUS.md)

本卷研究固定曲线 `B(s) = (s⁶+s², s⁹+3s⁵/5)` 出现在非固有值集中的必要条件，讨论无穷远展开、四阶候选分类和次数限制。第六章的次数下界依赖外部分类。一般二维雅可比猜想仍未解决。

### 从仓库继续研究

直接在仓库根目录打开项目，按 [启动说明](START.md) 和 [研究约定](AGENTS.md) 继续。论文、逐章原稿和复算程序已展开，程序会自动读取随附的前卷，无须另行上传续研包。

用 Python 3.12 在独立环境中安装依赖并复算本卷。

```sh
python -m pip install -r requirements.txt
python -B baseline/verify_project.py
```

需要复建前卷的 5,115 段辫证书时，运行 `python -B baseline/verify_project.py --rebuild-braids`。程序只核验所列计算，几何与拓扑推导仍需独立审查。

## 历史研究与发布

- [独立研究文件](research/) 可直接查阅报告、笔记和源码。
- [历史工程归档](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases/tag/research-archive-2026-11-24) 收录 372 份文件。解压后按 `START-HERE.md` 验证或提取所需文件。
- [历史归档公开清单](research/PUBLICATION-2026-11-24.tsv) 列出原件与公开副本的 SHA-256。
- [2026-11-25 研究增量](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases/tag/research-updates-2026-11-25) 收录截至第 607 次的 10 份工程 ZIP 和 1 份笔记，另附 [公开校验清单](research/PUBLICATION-2026-11-25.tsv)。
- [全部发布](https://github.com/liyiliuxingyu/two-dimensional-jacobian-conjecture/releases) 提供历史工程和后续研究检查点。

各文档的阶段结论及其适用条件以文件正文为准。
