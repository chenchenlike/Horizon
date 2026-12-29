from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "push_telegram.py"


def load_module():
    spec = importlib.util.spec_from_file_location("push_telegram", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


push_telegram = load_module()


SAMPLE_MARKDOWN = """# Horizon 每日速递 - 2026-04-01

> 从 20 条内容中筛选出 2 条重要资讯。

---

**Tech News**
1. [Atlas 发布](#item-tech-news-1) ⭐️ 8.0/10

---

## Tech News

<a id="item-tech-news-1"></a>
### [Atlas 发布](https://example.com/atlas) ⭐️ 8.0/10

Atlas 增加了批量推理。

rss · Example · 4月1日 10:00

**「背景」** 旧版本较慢。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://example.com/ref">Example Ref</a></li>
</ul>
</details>

**标签**: `#AI`

---
"""


def test_markdown_to_telegram_html_renders_titles_links_and_bullets():
    html_text = push_telegram.markdown_to_telegram_html(SAMPLE_MARKDOWN)

    assert "<b>Horizon 每日速递 - 2026-04-01</b>" in html_text
    assert "<b>Tech News</b>" in html_text
    assert '<a href="https://example.com/atlas">Atlas 发布</a>' in html_text
    assert "<b>参考链接</b>" in html_text
    assert "• <a href=\"https://example.com/ref\">Example Ref</a>" in html_text
    assert "<code>#AI</code>" in html_text
    assert "<a id=" not in html_text
    assert "<details>" not in html_text
    assert "(#item-tech-news-1)" not in html_text
    assert "Atlas 发布" in html_text


def test_markdown_to_telegram_html_escapes_html_special_characters():
    html_text = push_telegram.markdown_to_telegram_html(
        "标题含 <script>alert(1)</script> & 符号\n\n- 1 < 2 & 3 > 0"
    )

    assert "<script>" not in html_text
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html_text
    assert "1 &lt; 2 &amp; 3 &gt; 0" in html_text
    assert "&amp;amp;" not in html_text


def test_split_telegram_html_respects_limit_and_paragraphs():
    paragraphs = [f"段落{i} " + ("内容" * 40) for i in range(12)]
    html_text = "\n\n".join(paragraphs)
    chunks = push_telegram.split_telegram_html(html_text, limit=400)

    assert len(chunks) > 1
    assert all(len(chunk) <= 400 for chunk in chunks)
    assert "".join(chunks).replace("\n", "") == html_text.replace("\n", "")
    assert chunks[0].startswith("段落0")


def test_split_keeps_html_tags_intact():
    link = '<a href="https://example.com/very/long/path">标题</a>'
    html_text = ("前言" * 30) + "\n\n" + link + "\n\n" + ("后记" * 30)
    chunks = push_telegram.split_telegram_html(html_text, limit=80)

    joined = "\n\n".join(chunks)
    assert link in joined
    assert all("<a " not in chunk or "</a>" in chunk for chunk in chunks)


def test_find_chinese_summary_uses_horizon_filename(tmp_path):
    summaries = tmp_path / "summaries"
    summaries.mkdir()
    target = summaries / "horizon-2026-04-01-zh.md"
    target.write_text("# 日报\n", encoding="utf-8")

    found = push_telegram.find_chinese_summary(summaries, date="2026-04-01")
    assert found == target

    with pytest.raises(FileNotFoundError, match="horizon-2026-04-02-zh.md"):
        push_telegram.find_chinese_summary(summaries, date="2026-04-02")


def test_missing_telegram_env_skips_and_exits_zero(monkeypatch, capsys, tmp_path):
    monkeypatch.delenv("TELEGRAM_BOT_TOKEN", raising=False)
    monkeypatch.delenv("TELEGRAM_CHANNEL_ID", raising=False)

    exit_code = push_telegram.main(["--summaries-dir", str(tmp_path), "--date", "2026-04-01"])

    captured = capsys.readouterr()
    assert exit_code == 0
    assert "Telegram push skipped" in captured.out
    assert "TELEGRAM_BOT_TOKEN" in captured.out
    assert "TELEGRAM_CHANNEL_ID" in captured.out


def test_publish_briefing_posts_html_and_retries_rate_limit():
    calls = []

    def fake_post(url, payload, timeout):
        calls.append((url, payload, timeout))
        if len(calls) == 1:
            return 429, {"ok": False, "parameters": {"retry_after": 2}}, {}
        return 200, {"ok": True, "result": {"message_id": 1}}, {}

    sleeps = []
    sent = push_telegram.publish_briefing(
        SAMPLE_MARKDOWN,
        token="test-token",
        chat_id="@ai_news",
        pages_url="https://chenchenlike.github.io/Horizon/",
        http_post=fake_post,
        sleeper=sleeps.append,
    )

    assert sent == 1
    assert sleeps == [2]
    assert len(calls) == 2
    url, payload, timeout = calls[-1]
    assert url == "https://api.telegram.org/bottest-token/sendMessage"
    assert payload["chat_id"] == "@ai_news"
    assert payload["parse_mode"] == "HTML"
    assert payload["disable_web_page_preview"] is True
    assert "GitHub Pages 归档" in payload["text"]
    assert "https://chenchenlike.github.io/Horizon/" in payload["text"]
    assert timeout == 30.0


def test_telegram_api_error_is_reported():
    def fake_post(url, payload, timeout):
        return 400, {"ok": False, "description": "chat not found"}, {}

    with pytest.raises(RuntimeError, match="chat not found"):
        push_telegram.send_telegram_message(
            "token",
            "@missing",
            "hello",
            http_post=fake_post,
            sleeper=lambda _: None,
        )
