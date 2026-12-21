# MangaFlow CLI Plugin

Official MangaFlow agent plugin: operate MangaFlow canvases, episodes and the Film Center through the `mangaflow` CLI from any Agent-Skills-compatible client.

Official MangaFlow home for the plugin: this repository. The same package is also submitted to client marketplaces/directories (ZCode, Claude Code, ChatGPT/Codex, Cursor, Qoder).

## Install by client

| Client | Install |
| --- | --- |
| **Claude Code** | `/plugin marketplace add 623238416/mangaflow-cli-plugin` → install `mangaflow-cli` from the `mangaflow-plugins` marketplace |
| **ChatGPT / Codex** | Once listed in the Plugins Directory, search "MangaFlow". For local testing: unzip `dist/openai/mangaflow-cli-v1.32.0.zip` into a folder and add it via a personal marketplace (`~/.agents/plugins/marketplace.json`) or `codex plugin marketplace add ./…` |
| **Cursor / Grok Build** | Add this repository as a plugin source (`.cursor-plugin/marketplace.json` lists the plugin); marketplace listing submitted via cursor.com/marketplace/publish |
| **ZCode** | Add this repository root as a plugin marketplace (`marketplace.json` lists the plugin) |
| **Qoder** | `dist/qoder/mangaflow-cli-skill-v1.32.0.zip` — upload via 发布中心 → 我的扩展 → 开始发布 → 技能 |
| **Trae** | `npx skills add 623238416/mangaflow-cli-plugin --skill mangaflow-cli` (or copy `mangaflow-cli/skills/mangaflow-cli/` into the `trae/skills` directory; Trae reads the same SKILL.md format) |
| **Qwen Code (千问 CLI)** | `qwen extensions install 623238416/mangaflow-cli-plugin` (repo root carries `qwen-extension.json` exposing the skill) |
| **Gemini CLI** | `gemini extensions install github:623238416/mangaflow-cli-plugin` (repo tagged `gemini-cli-extension` — auto-indexed by the official [Extensions Gallery](https://geminicli.com/extensions)) |
| **百度 Comate / 文心快码** | Copy `mangaflow-cli/skills/mangaflow-cli/` into `.comate/skills/` (project) or `~/.comate/skills/` (global); Comate's 技能广场 indexes GitHub SKILL.md skills |
| **iFlow CLI (心流)** | SKILL.md compatible — copy `mangaflow-cli/skills/mangaflow-cli/` into the `~/.iflow/` skills directory |
| **ModelScope 魔搭** | Listed at [modelscope.cn/skills/chouka/mangaflow-cli](https://modelscope.cn/skills/chouka/mangaflow-cli) (auto-synced from this repo; usable by OpenClaw / QoderWork / WorkBuddy and other Skills-compatible clients) |
| **ClawHub (OpenClaw)** | `clawhub skill install mangaflow-cli` — published at clawhub.ai (auto-published via the clawhub CLI) |
| **Any agent with the skills CLI** | `npx skills add 623238416/mangaflow-cli-plugin --skill mangaflow-cli` — listed on [skills.sh](https://www.skills.sh/) |
| **Other SKILL.md-compatible agents** (Windsurf, Roo, Cline) | Copy `mangaflow-cli/skills/mangaflow-cli/` into your client's skills directory |

## Prerequisites

The plugin drives the external `mangaflow` CLI (npm tarball; Node.js required):

```
# Windows
install-mangaflow-cli.bat <manifest-url>      # inside skills/mangaflow-cli/scripts/
# macOS / Linux
install-mangaflow-cli.sh <manifest-url>
# then
mangaflow login web
```

Ask the agent: "Check my MangaFlow login status" to verify.

## Repository layout

```
mangaflow-cli-plugin/
├── mangaflow-cli/                  # the plugin package
│   ├── plugin.json                 # Agent Plugins manifest (OpenAI + Cursor/Grok Build)
│   ├── .claude-plugin/plugin.json # Claude Code manifest
│   ├── .cursor-plugin/plugin.json # Grok Build manifest
│   ├── .zcode-plugin/plugin.json  # ZCode manifest
│   └── skills/mangaflow-cli/       # skill content (SKILL.md + 32 command refs + examples + installers)
├── .claude-plugin/marketplace.json # this repo doubles as a Claude Code marketplace
├── .cursor-plugin/marketplace.json # Grok Build multi-plugin marketplace
├── marketplace.json                # ZCode marketplace
├── dist/                           # generated submission artifacts (OpenAI ZIP, Qoder ZIP)
└── scripts/build_zips.py           # regenerates the dist artifacts
```

## Billing transparency

Media generation, batch and film tasks consume MangaFlow points. The skill always obtains and presents a quote first, follows the module's confirmation method, and reports actual billed/refunded/net points from the receipt. No credentials are stored by the plugin; the CLI handles auth (`mangaflow login web`).

## License

MIT.
