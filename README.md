# 🔪 Camknife Skills

[![npm version](https://img.shields.io/npm/v/camknife-skills.svg)](https://www.npmjs.com/package/camknife-skills)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Bun](https://img.shields.io/badge/Bun-1.0+-black?logo=bun)](https://bun.sh)

一个精心策划的 AI Agent 技能集合，用于内容创作、图像生成和知识管理。专为与 OpenClaw、Cline、Cursor、Trae 和其他 AI Agent 平台无缝协作而设计。

> **Camknife** = Content（内容）+ AI + Multi-tool Knowledge Workflow（多工具知识工作流）

[English](README.en.md) | 简体中文

---

## 📦 安装

### 使用 npx（推荐）

```bash
# 列出所有可用技能
npx camknife-skills list

# 查看特定技能详情
npx camknife-skills info baoyu-cover-image

# 安装技能到项目
npx camknife-skills install baoyu-cover-image ./my-skills
```

### 使用 Bun

```bash
# Bun 用户可以使用 bunx 更快执行
bunx camknife-skills list

# 或全局安装
bun install -g camknife-skills
camknife-skills list
```

### 使用 npm

```bash
npm install -g camknife-skills
camknife-skills list
```

---

## 🎯 可用技能

### 🎨 图像生成

| 技能 | 描述 | 版本 |
|------|-------------|---------|
| [baoyu-cover-image](./skills/baoyu-cover-image) | 使用 5 个维度（类型、调色板、渲染风格、文字、氛围）生成文章封面图片，结合 11 种调色板和 7 种渲染风格。支持电影级 (2.35:1)、宽屏 (16:9) 和正方形 (1:1) 比例。 | 1.56.2 |
| [jimeng-cover](./skills/jimeng-cover) | 使用即梦 AI 从提示词文件生成封面图片。针对中文图像生成和 Volcengine API 优化。 | 1.0.0 |

### 📢 内容发布

| 技能 | 描述 | 版本 |
|------|-------------|---------|
| [baoyu-post-to-wechat](./skills/baoyu-post-to-wechat) | 通过 API 或 Chrome CDP 发布内容到微信公众号。支持文章发布（HTML、Markdown 或纯文本输入）和图文发布（多张图片）。 | 1.56.1 |

### 🧠 知识管理

| 技能 | 描述 | 版本 |
|------|-------------|---------|
| [karpathy-wiki](./skills/andrej-karpathy-wiki-skills) | 基于 Andrej Karpathy 的 LLM Wiki 模式的 LLM 驱动个人知识管理系统。四阶段流水线：采集 → 编译 → 查询 → 检查。优先支持 Obsidian 双向链接。 | 2.0.0 |

---

## 🚀 快速开始

### 1. 浏览可用技能

```bash
npx camknife-skills list
```

输出：
```
════════════════════════════════════════════════════════════
  可用技能
════════════════════════════════════════════════════════════


📁 图像生成
──────────────────────────────────────────────────
  🔹 baoyu-cover-image v1.56.2
     使用 5 个维度生成文章封面图片...
  🔹 jimeng-cover v1.0.0
     使用即梦 AI 生成封面图片...

📁 内容发布
──────────────────────────────────────────────────
  🔹 baoyu-post-to-wechat v1.56.1
     发布内容到微信公众号...

📁 知识管理
──────────────────────────────────────────────────
  🔹 karpathy-wiki v2.0.0
     LLM 驱动个人知识管理系统...

总计: 4 个技能
```

### 2. 安装技能

```bash
# 安装到默认 .skills 目录
npx camknife-skills install baoyu-cover-image

# 安装到自定义目录
npx camknife-skills install baoyu-cover-image ./my-custom-skills
```

### 3. 安装所有技能

```bash
npx camknife-skills install-all
```

---

## 🤖 Agent 平台兼容性

| 平台 | 状态 | 安装方式 |
|----------|--------|---------------------|
| **OpenClaw** | ✅ 完整支持 | 通过 `registry.json` 自动发现 |
| **Cline** | ✅ 支持 | 手动：复制到 `.cline/skills/` |
| **Cursor** | ✅ 支持 | 手动：复制到 `.cursor/skills/` |
| **Trae** | ✅ 支持 | 手动：复制到 `.trae/skills/` |
| **Roo Code** | ✅ 支持 | 手动：复制技能目录 |

### 与 OpenClaw 一起使用

OpenClaw 自动从这个注册表发现技能。只需引用技能名称：

```yaml
# 在你的 OpenClaw 工作流中
skills:
  - name: baoyu-cover-image
    trigger: "生成封面图片"
```

### 与 Cline / Cursor / Trae 一起使用

```bash
# 1. 安装技能
npx camknife-skills install baoyu-cover-image ./.cline/skills

# 2. Agent 会自动检测并加载 SKILL.md
```

---

## 📁 技能结构

每个技能遵循标准化结构：

```
skills/
└── {技能名称}/
    ├── SKILL.md              # 主要技能定义（必需）
    ├── scripts/              # 实现脚本
    │   ├── generate.py
    │   └── helpers.ts
    ├── references/           # 文档和指南
    │   ├── config/
    │   ├── workflow/
    │   └── api-reference.md
    └── assets/               # 模板和静态文件
        └── templates/
```

### SKILL.md 格式

```markdown
---
name: 技能名称
description: 简要描述此技能的作用
version: 1.0.0
metadata:
  openclaw:
    homepage: https://github.com/...
    requires:
      anyBins: [bun, npx]
---

# 技能标题

## 用户输入工具
...

## 工作流
...

## 选项
...
```

---

## 🛠️ 创建你自己的技能

想要贡献技能？遵循以下指南：

### 1. 技能目录结构

```bash
mkdir skills/my-skill
cd skills/my-skill

# 创建带 frontmatter 的 SKILL.md
touch SKILL.md

# 添加实现
touch scripts/run.ts
```

### 2. SKILL.md 模板

```markdown
---
name: my-skill
description: 此技能的作用和触发时机
triggers:
  - "触发词1"
  - "触发词2"
  - "trigger word"
version: 1.0.0
metadata:
  openclaw:
    homepage: https://github.com/yourrepo#my-skill
    requires:
      anyBins: [bun, node]
---

# 我的技能

## 用户输入工具
当此技能提示用户时，遵循以下工具选择规则...

## 工作流
代理的分步说明...

## 选项
| 选项 | 描述 |
|--------|-------------|
| --flag | 描述 |

## 参考资料
参考文档链接...
```

### 3. 提交 PR

1. Fork 此仓库
2. 添加你的技能到 `skills/`
3. 更新 `registry.json` 添加你的技能元数据
4. 提交 Pull Request

---

## 📝 CLI 参考

### 命令

| 命令 | 描述 |
|---------|-------------|
| `list` | 列出所有可用技能 |
| `info <技能名>` | 显示技能详细信息 |
| `install <技能名> [目录]` | 安装技能到目标目录 |
| `install-all [目录]` | 安装所有技能 |
| `registry` | 预览 registry.json |
| `help` | 显示帮助信息 |

### 示例

```bash
# 获取帮助
npx camknife-skills help

# 列出技能
npx camknife-skills list

# 显示技能详情
npx camknife-skills info baoyu-cover-image

# 安装到当前项目
npx camknife-skills install baoyu-cover-image

# 安装到特定目录
npx camknife-skills install baoyu-cover-image ./custom/path

# 安装所有技能
npx camknife-skills install-all ./my-skills
```

---

## 🔧 环境要求

### 用户端

- **Node.js**: >= 18.0.0
- **Bun**: >= 1.0.0（推荐更快执行）

### 单个技能要求

每个技能可能有其自身要求：

| 技能 | 要求 |
|-------|-------------|
| baoyu-cover-image | Python 3.10+，可选：Bun |
| baoyu-post-to-wechat | Bun 1.0+，Chrome（用于 CDP 模式） |
| karpathy-wiki | Python 3.10+，Obsidian |
| jimeng-cover | Python 3.10+，volcengine SDK |

---

## 🤝 贡献

我们欢迎贡献！详情请参阅我们的[贡献指南](./CONTRIBUTING.md)。

### 贡献方式

- 🐛 报告 bug
- 💡 建议新技能
- 📝 改进文档
- 🔧 提交 bug 修复
- ✨ 添加新技能

---

## 📄 许可证

本项目采用 MIT 许可证 - 详情请参阅 [LICENSE](./LICENSE) 文件。

各个技能可能有自己的许可证 - 请查看每个技能目录了解详情。

---

## 🙏 致谢

- **Andrej Karpathy** - 提出 LLM Wiki 模式启发知识管理技能
- **宝玉 (JimLiu)** - 创建原始 baoyu-skills 集合
- **OpenClaw 团队** - 提供技能规范和生态系统
- **贡献者** - 感谢所有贡献技能和改进的人

---

## 📬 支持

- 🐛 **Bug 报告**: [GitHub Issues](https://github.com/JimLiu/camknife-skills/issues)
- 💬 **讨论**: [GitHub Discussions](https://github.com/JimLiu/camknife-skills/discussions)
- 📧 **邮件**: 如需私人咨询，请先创建 issue

---

## 🔮 路线图

- [ ] 添加更多图像生成技能（Midjourney、DALL-E、Stable Diffusion）
- [ ] 添加社交媒体发布技能（Twitter、LinkedIn、小红书）
- [ ] 添加代码生成和重构技能
- [ ] 创建技能浏览的 Web UI
- [ ] 添加技能测试框架
- [ ] 支持技能版本控制和自动更新

---

<div align="center">

**由 AI Agent 社区用 ❤️ 制作**

[⭐ GitHub 上 Star 我们](https://github.com/JimLiu/camknife-skills) • [📖 文档](https://github.com/JimLiu/camknife-skills#readme) • [🐛 报告问题](https://github.com/JimLiu/camknife-skills/issues)

</div>
