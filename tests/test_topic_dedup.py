import asyncio
import json
from datetime import datetime, timezone
from types import SimpleNamespace

from rich.console import Console
import pytest

import src.orchestrator as orchestrator_module
from src.ai.errors import AIProviderUnavailableError
from src.models import (
    ClassificationResult,
    ContentAnalysis,
    ContentItem,
    ProcessingResult,
    SourceType,
)
from src.orchestrator import HorizonOrchestrator
from src.processing.content import COMMENTS_MARKER, split_content


def make_item(
    item_id: str,
    score: float,
    *,
    content: str | None = None,
    source_type: SourceType = SourceType.RSS,
    title: str | None = None,
    url: str | None = None,
    profile: str | list[str] = "tech-news",
    classified: str = "tech-news",
) -> ContentItem:
    return ContentItem(
        id=item_id,
        source_type=source_type,
        title=title or f"title {item_id}",
        url=url or f"https://example.com/{item_id}",
        content=content,
        published_at=datetime.now(timezone.utc),
        profile=profile,
        processing=ProcessingResult(
            classification=ClassificationResult(
                profile=classified, method="source_override"
            ),
            analysis=ContentAnalysis(score=score, reason="test", summary=item_id),
        ),
    )


class FakeClient:
    def __init__(self, response: dict) -> None:
        self.response = response

    async def complete(self, **kwargs):  # type: ignore[no-untyped-def]
        return json.dumps(self.response)


def run_dedup(monkeypatch, items, response):  # type: ignore[no-untyped-def]
    client = FakeClient(response)
    monkeypatch.setattr(orchestrator_module, "create_ai_client", lambda config: client)
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(ai=None)
    orchestrator.console = Console(record=True)
    return asyncio.run(orchestrator.merge_topic_duplicates(items, log=False))


def test_primary_is_highest_score_regardless_of_model_order(monkeypatch) -> None:
    items = [make_item("high", 9.0), make_item("low", 8.0)]
    result = run_dedup(monkeypatch, items, {"duplicates": [[1, 0]]})

    assert [item.id for item in result] == ["high"]


def test_invalid_indices_are_ignored(monkeypatch) -> None:
    items = [make_item(str(i), 9.0 - i) for i in range(3)]
    response = {"duplicates": [[True, 2], [2, 99], ["1", 2], "x", [1]]}
    result = run_dedup(monkeypatch, items, response)

    assert [item.id for item in result] == ["0", "1", "2"]


def test_overlapping_groups_are_merged_into_one_topic(monkeypatch) -> None:
    items = [
        make_item(str(i), 9.0 - i, content=f"article {i}") for i in range(4)
    ]
    response = {"duplicates": [[0, 1], [0, 2]]}
    result = run_dedup(monkeypatch, items, response)

    assert [item.id for item in result] == ["0", "3"]
    assert "article 1" in result[0].content and "article 2" in result[0].content


def test_duplicate_source_text_is_merged_before_primary_comments(monkeypatch) -> None:
    primary = make_item(
        "hn",
        9.0,
        content=f"story text\n{COMMENTS_MARKER}\ncomment one",
        source_type=SourceType.HACKERNEWS,
    )
    dup = make_item("rss", 8.0, content="full article text")
    result = run_dedup(monkeypatch, [primary, dup], {"duplicates": [[0, 1]]})

    parts = split_content(result[0].content)
    assert "full article text" in parts.main
    assert parts.comments == "comment one"


def test_duplicate_comments_stay_comments(monkeypatch) -> None:
    primary = make_item("rss", 9.0, content="article text")
    dup = make_item(
        "hn",
        8.0,
        content=f"story text\n{COMMENTS_MARKER}\ncomment two",
        source_type=SourceType.HACKERNEWS,
    )
    result = run_dedup(monkeypatch, [primary, dup], {"duplicates": [[0, 1]]})

    parts = split_content(result[0].content)
    assert "article text" in parts.main and "story text" in parts.main
    assert parts.comments == "--- From hackernews ---\ncomment two"


def test_comment_only_duplicate_keeps_source_label(monkeypatch) -> None:
    primary = make_item("rss", 9.0, content="article")
    dup = make_item(
        "hn",
        8.0,
        content=f"{COMMENTS_MARKER}\n[reader]: useful comment",
        source_type=SourceType.HACKERNEWS,
    )
    result = run_dedup(monkeypatch, [primary, dup], {"duplicates": [[0, 1]]})

    parts = split_content(result[0].content)
    assert parts.main == "article"
    assert parts.comments == "--- From hackernews ---\n[reader]: useful comment"


def test_account_failure_stops_dedup_instead_of_continuing_pipeline(monkeypatch):
    async def complete(**kwargs):
        raise AIProviderUnavailableError("ChatGPT plan usage limit reached")

    monkeypatch.setattr(orchestrator_module, "create_ai_client", lambda _: SimpleNamespace(complete=complete))
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(ai=None)
    with pytest.raises(AIProviderUnavailableError):
        asyncio.run(orchestrator.merge_topic_duplicates([make_item("one", 9), make_item("two", 8)], log=False))


class FlakyClient:
    """Fails a fixed number of times, then returns the response."""

    def __init__(self, failures: list[Exception | str], response: dict) -> None:
        self.failures = failures
        self.response = response
        self.calls = 0
        self.prompts: list[str] = []

    async def complete(self, **kwargs):  # type: ignore[no-untyped-def]
        self.calls += 1
        self.prompts.append(kwargs.get("user", ""))
        if self.failures:
            failure = self.failures.pop(0)
            if isinstance(failure, Exception):
                raise failure
            return failure
        return json.dumps(self.response)


def run_dedup_with_client(monkeypatch, items, client):  # type: ignore[no-untyped-def]
    monkeypatch.setattr(orchestrator_module, "_TOPIC_DEDUP_RETRY_DELAYS", (0.0, 0.0))
    monkeypatch.setattr(orchestrator_module, "create_ai_client", lambda config: client)
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(ai=None)
    orchestrator.console = Console(record=True)
    return asyncio.run(orchestrator.merge_topic_duplicates(items, log=False))


def test_dedup_retries_after_transient_failure(monkeypatch) -> None:
    items = [make_item("high", 9.0), make_item("low", 8.0)]
    client = FlakyClient([RuntimeError("429 rate limited")], {"duplicates": [[0, 1]]})

    result = run_dedup_with_client(monkeypatch, items, client)

    assert [item.id for item in result] == ["high"]
    assert client.calls == 2


def test_dedup_retries_after_unparseable_response(monkeypatch) -> None:
    items = [make_item("high", 9.0), make_item("low", 8.0)]
    client = FlakyClient(["not json at all"], {"duplicates": [[0, 1]]})

    result = run_dedup_with_client(monkeypatch, items, client)

    assert [item.id for item in result] == ["high"]
    assert client.calls == 2


def test_dedup_gives_up_after_retries_and_keeps_items(monkeypatch) -> None:
    items = [make_item("one", 9.0), make_item("two", 8.0)]
    client = FlakyClient(
        [RuntimeError("429"), RuntimeError("429"), RuntimeError("429")],
        {"duplicates": [[0, 1]]},
    )

    result = run_dedup_with_client(monkeypatch, items, client)

    assert [item.id for item in result] == ["one", "two"]
    assert client.calls == 3


def test_dedup_prompt_includes_item_urls(monkeypatch) -> None:
    items = [
        make_item("a", 9.0, url="https://vendor.example/releases/v2"),
        make_item("b", 8.0, url="https://press.example/vendor-v2-launch"),
    ]
    client = FlakyClient([], {"duplicates": []})

    run_dedup_with_client(monkeypatch, items, client)

    assert "https://vendor.example/releases/v2" in client.prompts[0]
    assert "https://press.example/vendor-v2-launch" in client.prompts[0]


def merge_exact(items):  # type: ignore[no-untyped-def]
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.console = Console(record=True)
    return orchestrator.merge_exact_duplicates(items, log=False)


def test_exact_merge_same_url_across_profile_routes() -> None:
    # Same announcement page via a candidate-profile source (Telegram) and
    # a single-profile source (Hacker News), one link carrying an anchor.
    telegram = make_item(
        "telegram",
        8.0,
        title="DeepSeek V4.1 Flash released",
        url="https://api-docs.deepseek.com/zh-cn/updates/#deepseek-v41-flash",
        profile=["tech-news", "finance-news"],
        content="telegram text",
    )
    hn = make_item(
        "hn",
        9.0,
        title="DeepSeek updates page",
        url="https://api-docs.deepseek.com/zh-cn/updates/",
        profile="tech-news",
        content="hn text",
    )

    result = merge_exact([telegram, hn])

    assert [item.id for item in result] == ["hn"]
    assert "telegram text" in result[0].content


def test_exact_merge_same_normalized_title() -> None:
    a = make_item("a", 9.0, title="OpenAI launches Skydive agent!")
    b = make_item("b", 8.0, title="openai launches skydive agent")

    result = merge_exact([a, b])

    assert [item.id for item in result] == ["a"]


def test_exact_merge_keeps_different_events_about_same_product() -> None:
    release = make_item("release", 9.0, title="Gemma 4 released today")
    jailbreak = make_item("jailbreak", 8.0, title="Gemma 4 jailbroken by researchers")

    result = merge_exact([release, jailbreak])

    assert [item.id for item in result] == ["release", "jailbreak"]


def test_exact_merge_keeps_different_anchors_on_changelog_page() -> None:
    a = make_item(
        "a", 9.0, title="Model A release notes",
        url="https://vendor.example/updates/#model-a",
    )
    b = make_item(
        "b", 8.0, title="Model B release notes",
        url="https://vendor.example/updates/#model-b",
    )

    result = merge_exact([a, b])

    assert [item.id for item in result] == ["a", "b"]


def test_exact_merge_keeps_distinct_stories_sharing_homepage_url() -> None:
    a = make_item(
        "a", 9.0, title="Terraform outage enters second day",
        url="https://status.example.com/",
    )
    b = make_item(
        "b", 8.0, title="Terraform maintenance window announced",
        url="https://status.example.com/",
    )

    result = merge_exact([a, b])

    assert [item.id for item in result] == ["a", "b"]


def test_filter_items_exact_merge_and_profile_opt_out(monkeypatch) -> None:
    # Same URL twice in tech-news (different requested-profile routes)
    # collapses to the highest-scored one; a tech-blog item (topic dedup
    # opted out) pointing at the same URL is left alone.
    items = [
        make_item(
            "telegram", 8.0, title="DeepSeek V4.1 Flash released",
            url="https://api-docs.deepseek.com/zh-cn/updates/#v41",
            profile=["tech-news", "finance-news"],
        ),
        make_item(
            "hn", 9.0, title="DeepSeek updates",
            url="https://api-docs.deepseek.com/zh-cn/updates/",
        ),
        make_item(
            "blog", 8.5, title="Serving DeepSeek V4.1 Flash in production",
            url="https://api-docs.deepseek.com/zh-cn/updates/",
            classified="tech-blog",
        ),
    ]
    client = FlakyClient([], {"duplicates": []})
    monkeypatch.setattr(orchestrator_module, "create_ai_client", lambda config: client)
    orchestrator = HorizonOrchestrator.__new__(HorizonOrchestrator)
    orchestrator.config = SimpleNamespace(
        ai=None,
        processing=SimpleNamespace(
            profile_settings={
                "tech-news": SimpleNamespace(topic_dedup=True, threshold=7.0),
                "tech-blog": SimpleNamespace(topic_dedup=False, threshold=4.0),
            }
        ),
        digest=SimpleNamespace(
            category_groups=[], max_items=None, default_group_limit=None
        ),
    )
    orchestrator.profiles = SimpleNamespace(default_profile="tech-news")
    orchestrator.console = Console(record=True)
    orchestrator.icons = {"filter": "", "cleanup": ""}

    result = asyncio.run(orchestrator.filter_items(items, log=False))

    assert [item.id for item in result.items] == ["hn", "blog"]
    assert result.topic_dedup_removed == 1
