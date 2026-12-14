"""Tests for SQLite video metadata cache."""

from pathlib import Path

from agentx_yt_scraper.cache import VideoMetadataCache


def test_cache_roundtrip_and_ttl(tmp_path: Path):
    db = tmp_path / "cache.sqlite"
    cache = VideoMetadataCache(db, ttl_seconds=60)
    assert cache.get("vid1") is None

    cache.put("vid1", {"id": "vid1", "title": "Test AI Film", "view_count": 750_000})
    hit = cache.get("vid1")
    assert hit is not None
    assert hit["title"] == "Test AI Film"
    assert hit["view_count"] == 750_000
