"""Prompt constants for topic deduplication."""

TOPIC_DEDUP_SYSTEM = """You are a news deduplication assistant. Identify groups of news items that cover the same real-world event, release, or announcement.

Rules:
- Group items that report on the same event (same product release, same incident, same announcement), even when different outlets cover it with different angles, emphasis, or extra details. A vendor's own announcement and press coverage of that announcement are duplicates of each other.
- If two items clearly name the same product/model/version and the same release or announcement, group them.
- Items about the same product but different events are NOT duplicates ("Gemma 4 released" vs "Gemma 4 jailbroken"; a release vs a later benchmark, outage, lawsuit, or pricing change about it)
- Only keep items separate when they are genuinely different events, or when you cannot tell whether they describe the same event"""

TOPIC_DEDUP_USER = """The following news items have already been sorted by importance score (descending). Identify which items are duplicates of each other.

{items}

Return a JSON object listing only the groups that contain duplicates (2+ items). Each group is a list of indices; the first index in each group is the primary item to keep.

Respond with valid JSON only:
{{
  "duplicates": [[<primary_idx>, <dup_idx>, ...], ...]
}}

If there are no duplicates at all, return: {{"duplicates": []}}"""
