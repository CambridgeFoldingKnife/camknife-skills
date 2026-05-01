---
name: jimeng-cover
description: Generates cover images using Jimeng (即梦) AI from prompt files via bundled script. Invoke when user asks to generate a cover image with Jimeng, mentions '即梦生图', '用即梦生图', '生成封面', or provides a prompt file path for image generation.
---

# Jimeng Cover Image Generator

Generate cover images using Jimeng (即梦) AI. This skill uses a bundled Python script to handle all API communication.

## Execution

**Run the bundled script directly.** Do NOT implement SDK calls manually.

```bash
# Activate virtual environment first (if .venv exists)
. .venv/Scripts/Activate.ps1   # Windows
# or
source .venv/bin/activate       # macOS/Linux

# Run the script
python .trae/skills/jimeng-cover/scripts/generate.py <user-specified-path>
```

### Script Arguments

| Argument | Required | Description |
|----------|----------|-------------|
| `prompt` | Yes | Prompt file path, project name, or directory. See path resolution below. |
| `--output, -o` | No | Override output directory |
| `--aspect, -a` | No | Override aspect ratio: 2.35:1, 16:9, 4:3, 3:2, 1:1, 3:4 |
| `--seed, -s` | No | Random seed (-1 = random) |
| `--keep-all, -k` | No | Keep all versions, don't overwrite cover.png |

## Prompt Path Resolution

The script resolves the user's input intelligently:

| User Says | Resolves To |
|-----------|------------|
| `cover-image/ai-project` | `cover-image/ai-project/prompts/cover.md` |
| `ai-project` | `cover-image/ai-project/prompts/cover.md` |
| `cover-image/ai-project/prompts/cover.md` | Direct file |
| `cover-image/ai-project/prompts/01-cover.md` | Direct file |
| `cover.md` | Search all `prompts/cover.md` files |

If multiple matches found, the script lists them and asks the user to choose.

## Workflow

### Step 1: Parse User Input

Extract the target project/prompt from user message. Examples:
- "用即梦生图，cover-image/ai-project 下的 prompt" → `cover-image/ai-project`
- "即梦生图 ai-project" → `ai-project`
- "用 cover-image/xxx/prompts/cover.md 生图" → full path

### Step 2: Confirm Options (Optional)

If user didn't specify all parameters, ask:
- Aspect ratio (default: from prompt frontmatter, fallback 2.35:1)
- Seed (default: -1 random)
- Keep-all mode (default: false, auto-backup existing)

**Skip confirmation** if user says "直接生成", "不用确认", "--quick", etc.

### Step 3: Run Script

Execute with resolved path and confirmed options.

### Step 4: Report Result

```
即梦封面已生成!

提示词: <path>
画幅: <ratio> (<width>x<height>)
Seed: <seed>
输出: <directory>

文件:
✓ cover.png (最新)
✓ cover-1.png (旧版本备份)
```

## File Structure Convention

```
cover-image/<project>/
├── prompts/
│   ├── cover.md                # Current prompt
│   ├── 20260430-102830-cover.md  # Prompt backup (timestamped)
│   └── 01-cover-slug.md        # Historical prompts
├── cover.png                   # Latest generated image
├── cover-1.png                 # Previous version
└── cover-2.png                 # Older version
```

Images live at the same level as `prompts/`, NOT inside it.

## Error Handling

The script exits with non-zero code on failure. Common errors:
- API key not configured → check `.env`
- Prompt file not found → ask user to specify
- Text risk not pass → suggest modifying prompt
- Timeout (300s) → report and suggest retry

## Dependencies

- `volcengine` SDK
- `python-dotenv`
- Virtual environment at project root `.venv/`

If dependencies missing, the script attempts auto-install.
