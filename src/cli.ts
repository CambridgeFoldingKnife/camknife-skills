#!/usr/bin/env node
/**
 * Camknife Skills CLI
 * A unified CLI for managing and installing AI agent skills
 */

import { readdir, readFile, copyFile, mkdir, access } from "fs/promises";
import { join, resolve, dirname, basename } from "path";
import { existsSync } from "fs";
import { fileURLToPath } from "url";

// Get __dirname equivalent for ES modules (works in both Node and Bun)
const __filename = fileURLToPath(import.meta.url);
const __dirname = dirname(__filename);

const SKILLS_DIR = join(__dirname, "..", "skills");
const REGISTRY_FILE = join(__dirname, "..", "registry.json");

interface SkillInfo {
  name: string;
  description: string;
  version?: string;
  metadata?: {
    openclaw?: {
      homepage?: string;
      requires?: {
        anyBins?: string[];
      };
    };
  };
  path: string;
  category: string;
}

interface Registry {
  version: string;
  skills: SkillInfo[];
}

// Colors for terminal output
const colors = {
  reset: "\x1b[0m",
  bright: "\x1b[1m",
  dim: "\x1b[2m",
  green: "\x1b[32m",
  yellow: "\x1b[33m",
  blue: "\x1b[34m",
  magenta: "\x1b[35m",
  cyan: "\x1b[36m",
  red: "\x1b[31m",
};

function print(message: string, color: keyof typeof colors = "reset"): void {
  console.log(`${colors[color]}${message}${colors.reset}`);
}

function printHeader(title: string): void {
  console.log();
  print(`═`.repeat(60), "cyan");
  print(`  ${title}`, "bright");
  print(`═`.repeat(60), "cyan");
  console.log();
}

async function parseSkillMd(skillPath: string): Promise<SkillInfo | null> {
  const skillMdPath = join(skillPath, "SKILL.md");
  
  try {
    await access(skillMdPath);
    const content = await readFile(skillMdPath, "utf-8");
    
    // Parse frontmatter
    const frontmatterMatch = content.match(/^---\s*\n([\s\S]*?)\n---/);
    let name = basename(skillPath);
    let description = "";
    let version = "1.0.0";
    let metadata: any = {};
    
    if (frontmatterMatch) {
      const fm = frontmatterMatch[1];
      
      const nameMatch = fm.match(/name:\s*(.+)/);
      if (nameMatch) name = nameMatch[1].trim();
      
      const descMatch = fm.match(/description:\s*(.+)/);
      if (descMatch) description = descMatch[1].trim();
      
      const verMatch = fm.match(/version:\s*(.+)/);
      if (verMatch) version = verMatch[1].trim();
      
      const metaMatch = fm.match(/metadata:\s*([\s\S]*?)(?=\n\w|$)/);
      if (metaMatch) {
        try {
          metadata = JSON.parse(metaMatch[1].replace(/\n/g, " "));
        } catch {
          // Ignore metadata parse errors
        }
      }
    }
    
    // Extract description from first paragraph if not in frontmatter
    if (!description) {
      const descMatch = content.match(/# .+\n+(.+?)(?=\n##|\n\n|$)/);
      if (descMatch) description = descMatch[1].trim();
    }
    
    return {
      name,
      description,
      version,
      metadata,
      path: skillPath,
      category: categorizeSkill(name),
    };
  } catch {
    return null;
  }
}

function categorizeSkill(name: string): string {
  const categories: Record<string, string[]> = {
    "Image Generation": ["cover", "image", "jimeng", "imagine", "photo"],
    "Content Publishing": ["wechat", "post", "publish", "social"],
    "Knowledge Management": ["wiki", "knowledge", "note", "research"],
    "Development": ["code", "dev", "git", "build"],
    "Automation": ["auto", "workflow", "pipeline"],
  };
  
  const lowerName = name.toLowerCase();
  for (const [category, keywords] of Object.entries(categories)) {
    if (keywords.some(kw => lowerName.includes(kw))) {
      return category;
    }
  }
  return "General";
}

async function discoverSkills(): Promise<SkillInfo[]> {
  const skills: SkillInfo[] = [];
  
  try {
    const entries = await readdir(SKILLS_DIR, { withFileTypes: true });
    
    for (const entry of entries) {
      if (entry.isDirectory()) {
        const skillPath = join(SKILLS_DIR, entry.name);
        const skill = await parseSkillMd(skillPath);
        if (skill) {
          skills.push(skill);
        }
      }
    }
  } catch (error) {
    print(`Error reading skills directory: ${error}`, "red");
  }
  
  return skills.sort((a, b) => a.name.localeCompare(b.name));
}

async function listSkills(): Promise<void> {
  printHeader("Available Skills");
  
  const skills = await discoverSkills();
  
  if (skills.length === 0) {
    print("No skills found.", "yellow");
    return;
  }
  
  // Group by category
  const byCategory: Record<string, SkillInfo[]> = {};
  for (const skill of skills) {
    if (!byCategory[skill.category]) {
      byCategory[skill.category] = [];
    }
    byCategory[skill.category].push(skill);
  }
  
  for (const [category, categorySkills] of Object.entries(byCategory)) {
    print(`\n📁 ${category}`, "bright");
    print(`─`.repeat(50), "dim");
    
    for (const skill of categorySkills) {
      const version = skill.version ? ` v${skill.version}` : "";
      print(`  🔹 ${skill.name}${version}`, "green");
      
      // Wrap description to ~50 chars
      const desc = skill.description || "No description";
      if (desc.length > 50) {
        print(`     ${desc.substring(0, 47)}...`, "dim");
      } else {
        print(`     ${desc}`, "dim");
      }
    }
  }
  
  console.log();
  print(`Total: ${skills.length} skills`, "cyan");
}

async function showSkillDetails(skillName: string): Promise<void> {
  const skills = await discoverSkills();
  const skill = skills.find(s => s.name.toLowerCase() === skillName.toLowerCase());
  
  if (!skill) {
    print(`Skill "${skillName}" not found.`, "red");
    print(`Run 'npx camknife-skills list' to see available skills.`, "yellow");
    return;
  }
  
  printHeader(skill.name);
  
  if (skill.version) {
    print(`Version: ${skill.version}`, "cyan");
  }
  
  print(`\n${skill.description}`, "reset");
  print(`\nCategory: ${skill.category}`, "yellow");
  print(`Location: ${skill.path}`, "dim");
  
  if (skill.metadata?.openclaw?.requires?.anyBins) {
    print(`\nRequirements:`, "bright");
    for (const bin of skill.metadata.openclaw.requires.anyBins) {
      print(`  • ${bin}`, "reset");
    }
  }
  
  // Show SKILL.md content preview
  try {
    const skillMd = await readFile(join(skill.path, "SKILL.md"), "utf-8");
    const workflowMatch = skillMd.match(/## Workflow[\s\S]*?(?=\n## |$)/);
    if (workflowMatch) {
      print(`\nWorkflow Preview:`, "bright");
      const lines = workflowMatch[0].split("\n").slice(1, 10);
      for (const line of lines) {
        if (line.trim()) {
          print(`  ${line.substring(0, 60)}`, "dim");
        }
      }
    }
  } catch {
    // Ignore
  }
}

async function installSkill(skillName: string, targetDir: string = "./.skills"): Promise<void> {
  const skills = await discoverSkills();
  const skill = skills.find(s => s.name.toLowerCase() === skillName.toLowerCase());
  
  if (!skill) {
    print(`Skill "${skillName}" not found.`, "red");
    print(`Available skills:`, "yellow");
    await listSkills();
    return;
  }
  
  printHeader(`Installing ${skill.name}`);
  
  // Create target directory
  const installPath = resolve(targetDir, skill.name);
  await mkdir(installPath, { recursive: true });
  
  // Copy SKILL.md
  const sourceSkillMd = join(skill.path, "SKILL.md");
  const targetSkillMd = join(installPath, "SKILL.md");
  await copyFile(sourceSkillMd, targetSkillMd);
  
  print(`✅ Installed SKILL.md`, "green");
  
  // Copy scripts if exist
  const sourceScripts = join(skill.path, "scripts");
  const targetScripts = join(installPath, "scripts");
  
  try {
    await access(sourceScripts);
    await mkdir(targetScripts, { recursive: true });
    
    const scriptFiles = await readdir(sourceScripts, { recursive: true });
    for (const file of scriptFiles) {
      const srcPath = join(sourceScripts, file);
      const tgtPath = join(targetScripts, file);
      
      // Create subdirectories if needed
      await mkdir(dirname(tgtPath), { recursive: true });
      await copyFile(srcPath, tgtPath);
    }
    
    print(`✅ Installed scripts/`, "green");
  } catch {
    // No scripts directory
  }
  
  // Copy references if exist
  const sourceRefs = join(skill.path, "references");
  const targetRefs = join(installPath, "references");
  
  try {
    await access(sourceRefs);
    await mkdir(targetRefs, { recursive: true });
    
    // Simple copy - in production might want recursive directory copy
    const refFiles = await readdir(sourceRefs, { recursive: true });
    for (const file of refFiles) {
      const srcPath = join(sourceRefs, file);
      const tgtPath = join(targetRefs, file);
      await mkdir(dirname(tgtPath), { recursive: true });
      await copyFile(srcPath, tgtPath);
    }
    
    print(`✅ Installed references/`, "green");
  } catch {
    // No references directory
  }
  
  print(`\n📍 Installed to: ${installPath}`, "cyan");
  print(`\nUsage:`, "bright");
  print(`  1. Read the SKILL.md: cat ${join(installPath, "SKILL.md")}`, "reset");
  print(`  2. Configure the skill following the instructions in SKILL.md`, "reset");
  print(`  3. Run the skill as documented`, "reset");
}

async function installAll(targetDir: string = "./.skills"): Promise<void> {
  const skills = await discoverSkills();
  
  printHeader(`Installing All Skills (${skills.length} total)`);
  
  for (const skill of skills) {
    await installSkill(skill.name, targetDir);
    console.log();
  }
  
  print(`✅ All skills installed to ${resolve(targetDir)}`, "green");
}

async function generateRegistry(): Promise<void> {
  const skills = await discoverSkills();
  
  const registry: Registry = {
    version: "1.0.0",
    skills: skills.map(s => ({
      name: s.name,
      description: s.description,
      version: s.version,
      metadata: s.metadata,
      path: `skills/${basename(s.path)}`,
      category: s.category,
    })),
  };
  
  // Note: In a real scenario, we'd write this to a file
  // But for now, just display it
  printHeader("Registry Preview");
  print(JSON.stringify(registry, null, 2), "dim");
}

async function showHelp(): Promise<void> {
  printHeader("Camknife Skills CLI");
  
  print(`A collection of AI agent skills for content creation,`, "reset");
  print(`image generation, and knowledge management.`, "reset");
  
  print(`\nCommands:`, "bright");
  print(`  list                         List all available skills`, "reset");
  print(`  info <skill-name>            Show detailed info about a skill`, "reset");
  print(`  install <skill-name> [dir]   Install a skill to target directory`, "reset");
  print(`  install-all [dir]            Install all skills`, "reset");
  print(`  registry                     Generate registry.json preview`, "reset");
  print(`  help                         Show this help message`, "reset");
  
  print(`\nExamples:`, "bright");
  print(`  npx camknife-skills list`, "cyan");
  print(`  npx camknife-skills info baoyu-cover-image`, "cyan");
  print(`  npx camknife-skills install baoyu-cover-image ./my-skills`, "cyan");
  print(`  npx bun camknife-skills list`, "cyan");
  
  print(`\nRepository:`, "bright");
  print(`  https://github.com/JimLiu/camknife-skills`, "blue");
}

// Main CLI
async function main(): Promise<void> {
  const args = process.argv.slice(2);
  const command = args[0] || "help";
  
  switch (command.toLowerCase()) {
    case "list":
    case "ls":
      await listSkills();
      break;
      
    case "info":
    case "show":
      if (!args[1]) {
        print("Usage: npx camknife-skills info <skill-name>", "yellow");
        break;
      }
      await showSkillDetails(args[1]);
      break;
      
    case "install":
      if (!args[1]) {
        print("Usage: npx camknife-skills install <skill-name> [target-dir]", "yellow");
        break;
      }
      await installSkill(args[1], args[2]);
      break;
      
    case "install-all":
      await installAll(args[1]);
      break;
    
    case "registry":
      await generateRegistry();
      break;
      
    case "help":
    case "-h":
    case "--help":
    default:
      await showHelp();
      break;
  }
}

// Run CLI
main().catch(error => {
  console.error(`${colors.red}Error: ${error}${colors.reset}`);
  process.exit(1);
});
