# Two-Dimensional Jacobian Conjecture

本仓库汇集二维雅可比猜想的三路研究材料，包括论文、计算源码、核验记录和续作工程。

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
