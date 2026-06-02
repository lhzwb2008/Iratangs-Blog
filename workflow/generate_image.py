#!/usr/bin/env python3
"""Generate article cover via AIHUBMIX OpenAI-compatible Images API."""

from __future__ import annotations

import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_OUT = ROOT / "output" / "images" / "cover.png"


def load_env() -> None:
    env_path = ROOT / ".env"
    if not env_path.exists():
        return
    for line in env_path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        os.environ.setdefault(key.strip(), value.strip())


def generate_image(prompt: str, out_path: Path) -> Path:
    load_env()
    api_key = os.environ.get("AIHUBMIX_API_KEY")
    base_url = os.environ.get("AIHUBMIX_BASE_URL", "https://aihubmix.com/v1").rstrip("/")
    model = os.environ.get("AIHUBMIX_IMAGE_MODEL", "gpt-image-2")
    size = os.environ.get("AIHUBMIX_IMAGE_SIZE", "1024x1536")
    quality = os.environ.get("AIHUBMIX_IMAGE_QUALITY", "low")
    timeout = int(os.environ.get("AIHUBMIX_IMAGE_TIMEOUT", "300"))

    if not api_key:
        raise SystemExit("Missing AIHUBMIX_API_KEY. Copy .env.example to .env")

    payload = json.dumps(
        {
            "model": model,
            "prompt": prompt,
            "size": size,
            "quality": quality,
            "n": 1,
        }
    ).encode()

    req = urllib.request.Request(
        f"{base_url}/images/generations",
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        err = e.read().decode()
        raise SystemExit(f"API error {e.code}: {err}") from e

    item = body["data"][0]
    out_path.parent.mkdir(parents=True, exist_ok=True)

    if "b64_json" in item:
        out_path.write_bytes(base64.b64decode(item["b64_json"]))
    elif "url" in item:
        with urllib.request.urlopen(item["url"], timeout=60) as img_resp:
            out_path.write_bytes(img_resp.read())
    else:
        raise SystemExit(f"Unexpected response keys: {list(item.keys())}")

    return out_path


def main() -> None:
    prompt = (
        sys.argv[1]
        if len(sys.argv) > 1
        else "Editorial illustration: humans and AI agents as a network, corporate blue, flat modern style, vertical 2:3, no text"
    )
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else DEFAULT_OUT
    path = generate_image(prompt, out)
    print(path)


if __name__ == "__main__":
    main()
