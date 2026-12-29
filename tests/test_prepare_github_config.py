from __future__ import annotations

import importlib.util
import json
from pathlib import Path

from src.storage.manager import StorageManager

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "prepare_github_config.py"
GITHUB_CONFIG = ROOT / "data" / "config.github.json"


def load_module():
    spec = importlib.util.spec_from_file_location("prepare_github_config", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


prepare = load_module()


def test_github_config_loads_with_horizon_schema():
    config = StorageManager(
        data_dir=str(GITHUB_CONFIG.parent),
        config_path=str(GITHUB_CONFIG),
    ).load_config()

    assert config.ai.languages == ["zh"]
    assert config.ai.throttle_sec == 4
    assert config.ai.analysis_concurrency == 2
    assert config.ai.enrichment_concurrency == 2
    assert config.sources.hackernews.fetch_top_stories == 15
    assert config.sources.reddit.enabled is False
    assert config.digest.max_items == 8
    assert config.webhook is not None
    assert config.webhook.enabled is False
    rss = {feed.name: feed for feed in config.sources.rss}
    assert rss["LWN.net"].enabled is False
    assert rss["CNBC Finance"].enabled is False
    assert rss["Hugging Face Blog"].enabled is True
    assert rss["OpenAI News"].enabled is True
    assert rss["TechCrunch AI"].enabled is True


def test_prepare_keeps_deepseek_when_default_key_is_present(tmp_path, monkeypatch):
    monkeypatch.setenv("DEEPSEEK_API_KEY", "sk-deepseek")
    monkeypatch.delenv("HORIZON_AI_PROVIDER", raising=False)
    target = tmp_path / "config.json"

    prepare.prepare_config(source=GITHUB_CONFIG, target=target)
    data = json.loads(target.read_text(encoding="utf-8"))

    assert data["ai"]["provider"] == "deepseek"
    assert data["ai"]["api_key_env"] == "DEEPSEEK_API_KEY"
    StorageManager(data_dir=str(tmp_path), config_path=str(target)).load_config()


def test_prepare_selects_gemini_when_only_google_key_exists(tmp_path, monkeypatch):
    for name in (
        "DEEPSEEK_API_KEY",
        "OPENAI_API_KEY",
        "GROQ_API_KEY",
        "ANTHROPIC_API_KEY",
        "HORIZON_AI_PROVIDER",
        "HORIZON_AI_MODEL",
        "HORIZON_AI_API_KEY_ENV",
        "HORIZON_AI_BASE_URL",
    ):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setenv("GOOGLE_API_KEY", "gemini-key")
    target = tmp_path / "config.json"

    prepare.prepare_config(source=GITHUB_CONFIG, target=target)
    data = json.loads(target.read_text(encoding="utf-8"))

    assert "provider" not in data["ai"]
    assert data["ai"]["models"] == [
        {
            "provider": "gemini",
            "model": "gemini-3.5-flash-lite",
            "api_key_env": "GOOGLE_API_KEY",
        },
        {
            "provider": "gemini",
            "model": "gemini-3.1-flash-lite",
            "api_key_env": "GOOGLE_API_KEY",
        },
    ]
    loaded = StorageManager(data_dir=str(tmp_path), config_path=str(target)).load_config()
    assert [entry.model for entry in loaded.ai.models] == [
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite",
    ]


def test_prepare_honors_openai_compatible_overrides(tmp_path, monkeypatch):
    monkeypatch.setenv("HORIZON_AI_PROVIDER", "openai")
    monkeypatch.setenv("HORIZON_AI_MODEL", "qwen3.5")
    monkeypatch.setenv("HORIZON_AI_API_KEY_ENV", "LLM_API_KEY")
    monkeypatch.setenv("HORIZON_AI_BASE_URL", "https://example.com/v1")
    monkeypatch.setenv("LLM_API_KEY", "compat-key")
    target = tmp_path / "config.json"

    prepare.prepare_config(source=GITHUB_CONFIG, target=target)
    data = json.loads(target.read_text(encoding="utf-8"))

    assert data["ai"]["provider"] == "openai"
    assert data["ai"]["model"] == "qwen3.5"
    assert data["ai"]["api_key_env"] == "LLM_API_KEY"
    assert data["ai"]["base_url"] == "https://example.com/v1"
    StorageManager(data_dir=str(tmp_path), config_path=str(target)).load_config()


def test_prepare_uses_gemini_fallback_when_provider_override_has_no_model(tmp_path, monkeypatch):
    monkeypatch.setenv("HORIZON_AI_PROVIDER", "gemini")
    monkeypatch.delenv("HORIZON_AI_MODEL", raising=False)
    monkeypatch.setenv("GOOGLE_API_KEY", "gemini-key")
    target = tmp_path / "config.json"

    prepare.prepare_config(source=GITHUB_CONFIG, target=target)
    data = json.loads(target.read_text(encoding="utf-8"))

    assert [entry["model"] for entry in data["ai"]["models"]] == [
        "gemini-3.5-flash-lite",
        "gemini-3.1-flash-lite",
    ]
    StorageManager(data_dir=str(tmp_path), config_path=str(target)).load_config()


def test_prepare_keeps_explicit_gemini_model_without_fallback(tmp_path, monkeypatch):
    monkeypatch.setenv("HORIZON_AI_PROVIDER", "gemini")
    monkeypatch.setenv("HORIZON_AI_MODEL", "gemini-3.5-flash-lite")
    monkeypatch.setenv("GOOGLE_API_KEY", "gemini-key")
    target = tmp_path / "config.json"

    prepare.prepare_config(source=GITHUB_CONFIG, target=target)
    data = json.loads(target.read_text(encoding="utf-8"))

    assert data["ai"]["provider"] == "gemini"
    assert data["ai"]["model"] == "gemini-3.5-flash-lite"
    assert "models" not in data["ai"]
    StorageManager(data_dir=str(tmp_path), config_path=str(target)).load_config()
