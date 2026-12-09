"""Publish Horizon items to Telegraph (telegra.ph) for Telegram Instant View.

Telegram renders a link preview (Instant View card) for a telegra.ph URL in a
message, which is what makes the digest look like the reference screenshot:
a Telegraph card on top, then the message text below. No buttons are used.

Telegraph's API is free and needs no API key: ``createPage`` requires an
``access_token``, which ``createAccount`` returns. Instead of storing a token
as a secret, each run creates one throwaway account and uses its token for
that run's pages only. Pages are public news summaries; nothing private is
published. If any step fails, publishing is skipped and the normal text
message is still sent (``item_telegraph_url`` stays empty).
"""

import json
import logging
import re

import httpx

logger = logging.getLogger(__name__)

_TELEGRAPH_API = "https://api.telegra.ph"
_SHORT_NAME = "Horizon"
_AUTHOR_NAME = "Horizon"

_BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
_LINK_RE = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
_LIST_RE = re.compile(r"^\d+[.)] ")


def _clean_summary(text: str) -> str:
    """Apply Horizon's webhook text flattening when available."""
    try:
        from ..ai.markdown_utils import clean_app_summary_markdown

        return clean_app_summary_markdown(text)
    except Exception:
        return text


def _bold_nodes(text: str) -> list:
    """Convert **bold** spans in a plain segment to Telegraph nodes."""
    nodes: list = []
    pos = 0
    for match in _BOLD_RE.finditer(text):
        if match.start() > pos:
            nodes.append(text[pos:match.start()])
        nodes.append({"tag": "b", "children": [match.group(1)]})
        pos = match.end()
    if pos < len(text):
        nodes.append(text[pos:])
    return nodes


def _inline_nodes(text: str) -> list:
    """Convert one line of light Markdown (**bold**, [text](url)) to nodes."""
    nodes: list = []
    pos = 0
    for match in _LINK_RE.finditer(text):
        nodes.extend(_bold_nodes(text[pos:match.start()]))
        nodes.append(
            {
                "tag": "a",
                "attrs": {"href": match.group(2)},
                "children": [match.group(1)],
            }
        )
        pos = match.end()
    nodes.extend(_bold_nodes(text[pos:]))
    return [node for node in nodes if node != ""]


def markdown_to_nodes(text: str) -> list:
    """Convert the flattened webhook summary to Telegraph content nodes."""
    nodes: list = []
    list_items: list = []

    def flush_list() -> None:
        nonlocal list_items
        if list_items:
            nodes.append({"tag": "ul", "children": list_items})
            list_items = []

    for raw_line in (text or "").splitlines():
        line = raw_line.strip()
        if not line:
            flush_list()
            continue
        if line.startswith("## "):
            flush_list()
            nodes.append({"tag": "h3", "children": _inline_nodes(line[3:].strip())})
        elif line.startswith("### "):
            flush_list()
            nodes.append({"tag": "h4", "children": _inline_nodes(line[4:].strip())})
        elif line.startswith(("- ", "* ", "• ")):
            list_items.append(
                {"tag": "li", "children": _inline_nodes(line[2:].strip())}
            )
        elif _LIST_RE.match(line):
            list_items.append(
                {
                    "tag": "li",
                    "children": _inline_nodes(_LIST_RE.sub("", line, count=1)),
                }
            )
        else:
            flush_list()
            nodes.append({"tag": "p", "children": _inline_nodes(line)})
    flush_list()
    return nodes or [{"tag": "p", "children": ["（无内容）"]}]


async def _create_account(client: httpx.AsyncClient) -> str | None:
    """Create a throwaway Telegraph account for this run; return its token."""
    try:
        resp = await client.post(
            f"{_TELEGRAPH_API}/createAccount",
            data={"short_name": _SHORT_NAME, "author_name": _AUTHOR_NAME},
            timeout=30.0,
        )
        payload = resp.json()
    except Exception as exc:  # network / bad JSON: Telegraph is optional
        logger.warning("Telegraph createAccount failed: %s", exc)
        return None
    if not payload.get("ok"):
        logger.warning("Telegraph createAccount not ok: %s", payload)
        return None
    return payload.get("result", {}).get("access_token")


async def _publish_page(
    client: httpx.AsyncClient,
    token: str,
    title: str,
    summary_text: str,
    item_url: str,
    score: object,
) -> str | None:
    """Publish one item as a Telegraph page; return its URL or None."""
    clean_title = (title or "Horizon").strip()[:200] or "Horizon"
    # Keep the page well under Telegraph's 64 KB content limit.
    content = markdown_to_nodes(_clean_summary(summary_text)[:8000])
    if item_url:
        content.append(
            {
                "tag": "p",
                "children": [
                    "原文：",
                    {"tag": "a", "attrs": {"href": item_url}, "children": [item_url]},
                ],
            }
        )
    if score not in (None, ""):
        content.append({"tag": "p", "children": [f"评分：{score}/10"]})
    try:
        resp = await client.post(
            f"{_TELEGRAPH_API}/createPage",
            data={
                "access_token": token,
                "title": clean_title,
                "author_name": _AUTHOR_NAME,
                "content": json.dumps(content, ensure_ascii=False),
            },
            timeout=30.0,
        )
        payload = resp.json()
    except Exception as exc:
        logger.warning("Telegraph createPage failed for %r: %s", clean_title, exc)
        return None
    if not payload.get("ok"):
        logger.warning(
            "Telegraph createPage not ok for %r: %s", clean_title, payload
        )
        return None
    url = payload.get("result", {}).get("url")
    if url:
        # Public URL (like the Pages URL): safe to log, lets the daily check
        # confirm Telegraph publishing from the public Actions log.
        logger.info("Telegraph page published: %s", url)
    return url


async def attach_telegraph_urls(messages: list) -> list:
    """Publish each item message to Telegraph; set ``item_telegraph_url``.

    Overview/summary messages have no item and keep the empty default from
    ``base_vars``. Any failure leaves the URL empty and the normal text
    message is still sent.
    """
    items = [m for m in messages if m.get("message_kind") == "item"]
    if not items:
        return messages
    try:
        async with httpx.AsyncClient(timeout=30.0) as client:
            token = await _create_account(client)
            if not token:
                return messages
            for message in items:
                message["item_telegraph_url"] = (
                    await _publish_page(
                        client,
                        token,
                        str(
                            message.get("item_title")
                            or message.get("message_title")
                            or "Horizon"
                        ),
                        str(message.get("summary") or ""),
                        str(message.get("item_url") or ""),
                        message.get("item_score"),
                    )
                    or ""
                )
    except Exception as exc:
        logger.warning("Telegraph publishing skipped: %s", exc)
    return messages
