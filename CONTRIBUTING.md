# Contributing to Camknife Skills

Thank you for your interest in contributing to Camknife Skills! This document provides guidelines and instructions for contributing.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Adding New Skills](#adding-new-skills)
  - [Improving Documentation](#improving-documentation)
- [Skill Development Guidelines](#skill-development-guidelines)
- [Pull Request Process](#pull-request-process)
- [Community](#community)

---

## Code of Conduct

This project and everyone participating in it is governed by our commitment to:

- Being respectful and inclusive
- Welcoming newcomers
- Focusing on constructive feedback
- Prioritizing user experience

## Getting Started

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/camknife-skills.git
   cd camknife-skills
   ```
3. **Install dependencies**:
   ```bash
   bun install
   # or
   npm install
   ```
4. **Create a branch** for your changes:
   ```bash
   git checkout -b feature/my-new-skill
   ```

---

## How to Contribute

### Reporting Bugs

Before creating a bug report, please:

1. Check if the bug has already been reported in [Issues](https://github.com/JimLiu/camknife-skills/issues)
2. Try to isolate the problem with minimal reproduction steps

When reporting a bug, include:

- **Skill name** (if applicable)
- **Environment**: OS, Node/Bun version
- **Steps to reproduce**
- **Expected behavior**
- **Actual behavior**
- **Error messages** (if any)

### Suggesting Enhancements

We welcome feature suggestions! Please:

1. Check if the enhancement has already been suggested
2. Provide a clear use case
3. Explain why it would benefit the community

### Adding New Skills

New skills are the heart of this project! Here's how to add one:

#### 1. Create Skill Directory

```bash
mkdir skills/my-new-skill
cd skills/my-new-skill
```

#### 2. Required Files

```
skills/my-new-skill/
├── SKILL.md              # REQUIRED - Main skill definition
├── README.md             # Optional - Additional documentation
└── [implementation files] # Optional - Scripts, configs, etc.
```

#### 3. SKILL.md Template

```markdown
---
name: my-skill
description: Clear, concise description of what this skill does and when to trigger it
version: 1.0.0
metadata:
  openclaw:
    homepage: https://github.com/JimLiu/camknife-skills/tree/main/skills/my-new-skill
    requires:
      anyBins: [bun, node, python]
---

# My Skill

Brief introduction to the skill.

## User Input Tools

When this skill prompts the user, follow this tool-selection rule (priority order):

1. **Prefer built-in user-input tools** exposed by the current agent runtime
2. **Fallback**: if no such tool exists, emit a numbered plain-text message
3. **Batching**: combine all applicable questions into a single call if supported

## Workflow

```
Step 1: Description of first step
Step 2: Description of second step
Step 3: Description of third step
```

### Progress Checklist

```
- [ ] Step 1: [Description]
- [ ] Step 2: [Description]
- [ ] Step 3: [Description]
```

## Options

| Option | Description | Default |
|--------|-------------|---------|
| `--flag` | What this flag does | `default_value` |

## Examples

### Example 1: Basic Usage

```bash
# Show how to use the skill
```

### Example 2: Advanced Usage

```bash
# Show advanced usage
```

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| Error message | What causes it | How to fix it |

## References

- Link to relevant documentation
- Link to API references
- Link to related skills
```

#### 4. Update registry.json

Add your skill to `registry.json`:

```json
{
  "name": "my-new-skill",
  "display_name": "My New Skill",
  "description": "Clear description of what this skill does",
  "version": "1.0.0",
  "category": "Category Name",
  "path": "skills/my-new-skill",
  "triggers": [
    "trigger phrase 1",
    "trigger phrase 2"
  ],
  "metadata": {
    "openclaw": {
      "homepage": "https://github.com/JimLiu/camknife-skills/tree/main/skills/my-new-skill",
      "requires": {
        "anyBins": ["bun", "node"]
      }
    },
    "runtime": "typescript",
    "dependencies": []
  },
  "author": "Your Name",
  "tags": ["tag1", "tag2"]
}
```

#### 5. Skill Categories

Choose the most appropriate category:

- **Image Generation**: Skills for generating images, covers, visual content
- **Content Publishing**: Skills for publishing to social media, blogs, etc.
- **Knowledge Management**: Skills for organizing, compiling, querying knowledge
- **Development**: Skills for coding, building, deploying
- **Automation**: Skills for workflows, pipelines, automation
- **General**: General purpose utilities

#### 6. Test Your Skill

```bash
# Build the CLI
bun run build

# Test listing
node dist/cli.js list

# Test info
node dist/cli.js info my-new-skill

# Test install
node dist/cli.js install my-new-skill ./test-output
```

### Improving Documentation

Documentation improvements are always welcome:

- Fix typos
- Clarify instructions
- Add examples
- Translate to other languages
- Improve formatting

---

## Skill Development Guidelines

### Best Practices

1. **Clear Description**: The `description` in frontmatter should clearly explain what the skill does and when to use it

2. **Progressive Disclosure**: Start with simple examples, then show advanced usage

3. **Error Handling**: Document common errors and their solutions

4. **Tool Agnostic**: When possible, write skills that work across different agent platforms

5. **User Confirmation**: For destructive operations, always confirm with the user

6. **State Management**: Document any state files or configuration

### Skill Structure Guidelines

```
skills/{skill-name}/
├── SKILL.md              # Main definition (REQUIRED)
├── scripts/              # Implementation
│   ├── run.ts            # Main entry point
│   └── helpers/          # Helper modules
├── references/           # Documentation
│   ├── config/           # Configuration guides
│   ├── workflow/         # Workflow documentation
│   └── api/              # API references
├── assets/               # Templates, static files
│   └── templates/
└── examples/             # Example inputs/outputs
    └── example-input.md
```

### Writing Good SKILL.md

1. **Frontmatter is Critical**: The frontmatter is used for discovery and indexing

2. **Use Clear Headings**: Make the skill easy to scan

3. **Include Checklists**: Progress checklists help agents track execution

4. **Document Triggers**: Clearly document what phrases should trigger this skill

5. **Version Your Skill**: Use semantic versioning

6. **Document Requirements**: List all required binaries, APIs, or services

### Example Triggers

```yaml
triggers:
  - "generate cover image"
  - "create cover"
  - "make a cover"
  - "封面生成"
  - "生成封面"
```

---

## Pull Request Process

1. **Update Documentation**: Ensure all documentation reflects your changes

2. **Test Your Changes**:
   ```bash
   bun run build
   bun run dev -- list
   ```

3. **Update registry.json**: If adding/modifying a skill

4. **Write a Good PR Description**:
   - What changed and why
   - How to test the changes
   - Any breaking changes

5. **Submit the PR**:
   - Use a clear, descriptive title
   - Reference any related issues
   - Add appropriate labels

### PR Review Process

1. **Automated Checks**: CI will run linting and basic tests
2. **Manual Review**: Maintainers will review for:
   - Code quality
   - Documentation clarity
   - Adherence to guidelines
3. **Feedback**: Address any requested changes
4. **Merge**: Once approved, a maintainer will merge

---

## Community

### Getting Help

- 💬 **GitHub Discussions**: For questions and general discussion
- 🐛 **GitHub Issues**: For bug reports and feature requests
- 📧 **Email**: For private inquiries, create an issue first

### Recognition

Contributors will be:
- Listed in the README
- Mentioned in release notes
- Credited in relevant documentation

---

## Development Setup

### Prerequisites

- Node.js >= 18.0.0
- Bun >= 1.0.0 (recommended)

### Setup Commands

```bash
# Clone and setup
git clone https://github.com/JimLiu/camknife-skills.git
cd camknife-skills
bun install

# Development mode
bun run dev -- list

# Build for production
bun run build

# Run built version
node dist/cli.js list
```

---

## Questions?

If you have questions about contributing:

1. Check existing [documentation](./README.md)
2. Search [existing issues](https://github.com/JimLiu/camknife-skills/issues)
3. Start a [discussion](https://github.com/JimLiu/camknife-skills/discussions)

Thank you for contributing to Camknife Skills! 🎉
