#!/usr/bin/env python3
"""Push Horizon's daily Chinese Markdown briefing to a Telegram channel.

Reads TELEGRAM_BOT_TOKEN and TELEGRAM_CHANNEL_ID from the environment. If
either value is missing, the script logs a notice and exits 0 so GitHub
Actions can succeed before Telegram secrets are added.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

TELEGRAM_MAX_CHARS = 4096
DEFAULT_PAGES_URL = "https://chenchenlike.github.io/Horizon/"
DEFAULT_SUMMARIES_DIR = Path("data/summaries")
MAX_RETRIES = 5
PLACEHOLDER_PREFIX = "@@TGHTML"
PLACEHOLDER_SUFFIX = "@@"

_DETAILS_RE = re.compile(
    r"<details>\s*<summary>(.*?)</summary>\s*(.*?)\s*</details>",
    re.IGNORECASE | re.DOTALL,
)
_LI_RE = re.compile(r"<li>\s*(.*?)\s*</li>", re.IGNORECASE | re.DOTALL)
_ANCHOR_ID_RE = re.compile(r"<a\s+[^>]*id=[\"'][^\"']+[\"'][^>]*>\s*</a>", re.IGNORECASE)
_HTML_LINK_RE = re.compile(
    r"<a\s+[^>]*href=[\"']([^\"']+)[\"'][^>]*>(.*?)</a>",
    re.IGNORECASE | re.DOTALL,
)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_MD_CODE_RE = re.compile(r"`([^`]+)`")
_MD_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
_MD_ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)(.+?)(?<!\*)\*(?!\*)")
_HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
_BULLET_RE = re.compile(r"^(\s*)([-*+])\s+(.*)$")
_ORDERED_RE = re.compile(r"^(\s*)(\d+)\.\s+(.*)$")
_QUOTE_RE = re.compile(r"^>\s?(.*)$")
_HR_RE = re.compile(r"^(?:-{3,}|\*{3,}|_{3,})$")
_BACKSLASH_RE = re.compile(r"\\([\\`*_{}\[\]()<>#!|+.-])")
_SAFE_URL_RE = re.compile(r"^https?://", re.IGNORECASE)


HttpPost = Callable[[str, dict[str, object], float], tuple[int, dict[str, object], dict[str, str]]]


def _env(name: str) -> str:
    return os.environ.get(name, "").strip()


def find_chinese_summary(
    summaries_dir: Path,
    date: str | None = None,
    language: str = "zh",
) -> Path:
    """Return Horizon's daily Markdown briefing for the given UTC date."""
    day = date or datetime.now(timezone.utc).date().isoformat()
    path = summaries_dir / f"horizon-{day}-{language}.md"
    if path.is_file():
        return path
    raise FileNotFoundError(
        f"Chinese briefing not found: {path}. "
        "Horizon writes data/summaries/horizon-YYYY-MM-DD-zh.md."
    )


def _flatten_details(markdown: str) -> str:
    def replace(match: re.Match[str]) -> str:
        title = _HTML_TAG_RE.sub("", match.group(1)).strip() or "参考链接"
        body = match.group(2)
        items = []
        for item in _LI_RE.findall(body):
            link = _HTML_LINK_RE.search(item)
            if link:
                href, text = link.group(1), _HTML_TAG_RE.sub("", link.group(2)).strip()
                items.append(f"- [{text}]({href})")
            else:
                text = html.unescape(_HTML_TAG_RE.sub("", item)).strip()
                if text:
                    items.append(f"- {text}")
        if not items:
            leftover = html.unescape(_HTML_TAG_RE.sub("", body)).strip()
            if leftover:
                items.append(leftover)
        block = f"**{title}**"
        if items:
            block += "\n" + "\n".join(items)
        return block

    return _DETAILS_RE.sub(replace, markdown)


def _protect(store: list[str], fragment: str) -> str:
    store.append(fragment)
    return f"{PLACEHOLDER_PREFIX}{len(store) - 1}{PLACEHOLDER_SUFFIX}"


def _restore(text: str, store: list[str]) -> str:
    # Nested fragments (code inside a link label) have lower indexes, so restore
    # from the newest placeholder backwards.
    for index in range(len(store) - 1, -1, -1):
        text = text.replace(f"{PLACEHOLDER_PREFIX}{index}{PLACEHOLDER_SUFFIX}", store[index])
    return text


def _escape_text(text: str) -> str:
    return html.escape(html.unescape(text), quote=False)


def _safe_href(url: str) -> str | None:
    cleaned = html.unescape(url.strip())
    if cleaned.startswith("#"):
        return None
    if _SAFE_URL_RE.match(cleaned):
        return html.escape(cleaned, quote=True)
    return None


def _convert_inline(text: str, store: list[str]) -> str:
    def replace_code(match: re.Match[str]) -> str:
        return _protect(store, f"<code>{_escape_text(match.group(1))}</code>")

    def replace_link(match: re.Match[str]) -> str:
        label = _convert_inline(match.group(1), store)
        href = _safe_href(match.group(2))
        if href is None:
            return label
        return _protect(store, f'<a href="{href}">{label}</a>')

    text = _MD_CODE_RE.sub(replace_code, text)
    text = _MD_LINK_RE.sub(replace_link, text)
    text = _BACKSLASH_RE.sub(r"\1", text)

    parts: list[str] = []
    cursor = 0
    for match in re.finditer(
        rf"{re.escape(PLACEHOLDER_PREFIX)}\d+{re.escape(PLACEHOLDER_SUFFIX)}",
        text,
    ):
        parts.append(_escape_text(text[cursor:match.start()]))
        parts.append(match.group(0))
        cursor = match.end()
    parts.append(_escape_text(text[cursor:]))
    text = "".join(parts)

    def restore_and_wrap(pattern: re.Pattern[str], tag: str, value: str) -> str:
        def replacer(match: re.Match[str]) -> str:
            inner = match.group(1)
            return f"<{tag}>{inner}</{tag}>"

        previous = None
        while previous != value:
            previous = value
            value = pattern.sub(replacer, value)
        return value

    text = restore_and_wrap(_MD_BOLD_RE, "b", text)
    text = restore_and_wrap(_MD_ITALIC_RE, "i", text)
    return text


def markdown_to_telegram_html(markdown: str) -> str:
    """Convert Horizon Markdown into Telegram HTML."""
    text = markdown.replace("\r\n", "\n").replace("\r", "\n")
    text = _flatten_details(text)
    text = _ANCHOR_ID_RE.sub("", text)
    store: list[str] = []
    lines: list[str] = []
    in_code = False
    code_lines: list[str] = []

    for raw_line in text.split("\n"):
        stripped = raw_line.strip()
        if stripped.startswith("```"):
            if in_code:
                code = _escape_text("\n".join(code_lines))
                lines.append(f"<pre>{code}</pre>")
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(raw_line)
            continue

        if not stripped:
            lines.append("")
            continue
        if _HR_RE.match(stripped):
            lines.append("────────")
            continue

        heading = _HEADING_RE.match(raw_line)
        if heading:
            lines.append(f"<b>{_convert_inline(heading.group(2).strip(), store)}</b>")
            continue

        quote = _QUOTE_RE.match(raw_line)
        if quote:
            lines.append(_convert_inline(quote.group(1), store))
            continue

        bullet = _BULLET_RE.match(raw_line)
        if bullet:
            lines.append(f"• {_convert_inline(bullet.group(3), store)}")
            continue

        ordered = _ORDERED_RE.match(raw_line)
        if ordered:
            lines.append(f"{ordered.group(2)}. {_convert_inline(ordered.group(3), store)}")
            continue

        html_link = _HTML_LINK_RE.fullmatch(stripped)
        if html_link:
            href = _safe_href(html_link.group(1))
            label = _convert_inline(_HTML_TAG_RE.sub("", html_link.group(2)), store)
            if href:
                lines.append(_protect(store, f'<a href="{href}">{label}</a>'))
            else:
                lines.append(label)
            continue

        lines.append(_convert_inline(raw_line, store))

    if in_code:
        lines.append(f"<pre>{_escape_text(chr(10).join(code_lines))}</pre>")

    html_text = _restore("\n".join(lines), store)
    html_text = re.sub(r"\n{3,}", "\n\n", html_text).strip()
    return html_text


def _split_long_block(block: str, limit: int) -> list[str]:
    if len(block) <= limit:
        return [block]
    chunks: list[str] = []
    remaining = block
    while remaining:
        if len(remaining) <= limit:
            chunks.append(remaining)
            break
        window = remaining[:limit]
        cut = max(window.rfind("\n"), window.rfind(" "))
        if cut < max(limit // 4, 1):
            cut = limit
        # Do not split inside an HTML tag.
        last_lt = window.rfind("<")
        last_gt = window.rfind(">")
        if last_lt > last_gt and last_lt > 0:
            cut = min(cut, last_lt)
        if cut <= 0:
            cut = limit
        chunks.append(remaining[:cut].rstrip())
        remaining = remaining[cut:].lstrip()
    return [chunk for chunk in chunks if chunk]


def split_telegram_html(html_text: str, limit: int = TELEGRAM_MAX_CHARS) -> list[str]:
    """Split Telegram HTML at paragraph, then line, boundaries."""
    if limit <= 0:
        raise ValueError("limit must be positive")
    text = html_text.strip()
    if not text:
        return []
    if len(text) <= limit:
        return [text]

    chunks: list[str] = []
    current = ""
    for paragraph in text.split("\n\n"):
        candidate = paragraph if not current else f"{current}\n\n{paragraph}"
        if len(candidate) <= limit:
            current = candidate
            continue
        if current:
            chunks.append(current)
            current = ""
        if len(paragraph) <= limit:
            current = paragraph
            continue
        line_buf = ""
        for line in paragraph.split("\n"):
            line_candidate = line if not line_buf else f"{line_buf}\n{line}"
            if len(line_candidate) <= limit:
                line_buf = line_candidate
                continue
            if line_buf:
                chunks.append(line_buf)
                line_buf = ""
            if len(line) <= limit:
                line_buf = line
            else:
                chunks.extend(_split_long_block(line, limit))
        if line_buf:
            current = line_buf
    if current:
        chunks.append(current)
    return chunks


def append_pages_footer(html_text: str, pages_url: str | None) -> str:
    url = (pages_url or "").strip()
    if not url:
        return html_text
    href = html.escape(url, quote=True)
    footer = f'<a href="{href}">GitHub Pages 归档</a>'
    if html_text:
        return f"{html_text}\n\n{footer}"
    return footer


def pages_archive_url() -> str:
    return _env("HORIZON_PAGES_URL") or DEFAULT_PAGES_URL


def _default_http_post(
    url: str,
    payload: dict[str, object],
    timeout: float,
) -> tuple[int, dict[str, object], dict[str, str]]:
    request = Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            body = json.loads(response.read().decode("utf-8"))
            headers = {key.lower(): value for key, value in response.headers.items()}
            return int(response.status), body, headers
    except HTTPError as exc:
        raw = exc.read().decode("utf-8", errors="replace")
        try:
            body = json.loads(raw) if raw else {}
        except json.JSONDecodeError:
            body = {"ok": False, "description": raw or str(exc)}
        headers = {key.lower(): value for key, value in exc.headers.items()} if exc.headers else {}
        return int(exc.code), body, headers
    except URLError as exc:
        raise RuntimeError(f"Telegram request failed: {exc.reason}") from exc


def send_telegram_message(
    token: str,
    chat_id: str,
    text: str,
    *,
    http_post: HttpPost | None = None,
    sleeper: Callable[[float], None] = time.sleep,
) -> None:
    poster = http_post or _default_http_post
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": text,
        "parse_mode": "HTML",
        "disable_web_page_preview": True,
    }
    last_error = "unknown Telegram error"
    for attempt in range(1, MAX_RETRIES + 1):
        status, body, headers = poster(url, payload, 30.0)
        if status == 200 and body.get("ok") is True:
            return
        description = str(body.get("description") or body)
        last_error = f"HTTP {status}: {description}"
        retry_after = 0
        parameters = body.get("parameters")
        if isinstance(parameters, dict) and parameters.get("retry_after") is not None:
            try:
                retry_after = int(parameters["retry_after"])
            except (TypeError, ValueError):
                retry_after = 0
        if not retry_after and headers.get("retry-after"):
            try:
                retry_after = int(headers["retry-after"])
            except ValueError:
                retry_after = 0
        if status == 429 and attempt < MAX_RETRIES:
            wait_for = max(retry_after, 1)
            print(f"Telegram rate-limited the request; retrying in {wait_for}s.")
            sleeper(wait_for)
            continue
        raise RuntimeError(f"Telegram API error: {last_error}")
    raise RuntimeError(f"Telegram API error: {last_error}")


def publish_briefing(
    markdown: str,
    *,
    token: str,
    chat_id: str,
    pages_url: str | None = None,
    http_post: HttpPost | None = None,
    sleeper: Callable[[float], None] = time.sleep,
    limit: int = TELEGRAM_MAX_CHARS,
) -> int:
    html_text = markdown_to_telegram_html(markdown)
    footer_url = pages_url if pages_url is not None else pages_archive_url()
    html_with_footer = append_pages_footer(html_text, footer_url)
    chunks = split_telegram_html(html_with_footer, limit=limit)
    if not chunks:
        raise RuntimeError("Converted Telegram briefing is empty")
    for index, chunk in enumerate(chunks, start=1):
        print(f"Sending Telegram chunk {index}/{len(chunks)} ({len(chunk)} chars).")
        send_telegram_message(
            token,
            chat_id,
            chunk,
            http_post=http_post,
            sleeper=sleeper,
        )
    return len(chunks)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--summaries-dir",
        default=str(DEFAULT_SUMMARIES_DIR),
        help="Directory containing horizon-YYYY-MM-DD-zh.md files",
    )
    parser.add_argument(
        "--date",
        default=None,
        help="UTC date YYYY-MM-DD (default: today in UTC)",
    )
    parser.add_argument(
        "--language",
        default="zh",
        help="Briefing language suffix (default: zh)",
    )
    parser.add_argument(
        "--pages-url",
        default=None,
        help="GitHub Pages archive URL appended as a footer",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    token = _env("TELEGRAM_BOT_TOKEN")
    chat_id = _env("TELEGRAM_CHANNEL_ID")
    if not token or not chat_id:
        missing = [
            name
            for name, value in (
                ("TELEGRAM_BOT_TOKEN", token),
                ("TELEGRAM_CHANNEL_ID", chat_id),
            )
            if not value
        ]
        print(
            "Telegram push skipped: missing "
            + ", ".join(missing)
            + ". Add the repository secrets and re-run to publish the channel post."
        )
        return 0

    try:
        summary_path = find_chinese_summary(
            Path(args.summaries_dir),
            date=args.date,
            language=args.language,
        )
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    markdown = summary_path.read_text(encoding="utf-8")
    print(f"Loaded briefing from {summary_path}")
    try:
        sent = publish_briefing(
            markdown,
            token=token,
            chat_id=chat_id,
            pages_url=args.pages_url,
        )
    except Exception as exc:
        print(f"Telegram push failed: {exc}", file=sys.stderr)
        return 1
    print(f"Telegram push complete ({sent} message(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
