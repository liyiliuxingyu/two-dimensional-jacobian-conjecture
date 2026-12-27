# 从这里开始

本轮之后先读 [当前状态](research/STATUS.md) 和 [下一轮任务](research/NEXT_TASK.md)，核对远端尚未合并的研究 PR。以下首次提示词所列第一、二章已在 [A 路复核](research/01-scale-audit.md) 中处理。新增验证命令见 [VERIFICATION](research/VERIFICATION.md)。

在 Codex 中选择本仓库，或检出仓库后从根目录运行 `codex`。先读 [研究约定](AGENTS.md) 和 [续研记录](research/STATUS.md)，再看 [本卷说明](baseline/README.md)。仓库已包含复算所需的前卷，使用本卷时无需单独下载历史发布。

## 首次提示词

请读取 AGENTS.md、START.md、research/STATUS.md 及 baseline/README.md，按项目说明复算本卷并独立审查第一章比较引理。给出逐步论证或可复核的首个缺口，尝试修补或构造反例。若引理通过，继续检查第二章的接近阶界，并研究两条六次七阶伴随分量同时存在的情形。把证明、失败记录、执行结果和下一步更新到 research/，保持原卷完整。

## 后续提示词

请读取 research/STATUS.md，核对上次未解决的问题，继续独立研究并更新记录。只报告新增推导、证据、修正与仍未解决的具体缺口。

## 运行环境

已测试 Python 3.12.16。可在项目专用的 Python 3.12 环境中用 python -m pip install -r requirements.txt 安装计算依赖，再运行 python -B baseline/verify_project.py。完整复建命令见 AGENTS.md。仅在需要编译中文稿时准备 XeLaTeX 等依赖，详见 baseline/README.md。

baseline/ 中有 32 页 PDF、TeX、逐章原稿、Python 程序和嵌套的前卷。原有 SHA256SUMS 校验 baseline/ 内的交付版本。项目根目录的 KIT-SHA256SUMS 可用于核对刚解压时的文件，后续修改研究记录后该文件相应条目自然会有变化。
