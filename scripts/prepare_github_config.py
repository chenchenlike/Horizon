#!/usr/bin/env python3
"""Write data/config.json for GitHub Actions from data/config.github.json.

The checked-in GitHub config defaults to DeepSeek. Optional environment
variables and whichever API key is present can switch the provider without
editing the JSON file:

- HORIZON_AI_PROVIDER
- HORIZON_AI_MODEL
- HORIZON_AI_API_KEY_ENV
- HORIZON_AI_BASE_URL

If those overrides are unset and the default key is missing, the first
available known key is selected (DeepSeek, Gemini, Groq, OpenAI, and other
Horizon providers). Groq and other OpenAI-compatible gateways use
provider=openai plus a base URL. Gemini auto-config uses Horizon's
ai.models fallback: gemini-3.5-flash-lite, then gemini-3.1-flash-lite.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.models import AIProvider  # noqa: E402
from src.storage.manager import ConfigError, StorageManager  # noqa: E402

SOURCE_CONFIG = ROOT / "data" / "config.github.json"
TARGET_CONFIG = ROOT / "data" / "config.json"

# Preference order used only when the configured key is missing and the
# operator did not set HORIZON_AI_PROVIDER.
AUTO_PROVIDERS: list[dict[str, str | None]] = [
    {
        "provider": "deepseek",
        "model": "deepseek-v4-flash",
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com",
    },
    {
        "provider": "gemini",
        "model": "gemini-3.5-flash-lite",
        "api_key_env": "GOOGLE_API_KEY",
        "base_url": None,
    },
    {
        "provider": "openai",
        "model": "llama-3.3-70b-versatile",
        "api_key_env": "GROQ_API_KEY",
        "base_url": "https://api.groq.com/openai/v1",
    },
    {
        "provider": "openai",
        "model": "gpt-5-mini",
        "api_key_env": "OPENAI_API_KEY",
        "base_url": None,
    },
    {
        "provider": "anthropic",
        "model": "claude-sonnet-5-5",
        "api_key_env": "ANTHROPIC_API_KEY",
        "base_url": None,
    },
    {
        "provider": "ali",
        "model": "qwen-plus",
        "api_key_env": "DASHSCOPE_API_KEY",
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    },
    {
        "provider": "minimax",
        "model": "MiniMax-M3.1-Flash",
        "api_key_env": "MINIMAX_API_KEY",
        "base_url": "https://api.minimax.io/v1",
    },
    {
        "provider": "doubao",
        "model": "doubao-pro-32k",
        "api_key_env": "DOUBAO_API_KEY",
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
    },
    {
        "provider": "atlascloud",
        "model": "deepseek-ai/deepseek-v4-flash",
        "api_key_env": "ATLASCLOUD_API_KEY",
        "base_url": "https://api.atlascloud.ai/v1",
    },
    {
        "provider": "openai",
        "model": "gpt-5-mini",
        "api_key_env": "LLM_API_KEY",
        "base_url": None,
    },
]

PROVIDER_DEFAULTS: dict[str, dict[str, str | None]] = {
    "deepseek": {
        "model": "deepseek-v4-flash",
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com",
    },
    "gemini": {
        "model": "gemini-3.5-flash-lite",
        "api_key_env": "GOOGLE_API_KEY",
        "base_url": None,
    },
    "openai": {
        "model": "gpt-5-mini",
        "api_key_env": "OPENAI_API_KEY",
        "base_url": None,
    },
    "anthropic": {
        "model": "claude-sonnet-5-5",
        "api_key_env": "ANTHROPIC_API_KEY",
        "base_url": None,
    },
    "ali": {
        "model": "qwen-plus",
        "api_key_env": "DASHSCOPE_API_KEY",
        "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
    },
    "minimax": {
        "model": "MiniMax-M3.1-Flash",
        "api_key_env": "MINIMAX_API_KEY",
        "base_url": "https://api.minimax.io/v1",
    },
    "doubao": {
        "model": "doubao-pro-32k",
        "api_key_env": "DOUBAO_API_KEY",
        "base_url": "https://ark.cn-beijing.volces.com/api/v3",
    },
    "atlascloud": {
        "model": "deepseek-ai/deepseek-v4-flash",
        "api_key_env": "ATLASCLOUD_API_KEY",
        "base_url": "https://api.atlascloud.ai/v1",
    },
}

# Google AI Studio free-tier quotas are per model. Keep a second lite model
# so a daily cap on the primary model does not fail the whole digest.
GEMINI_FALLBACK_MODEL = "gemini-3.1-flash-lite"
_AI_MODEL_ENTRY_KEYS = {
    "provider",
    "model",
    "base_url",
    "api_key_env",
    "chatgpt_account",
    "extra_body",
    "azure_endpoint_env",
    "api_version",
}


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def _key_present(name: str | None) -> bool:
    return bool(name) and bool(_env(name))


def _apply_ai_settings(ai: dict[str, Any]) -> dict[str, Any]:
    updated = dict(ai)
    provider = _env("HORIZON_AI_PROVIDER")
    model = _env("HORIZON_AI_MODEL")
    api_key_env = _env("HORIZON_AI_API_KEY_ENV")
    base_url = _env("HORIZON_AI_BASE_URL")

    if provider:
        try:
            AIProvider(provider)
        except ValueError as exc:
            known = ", ".join(item.value for item in AIProvider)
            raise SystemExit(
                f"Unsupported HORIZON_AI_PROVIDER={provider!r}. Use one of: {known}"
            ) from exc
        defaults = PROVIDER_DEFAULTS.get(provider, {})
        updated["provider"] = provider
        if not model:
            model = str(defaults.get("model") or updated.get("model") or "")
        if not api_key_env:
            api_key_env = str(defaults.get("api_key_env") or updated.get("api_key_env") or "")
        if not base_url and defaults.get("base_url"):
            base_url = str(defaults["base_url"])
        # Groq is OpenAI-compatible: keep provider=openai and fill Groq defaults
        # when the operator stored a Groq key but did not name a base URL.
        if provider == "openai" and not base_url and _key_present("GROQ_API_KEY") and not _key_present("OPENAI_API_KEY"):
            api_key_env = api_key_env or "GROQ_API_KEY"
            if api_key_env == "GROQ_API_KEY":
                base_url = "https://api.groq.com/openai/v1"
                if not _env("HORIZON_AI_MODEL"):
                    model = "llama-3.3-70b-versatile"
    elif not _key_present(str(updated.get("api_key_env") or "")):
        for candidate in AUTO_PROVIDERS:
            if _key_present(str(candidate["api_key_env"])):
                updated["provider"] = candidate["provider"]
                updated["model"] = candidate["model"]
                updated["api_key_env"] = candidate["api_key_env"]
                if candidate["base_url"]:
                    updated["base_url"] = candidate["base_url"]
                else:
                    updated.pop("base_url", None)
                print(
                    "Selected AI provider "
                    f"{candidate['provider']} / {candidate['model']} "
                    f"from {candidate['api_key_env']}."
                )
                break

    if model:
        updated["model"] = model
    if api_key_env:
        updated["api_key_env"] = api_key_env
    if base_url:
        updated["base_url"] = base_url
    elif _env("HORIZON_AI_PROVIDER") and not PROVIDER_DEFAULTS.get(provider, {}).get("base_url"):
        updated.pop("base_url", None)

    if updated.get("provider") == "gemini" and not _env("HORIZON_AI_MODEL"):
        updated = _gemini_fallback_config(updated)

    if "models" in updated:
        names = " -> ".join(
            f"{entry.get('provider')}/{entry.get('model')}" for entry in updated["models"]
        )
        print(f"Using AI model fallback chain: {names}.")
    else:
        print(
            "Using AI provider "
            f"{updated.get('provider')} / {updated.get('model')} "
            f"(api_key_env={updated.get('api_key_env')})."
        )
    return updated


def _gemini_fallback_config(ai: dict[str, Any]) -> dict[str, Any]:
    """Rewrite a single Gemini config into Horizon's ordered ai.models list."""
    api_key_env = str(ai.get("api_key_env") or "GOOGLE_API_KEY")
    primary = str(ai.get("model") or PROVIDER_DEFAULTS["gemini"]["model"])
    models = [
        {
            "provider": "gemini",
            "model": primary,
            "api_key_env": api_key_env,
        }
    ]
    if primary != GEMINI_FALLBACK_MODEL:
        models.append(
            {
                "provider": "gemini",
                "model": GEMINI_FALLBACK_MODEL,
                "api_key_env": api_key_env,
            }
        )
    rewritten = {key: value for key, value in ai.items() if key not in _AI_MODEL_ENTRY_KEYS}
    rewritten.pop("provider_chain", None)
    rewritten["models"] = models
    return rewritten


def prepare_config(
    source: Path = SOURCE_CONFIG,
    target: Path = TARGET_CONFIG,
) -> Path:
    data = json.loads(source.read_text(encoding="utf-8"))
    if not isinstance(data.get("ai"), dict):
        raise SystemExit(f"{source} is missing an ai object")
    data["ai"] = _apply_ai_settings(data["ai"])
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    try:
        StorageManager(data_dir=str(target.parent), config_path=str(target)).load_config()
    except (ConfigError, OSError, ValueError) as exc:
        raise SystemExit(f"Prepared config failed Horizon validation: {exc}") from exc
    return target


def main() -> int:
    path = prepare_config()
    print(f"Wrote {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
