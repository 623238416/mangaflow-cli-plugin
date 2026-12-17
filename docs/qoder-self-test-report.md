# MangaFlow CLI 技能自测报告（v1.32.0）

- 测试日期：2026-12-17
- 测试环境：Windows 10 x64，`mangaflow` CLI 0.1.49，Node.js/npm 环境
- 技能包：`mangaflow-cli-skill-v1.32.0.zip`（SKILL.md + 32 篇命令参考 + 4 篇示例 + 3 个安装脚本，共 41 个文件）

## 1. 技能可被正确触发

SKILL.md 的 YAML frontmatter（触发依据）：

```yaml
name: mangaflow-cli
description: Operate MangaFlow canvases, episodes and the film center through the official CLI. Use for model and point quotes, lowest-cost media generation, automatic editing, timeline and subtitle edits, voice changes and rereads, shot candidates, AI film review, review links and exports.
```

触发示例（可直接照抄提问）：

- “用 MangaFlow 建一个画布并生成第一集”
- “给这个镜头报一个成本最低的视频模型”
- “检查我的 MangaFlow 登录状态”

Agent 在收到含 “MangaFlow / 画布 / 报价 / 剪辑” 等关键词的任务时加载本技能。

## 2. 资源可读性验证

- 全部 41 个文件可读；SKILL.md 引用的 32 篇命令参考（`commands/`，Qoder 包内为 `references/commands/`）与 4 篇示例（`examples/` → `references/examples/`）**链接完整性校验全部通过**（脚本遍历所有 `.md` 内的相对链接逐一核对，0 断链）。
- Qoder 包结构符合规范：ZIP 根为 `SKILL.md`，相对资源位于 `references/` 与 `scripts/`，无 `.env`、无凭据、无 `.DS_Store`，体积 119,798 字节（< 20MB）。

## 3. CLI 实测输出

| 命令 | 实测结果 |
| --- | --- |
| `mangaflow --version` | `0.1.49` |
| `mangaflow auth status` | 结构化 JSON：`{"loggedIn": false, "reason": "expired"}` |
| `mangaflow capabilities`（登录过期态） | `{"code":"CLI_TOKEN_EXPIRED","message":"CLI Token 已过期或被撤销","statusCode":401}`，Agent 按 SKILL.md 规则正确提示执行 `mangaflow login web`——负面路径行为符合规范 |

## 4. 正向路径实测（登录后）

- `mangaflow login web`（设备码网页授权）→ `{"loggedIn": true, "workspace": {"id": "X6F6VQPH", "name": "mangaflow"}, "expiresAt": "2026-12-17T15:26:22.536Z"}`
- `mangaflow capabilities` → 结构化能力清单（节选）：`{"apiVersion": "1", "webBaseUrl": "https://mangaflow.cn", "features": {"canvas": true, "canvasPipeline": true, "canvasTools": true, "workflowBatch": true, "workflowBatchControls": true, "workflowRunHistory": true, "workflowScriptImport": true, "filmCenter": "cloud", …}}`
- 付费生成操作（消耗积分）未在本自测中执行；技能的报价确认与积分汇报流程已在 SKILL.md 与命令参考中定义并抽查。

## 5. 合规声明

技能包不包含任何凭据或机器特定路径；网络访问仅限 MangaFlow API 与网页端（HTTPS）；副作用（消耗积分、创建/修改工作区资源）在 README 中如实披露。
