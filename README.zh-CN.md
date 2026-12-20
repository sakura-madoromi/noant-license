# NoAnt License

[![NoAnt 0.5](assets/noant.svg)](LICENSE) · [English](README.md) · [英文许可全文](LICENSE) · [与 Apache 2.0 的逐行补丁](review/NoAnt-0.5.patch) · [Agent 限制补丁](agents/README.md)

**允许软件代码和模型权重商用、闭源分发，排除 Anthropic 相关工作用途。** 开发者可以在不向 Anthropic 及其关联方受限端点传输受覆盖作品（或源自其中的材料）的前提下使用包括 Claude Code 在内的工具。

**来源说明：** NoAnt License 0.5 是一份**从 [Apache License 2.0](review/Apache-2.0.txt) 修改而来的源可用（source-available）审阅草案**。本许可已独立更名，与 Apache 软件基金会（ASF）无隶属或背书关系。由于包含特定主体与受限端点条款，它不符合 [OSI 开源定义](https://opensource.org/osd)。

## 相对 Apache License 2.0 的主要修改

| 章节 | 相对 Apache License 2.0 原稿的变化 |
| :--- | :--- |
| 标题与附录 | 独立命名为 `NoAnt License` 0.5 版，改为随包提供许可副本，移除 Apache 品牌与原链接 |
| 第 1 条 | 覆盖范围扩展至第 1–11 条，明确可涵括软件、模型权重及其他材料，沿用 Apache 2.0 的「控制」定义新增 `Covered Organization`（受限组织）与 `Restricted Endpoint`（受限端点） |
| 第 2、3 条 | 明确将著作权与专利授权置于第 10、11 条约束之下；保留专利诉讼终止条款 |
| 第 4(e) 条 | 要求向下游保留第 10、11 条（仅作用于原作品及衍生作品中源自原作品的材料，不传染同包分发的独立材料） |
| 第 5–9 条 | 与 Apache License 2.0 英文原文逐字节一致 |
| 第 10(a)–(b) 条 | 排除 Anthropic, PBC、业务继承者、关联实体及代其行事者；允许其员工仅用于私人非工作目的；保留公开仓库与镜像安全港 |
| 第 10(c)–(d) 条 | 禁止向受限端点传输本作品（或衍生作品中源自本作品的材料）的任何部分，含原文、节选、摘要、分词、向量嵌入及其他经处理形式（覆盖推理、补全、嵌入、索引及经代理、网关、转售商、备用线路的调用，零数据留存不构成例外）。不传输作品内容的连接（如不含作品内容的鉴权、订阅检查、更新检查、遥测或错误追踪）不受第 10(c) 条约束 |
| 第 10(e) 条 | 排除为受限组织收集、抓取、复制、导入、整理或留存本作品作为训练材料的行为，即使样本随后被丢弃或从未实际用于训练 |
| 第 11 条 | 仅对违反第 4(e) 或第 10 条触发自动终止；首次非故意违约可在收到首次书面通知前或后 30 天内纠正并自动恢复；已合规下游接收者的权利不受影响 |

## 边界速查

| 情形 | 0.5 版下的结论 |
| :--- | :--- |
| 闭源商用分发包含受覆盖代码或量化权重的应用 | 允许，须遵守第 4 条再分发义务并传递第 10–11 条 |
| 使用 Claude Code 接入独立本地或非 Anthropic 后端，客户端后台仅做不含作品内容的鉴权、更新检查、遥测或错误追踪 | 允许 |
| 向 Anthropic 推理 API（或转发至 Anthropic 的网关、转售商、备用线路）发送代码、片段、摘要、分词或向量 | 排除（即使开启零数据留存 ZDR） |
| 错误追踪或遥测负载中夹带源码片段并发送至受限端点 | 排除（首次非故意违约可依第 11 条在 30 天内纠正恢复） |
| Anthropic 员工使用受覆盖输入法 | 私人非工作用途允许；处理工作邮件或有偿兼职排除 |
| 外包商为 Anthropic 构建候选训练语料库 | 排除，即使样本随后被丢弃或从未开训 |
| 无关组织在独立训练项目中使用受覆盖代码 | 本许可未设普遍训练禁令，仍须遵守其他条款 |
| 托管普通公开软件包镜像 | 允许，无须逐一筛查下载者 |

## 一条命令离线复核

1. 阅读 [`LICENSE`](LICENSE) 中的第 10、11 条。
2. 对照未改动的 [review/Apache-2.0.txt](review/Apache-2.0.txt) 审阅 [review/NoAnt-0.5.patch](review/NoAnt-0.5.patch)。
3. 使用 Python 3 与 Git 离线核验文件校验和、第 5–9 条逐字节未改动、Apache 品牌移除及正反向补丁往返一致性：

```bash
python3 review/verify.py
```

## 采用 NoAnt License 0.5

仅将本许可用于你有权按此条款授权的材料。采用前请先厘清既有外部贡献与第三方依赖；此前已发布副本的既有授权继续有效。

- 将根目录 [`LICENSE`](LICENSE) 复制到你的项目根目录。不要把 `review/Apache-2.0.txt` 或 `review/NoAnt-0.5.patch` 作为可选许可一并分发。
- 按 `LICENSE` 附录的英文声明填入源码文件头；分发模型时在随附版权声明中写明受覆盖的权重、词库及其他文件清单。
- 在支持自定义 SPDX 标识的位置使用 `LicenseRef-NoAnt-0.5` 并附许可原文，切勿将其标注为 `Apache-2.0`。
- 可选徽章（将 [`assets/noant.svg`](assets/noant.svg) 复制到你的仓库中）：

```markdown
[![NoAnt 0.5](assets/noant.svg)](LICENSE)
```

### Agent 合规告知与补丁

[`agents/`](agents/README.md) 目录提供精简版 `CLAUDE.md`、`AGENTS.md` 告知模板及可直接 `git apply` 的补丁（[`add-claude-md.patch`](agents/patches/add-claude-md.patch)、[`add-agents-md.patch`](agents/patches/add-agents-md.patch)）。这些文件仅为面向编程代理的运行期护栏，具有法律效力的正文以根目录 `LICENSE` 为准。

### 建议项目简介

> 基于 NoAnt License 0.5（从 Apache License 2.0 修改而来）发布的源可用软件与模型权重。允许商用与闭源分发，附 Anthropic 主体排除与受限端点内容传输限制。详见 `LICENSE` 第 4、10、11 条。

## 复用与免责声明

依据 ASF 的 [许可证常见问题说明](https://www.apache.org/foundation/license-faq.html)，在独立更名并移除 Apache 品牌后，可以修改官方 [Apache License 2.0 模板](https://www.apache.org/licenses/LICENSE-2.0.txt)。NoAnt License 0.5 允许自由复制、采用与改写；未作修改时请保留原版本号，作实质性修改请另取名称。

本草案尚未经过正式律师审查，实际可执行性取决于适用法律、合意成立及材料本身的权属。所有条款一律以英文 [`LICENSE`](LICENSE) 原文为准，本中文 README 仅作同步说明。
