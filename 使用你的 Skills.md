## 📦 使用你的 Skills（3种方式）
### 方式一：使用 npx（推荐，无需安装）
```
# 查看所有 skills
npx camknife-skills list

# 查看某个 skill 详情
npx camknife-skills info baoyu-cover-image

# 安装 skill 到当前项目
npx camknife-skills install baoyu-cover-image ./my-skills

# 安装所有 skills
npx camknife-skills install-all ./my-skills
```
### 方式二：使用 bunx（最快）
```
bunx camknife-skills list
bunx camknife-skills install baoyu-cover-image
```
### 方式三：全局安装
```
# 安装到全局
npm install -g camknife-skills

# 之后可以直接使用
camknife-skills list
camknife-skills install baoyu-cover-image
```
## 🔄 更新 Skill 的流程
当你添加了新的 skill 或修改了现有 skill，按以下步骤更新：

### 1. 修改版本号
```
# 进入项目目录
cd d:\work\camknife-skills

# 选择版本更新类型
npm version patch   # 修复bug: 1.0.0 -> 1.0.1
npm version minor   # 新功能: 1.0.0 -> 1.1.0  
npm version major   # 重大更新: 1.0.0 -> 2.0.0
```
### 2. 确保 dist 已构建
```
bun run build
```
### 3. 发布新版本
```
npm publish
```
### 4. 用户更新方式
```
# 用户更新到最新版本
npm update -g camknife-skills

# 或者直接使用 npx（总是使用最新版）
npx camknife-skills list
```
## 📝 添加新 Skill 的完整流程
### 步骤 1：创建 Skill 目录
```
cd d:\work\camknife-skills\skills
mkdir my-new-skill
cd my-new-skill
```
### 步骤 2：创建 SKILL.md
```
---
name: my-new-skill
description: 描述这个 skill 是做什么的
version: 1.0.0
metadata:
  openclaw:
    homepage: https://github.com/JimLiu/camknife-skills/tree/main/skills/
    my-new-skill
    requires:
      anyBins: [bun, node]
---

# My New Skill

## Workflow
...
```
### 步骤 3：更新 registry.json
在 registry.json 的 skills 数组中添加新 skill 信息：

```
{
  "name": "my-new-skill",
  "display_name": "My New Skill",
  "description": "描述",
  "version": "1.0.0",
  "category": "General",
  "path": "skills/my-new-skill",
  "triggers": ["trigger word 1", "trigger word 2"],
  "author": "JimLiu",
  "tags": ["tag1", "tag2"]
}
```
### 步骤 4：测试
```
# 构建
bun run build

# 本地测试
node dist/cli.js list
node dist/cli.js info my-new-skill
```
### 步骤 5：发布
```
npm version minor
npm publish
```
## 💡 快速检查清单
操作 命令 查看 skills npx camknife-skills list 安装 skill npx camknife-skills install <skill-name> 版本更新 npm version patch/minor/major 发布 npm publish 测试 CLI bun run dev -- list 构建 bun run build