"""
通义万相 (Qwen Wanxiang) 后端
支持阿里云通义万相的文生图 API

注意: 请填写正确的 API 配置信息
"""

import json
import urllib.request
import urllib.parse
import os
import sys

class QwenWanxiangBackend:
    NAME = "qwen-wanxiang"
    DISPLAY_NAME = "通义万相"

    # TODO: 请确认正确的 API 地址
    BASE_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    MODEL_NAME = "wanxiang-v1"  # TODO: 确认模型名称

    def __init__(self, api_key: str):
        self.api_key = api_key

    def generate(self, prompt: str, output_path: str, width: int = 1024, height: int = 1024) -> dict:
        """
        调用通义万相 API 生成图片

        Args:
            prompt: 生成图像的文字描述
            output_path: 输出文件路径
            width: 图像宽度
            height: 图像高度

        Returns:
            dict: 包含状态和图片路径
        """
        if not self.api_key:
            return {"success": False, "error": "API key 未配置"}

        url = f"{self.BASE_URL}/images/generations"

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}"
        }

        payload = {
            "model": self.MODEL_NAME,
            "prompt": prompt,
            "n": 1,
            "size": f"{width}x{height}"
        }

        try:
            req = urllib.request.Request(
                url,
                data=json.dumps(payload).encode("utf-8"),
                headers=headers,
                method="POST"
            )

            with urllib.request.urlopen(req, timeout=60) as response:
                result = json.loads(response.read().decode("utf-8"))

            if "data" in result and len(result["data"]) > 0:
                image_url = result["data"][0].get("url")
                if image_url:
                    return self._download_image(image_url, output_path)

            return {"success": False, "error": result.get("error", {}).get("message", "未知错误")}

        except Exception as e:
            return {"success": False, "error": str(e)}

    def _download_image(self, url: str, output_path: str) -> dict:
        """下载图片到本地"""
        try:
            req = urllib.request.Request(url)
            with urllib.request.urlopen(req, timeout=60) as response:
                image_data = response.read()

            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            with open(output_path, "wb") as f:
                f.write(image_data)

            return {"success": True, "path": output_path}

        except Exception as e:
            return {"success": False, "error": f"下载失败: {str(e)}"}


def generate_wanxiang_image(prompt: str, api_key: str, output_path: str,
                            width: int = 1024, height: int = 1024) -> dict:
    """通义万相图片生成的便捷函数"""
    backend = QwenWanxiangBackend(api_key)
    return backend.generate(prompt, output_path, width, height)


if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("用法: python backend_qwen_wanxiang.py <api_key> <prompt> <output_path>")
        sys.exit(1)

    api_key = sys.argv[1]
    prompt = sys.argv[2]
    output_path = sys.argv[3]

    result = generate_wanxiang_image(prompt, api_key, output_path)

    if result["success"]:
        print(f"图片已保存至: {result['path']}")
    else:
        print(f"生成失败: {result['error']}")
        sys.exit(1)
