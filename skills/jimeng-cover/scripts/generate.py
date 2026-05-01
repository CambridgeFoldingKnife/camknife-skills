#!/usr/bin/env python3
"""即梦 (Jimeng) 封面图片生成脚本"""

import argparse
import base64
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

try:
    from dotenv import load_dotenv
except ImportError:
    print("[!] python-dotenv 未安装，正在尝试安装...")
    os.system("pip install python-dotenv")
    from dotenv import load_dotenv

try:
    from volcengine.visual.VisualService import VisualService
except ImportError:
    print("[!] volcengine SDK 未安装，正在尝试安装...")
    os.system("pip install volcengine")
    from volcengine.visual.VisualService import VisualService

ASPECT_RATIOS = {
    "2.35:1": {"width": 2048, "height": 872},
    "16:9": {"width": 1664, "height": 936},
    "4:3": {"width": 1472, "height": 1104},
    "3:2": {"width": 1584, "height": 1056},
    "1:1": {"width": 1328, "height": 1328},
    "3:4": {"width": 1104, "height": 1472},
}


def resolve_prompt_path(user_input, base_dir=None):
    """
    根据用户输入解析 prompt 文件路径。
    
    支持以下方式：
    1. 完整路径: cover-image/project/prompts/cover.md
    2. 项目目录: cover-image/project  -> prompts/cover.md
    3. 仅文件名: cover.md             -> 搜索 base_dir 下所有匹配
    4. 仅项目名: project              -> cover-image/project/prompts/cover.md
    """
    if base_dir is None:
        base_dir = Path.cwd()

    user_path = Path(user_input)
    
    # 情况1: 用户提供了完整文件路径且文件存在
    if user_path.is_file() and user_path.name.endswith('.md'):
        return user_path
    
    # 情况2: 用户提供了目录路径
    if user_path.is_dir():
        prompt_file = user_path / "prompts" / "cover.md"
        if prompt_file.exists():
            return prompt_file
    
    # 情况3: 用户提供了相对路径（如 cover-image/xxx）
    candidate = base_dir / user_path
    if candidate.is_file():
        return candidate
    if candidate.is_dir():
        prompt_file = candidate / "prompts" / "cover.md"
        if prompt_file.exists():
            return prompt_file
    
    # 情况4: 用户只提供了项目名（如 ai-project）
    # 尝试 cover-image/{project}/prompts/cover.md
    cover_image_dir = base_dir / "cover-image"
    if cover_image_dir.is_dir():
        candidate = cover_image_dir / user_path / "prompts" / "cover.md"
        if candidate.exists():
            return candidate
    
    # 情况5: 递归搜索所有 prompts/*.md 文件
    all_prompts = list(base_dir.rglob("prompts/*.md"))
    matches = [p for p in all_prompts if user_input.lower() in str(p).lower()]
    if matches:
        if len(matches) == 1:
            return matches[0]
        # 多个匹配，返回所有选项让用户选择
        raise AmbiguousPromptError(user_input, matches)
    
    raise FileNotFoundError(f"找不到 prompt 文件: {user_input}")


class AmbiguousPromptError(Exception):
    def __init__(self, user_input, matches):
        self.user_input = user_input
        self.matches = sorted(matches, key=lambda p: p.stat().st_mtime, reverse=True)
        super().__init__(f"找到多个匹配的 prompt 文件: {user_input}")


def load_env_config():
    script_dir = Path(__file__).resolve().parent.parent.parent.parent.parent
    env_path = script_dir / ".env"
    
    if env_path.exists():
        load_dotenv(env_path)
    
    access_key_id = os.getenv("JIMENG_ACCESS_KEY_ID")
    secret_access_key = os.getenv("JIMENG_SECRET_ACCESS_KEY")
    
    if not access_key_id or not secret_access_key:
        print("[错误] .env 中未配置 JIMENG_ACCESS_KEY_ID 或 JIMENG_SECRET_ACCESS_KEY")
        sys.exit(1)
    
    return access_key_id, secret_access_key


def parse_prompt_file(prompt_path, aspect_override=None):
    with open(prompt_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    parts = content.split("---")
    if len(parts) < 3:
        print(f"[警告] prompt 文件格式不标准，使用全部内容作为提示词")
        return content, 1328, 1328, "1:1"
    
    frontmatter = parts[1].strip()
    body = "---".join(parts[2:]).strip()
    
    title = ""
    aspect = aspect_override or "2.35:1"
    for line in frontmatter.split('\n'):
        line = line.strip()
        if line.startswith('title:'):
            title = line.split(':', 1)[1].strip().strip('"').strip("'")
        elif line.startswith('aspect:') and not aspect_override:
            aspect = line.split(':', 1)[1].strip()
    
    dims = ASPECT_RATIOS.get(aspect, ASPECT_RATIOS["2.35:1"])
    return body, dims["width"], dims["height"], aspect


def backup_existing_images(output_dir):
    if output_dir is None or not output_dir.exists():
        return
    
    cover_png = output_dir / "cover.png"
    if not cover_png.exists():
        return
    
    n = 1
    while (output_dir / f"cover-{n}.png").exists():
        n += 1
    backup_path = output_dir / f"cover-{n}.png"
    cover_png.rename(backup_path)
    print(f"[即梦] 已备份旧封面: cover.png → cover-{n}.png")


def save_prompt_backup(prompt_path, output_dir):
    prompts_dir = output_dir / "prompts"
    if not prompts_dir.exists():
        return
    
    timestamp = time.strftime("%Y%m%d-%H%M%S")
    stem = prompt_path.stem
    backup_name = f"{timestamp}-{stem}.md"
    backup_path = prompts_dir / backup_name
    
    if not backup_path.exists():
        import shutil
        shutil.copy2(prompt_path, backup_path)
        print(f"[即梦] 已备份提示词: {backup_name}")


def submit_task(visual_service, prompt, width, height, seed=-1):
    payload = {
        "req_key": "jimeng_t2i_v30",
        "prompt": prompt,
        "use_pre_llm": True,
        "seed": seed,
        "width": width,
        "height": height
    }
    return visual_service.cv_sync2async_submit_task(payload)


def query_task(visual_service, task_id):
    req_json = json.dumps({"return_url": True})
    payload = {
        "req_key": "jimeng_t2i_v30",
        "task_id": task_id,
        "req_json": req_json
    }
    return visual_service.cv_sync2async_get_result(payload)


def download_image(image_url, output_path):
    req = urllib.request.Request(image_url)
    with urllib.request.urlopen(req, timeout=60) as response:
        image_data = response.read()
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(image_data)


def save_image_from_base64(base64_str, output_path):
    image_data = base64.b64decode(base64_str)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "wb") as f:
        f.write(image_data)


def generate(prompt_path, output_dir=None, aspect_override=None, seed=-1, keep_all=False):
    access_key_id, secret_access_key = load_env_config()
    
    prompt_text, width, height, aspect = parse_prompt_file(prompt_path, aspect_override)
    
    if output_dir is None:
        output_dir = prompt_path.parent.parent
    else:
        output_dir = Path(output_dir)
    
    output_path = output_dir / "cover.png"
    
    print(f"[即梦] 提示词: {prompt_path}")
    print(f"[即梦] 输出目录: {output_dir}")
    print(f"[即梦] 画幅: {aspect} ({width}x{height})")
    print(f"[即梦] Seed: {seed}")
    
    if not keep_all:
        backup_existing_images(output_dir)
    
    save_prompt_backup(prompt_path, output_dir)
    
    visual_service = VisualService()
    visual_service.set_ak(access_key_id)
    visual_service.set_sk(secret_access_key)
    
    print(f"\n[即梦] 提交任务...")
    submit_response = submit_task(visual_service, prompt_text, width, height, seed)
    
    if submit_response.get("code") != 10000:
        error_msg = submit_response.get("message", "未知错误")
        print(f"[即梦] 提交失败: {error_msg}")
        sys.exit(1)
    
    task_id = submit_response.get("data", {}).get("task_id")
    if not task_id:
        print(f"[即梦] 未获取到 task_id")
        sys.exit(1)
    
    print(f"[即梦] 任务已提交: {task_id}")
    print(f"[即梦] 等待出图...")
    
    start_time = time.time()
    poll_interval = 5
    max_wait = 300
    
    while time.time() - start_time < max_wait:
        query_response = query_task(visual_service, task_id)
        raw_status = query_response.get("data", {}).get("status")
        elapsed = int(time.time() - start_time)
        
        if isinstance(raw_status, int):
            status_map = {1: "in_queue", 2: "generating", 3: "done", 4: "failed"}
            status = raw_status
            status_str = status_map.get(status, str(status))
        else:
            status_str = str(raw_status)
            status_map = {"in_queue": 1, "generating": 2, "done": 3, "failed": 4}
            status = status_map.get(status_str, 0)
        
        print(f"  [{status_str}] {elapsed}s")
        
        if status == 3:
            code = query_response.get("code")
            if code != 10000:
                error_msg = query_response.get("message", "未知错误")
                print(f"[即梦] 错误: {error_msg}")
                sys.exit(1)
            
            image_urls = query_response.get("data", {}).get("image_urls", [])
            if image_urls:
                download_image(image_urls[0], output_path)
                print(f"\n[即梦] 生成成功! → {output_path}")
                return str(output_path)
            
            binary_data = query_response.get("data", {}).get("binary_data_base64", [])
            if binary_data:
                save_image_from_base64(binary_data[0], output_path)
                print(f"\n[即梦] 生成成功! → {output_path}")
                return str(output_path)
            
            print(f"[即梦] 未获取到图片数据")
            sys.exit(1)
        
        if status == 4 or status_str == "failed":
            print(f"[即梦] 任务失败")
            sys.exit(1)
        
        time.sleep(poll_interval)
    
    print(f"[即梦] 超时 ({max_wait}s)")
    sys.exit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="即梦封面图片生成")
    parser.add_argument("prompt", help="prompt 文件路径或项目名")
    parser.add_argument("--output", "-o", help="输出目录")
    parser.add_argument("--aspect", "-a", choices=list(ASPECT_RATIOS.keys()), help="画幅比例")
    parser.add_argument("--seed", "-s", type=int, default=-1, help="随机种子 (-1=随机)")
    parser.add_argument("--keep-all", "-k", action="store_true", help="保留所有版本，不覆盖")
    
    args = parser.parse_args()
    
    try:
        prompt_path = resolve_prompt_path(args.prompt)
    except AmbiguousPromptError as e:
        print(f"[!] 找到多个匹配的 prompt 文件:")
        for i, p in enumerate(e.matches, 1):
            mtime = time.strftime("%Y-%m-%d %H:%M", time.localtime(p.stat().st_mtime))
            print(f"  [{i}] {p}  ({mtime})")
        choice = input(f"\n请选择序号 (1-{len(e.matches)}): ").strip()
        try:
            idx = int(choice) - 1
            prompt_path = e.matches[idx]
        except (ValueError, IndexError):
            print("[!] 无效选择")
            sys.exit(1)
    except FileNotFoundError as e:
        print(f"[错误] {e}")
        sys.exit(1)
    
    generate(
        prompt_path=prompt_path,
        output_dir=args.output,
        aspect_override=args.aspect,
        seed=args.seed,
        keep_all=args.keep_all
    )
