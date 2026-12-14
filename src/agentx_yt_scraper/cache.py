"""Persistent SQLite cache for enriched YouTube video metadata."""

from __future__ import annotations

import json
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any


class VideoMetadataCache:
    """Thread-safe SQLite cache keyed by YouTube video_id with configurable TTL."""

    def __init__(self, db_path: Path, ttl_seconds: int = 86_400) -> None:
        self.db_path = db_path
        self.ttl_seconds = ttl_seconds
        self._lock = threading.Lock()
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(str(self.db_path), timeout=30.0)

    def _init_db(self) -> None:
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS video_metadata (
                    video_id TEXT PRIMARY KEY,
                    fetched_at REAL NOT NULL,
                    payload TEXT NOT NULL
                )
                """
            )
            conn.commit()

    def get(self, video_id: str) -> dict[str, Any] | None:
        now = time.time()
        with self._lock, self._connect() as conn:
            row = conn.execute(
                "SELECT fetched_at, payload FROM video_metadata WHERE video_id = ?",
                (video_id,),
            ).fetchone()
        if not row:
            return None
        fetched_at, payload = row
        if self.ttl_seconds > 0 and (now - float(fetched_at)) > self.ttl_seconds:
            return None
        try:
            return json.loads(payload)
        except json.JSONDecodeError:
            return None

    def put(self, video_id: str, info: dict[str, Any]) -> None:
        # Store only the lightweight metadata fields needed by our classifier/storyline/earnings pipeline
        slim = {
            "id": info.get("id"),
            "webpage_url": info.get("webpage_url"),
            "url": info.get("url"),
            "title": info.get("title"),
            "description": info.get("description"),
            "tags": info.get("tags"),
            "categories": info.get("categories"),
            "chapters": info.get("chapters"),
            "channel": info.get("channel"),
            "uploader": info.get("uploader"),
            "channel_id": info.get("channel_id"),
            "uploader_id": info.get("uploader_id"),
            "upload_date": info.get("upload_date"),
            "duration": info.get("duration"),
            "view_count": info.get("view_count"),
            "like_count": info.get("like_count"),
            "comment_count": info.get("comment_count"),
            "channel_follower_count": info.get("channel_follower_count"),
            "language": info.get("language"),
            "width": info.get("width"),
            "height": info.get("height"),
        }
        payload = json.dumps(slim, ensure_ascii=False)
        with self._lock, self._connect() as conn:
            conn.execute(
                """
                INSERT INTO video_metadata (video_id, fetched_at, payload)
                VALUES (?, ?, ?)
                ON CONFLICT(video_id) DO UPDATE SET
                    fetched_at = excluded.fetched_at,
                    payload = excluded.payload
                """,
                (video_id, time.time(), payload),
            )
            conn.commit()
