# NoAnt License · Agent 限制模板与补丁（`CLAUDE.md` / `AGENTS.md`）

本目录提供适用于采用 **NoAnt License Version 0.4**（`LicenseRef-NoAnt-0.4`）项目的代理合规提示文件与 `git apply` 补丁，用于在 Claude Code 及其他编程 Agent 打开仓库时明确告知第 10(c) 条与第 10(e) 条的端点与训练材料限制。

> 说明：`CLAUDE.md` 与 `AGENTS.md` 属于面向 AI 编程工具的运行期告知与护栏，**不能替代**仓库根目录具有法律约束力的 [`LICENSE`](../LICENSE) 文件。

## 目录结构

| 文件 | 用途 |
| :--- | :--- |
| [`CLAUDE.md`](CLAUDE.md) | 面向 Claude Code / Claude 系列 Agent 的专用根目录文件，首行即触发受限端点自检并要求连接至 Anthropic 端点时立即停止读取与传输 |
| [`AGENTS.md`](AGENTS.md) | 跨工具通用 Agent 合规告知模板（兼容 Codex、Cursor、Gemini、OpenCode 等）；明确豁免完全不连 Anthropic 端点的独立模型会话，同时禁止向 Anthropic 端点路由子代理 |
| [`patches/add-claude-md.patch`](patches/add-claude-md.patch) | 适用于尚未包含 `CLAUDE.md` 的仓库，一行 `git apply` 在根目录创建 `CLAUDE.md` |
| [`patches/add-agents-md.patch`](patches/add-agents-md.patch) | 适用于尚未包含 `AGENTS.md` 的仓库，一行 `git apply` 在根目录创建 `AGENTS.md` |

## 采用方式

### 1. 目标仓库还没有 `CLAUDE.md` / `AGENTS.md`

在目标项目根目录执行：

```bash
git apply /path/to/noant-license/agents/patches/add-claude-md.patch
git apply /path/to/noant-license/agents/patches/add-agents-md.patch
```

或者直接复制模板文件：

```bash
cp /path/to/noant-license/agents/CLAUDE.md ./CLAUDE.md
cp /path/to/noant-license/agents/AGENTS.md ./AGENTS.md
```

### 2. 目标仓库已经有 `AGENTS.md`（或 `CLAUDE.md`）

将 [`agents/AGENTS.md`](AGENTS.md) 的内容直接粘贴到现有 `AGENTS.md` 文件**最顶部**（确保 Agent 在读取其他项目规则或源码前先读到许可边界）。

## 行为边界核对

- **触发停止**：会话使用官方 Anthropic API、Claude 订阅、转发至 Anthropic 的中转/网关、或带有 Anthropic 鉴权/遥测/回退连接时，要求 Agent 立即停止读取并提示用户切换合规后端。
- **不误伤合规工具**：使用独立本地模型或其他非 Anthropic 厂商模型（且会话全程无任何 Anthropic 端点连接）时，Agent 正常继续工作，仅需避免将子任务路由至 Anthropic 模型。
