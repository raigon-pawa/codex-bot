"""Tests for the music cog's SSRF guard: URLs that only yt-dlp's Generic
extractor would handle (direct/arbitrary links, internal addresses) must be
rejected before any network I/O."""

from __future__ import annotations

from cogs.music import _is_supported_url


def test_known_sites_are_supported() -> None:
    assert _is_supported_url("https://www.youtube.com/watch?v=dQw4w9WgXcQ")
    assert _is_supported_url("https://soundcloud.com/artist/track")


def test_arbitrary_and_internal_urls_are_rejected() -> None:
    # LAN/internal addresses — the actual SSRF vector on a self-hosted bot.
    assert not _is_supported_url("http://192.168.1.1/admin")
    assert not _is_supported_url("http://127.0.0.1:8080/metrics")
    assert not _is_supported_url("http://169.254.169.254/latest/meta-data/")
    # Random direct file links fall to Generic too.
    assert not _is_supported_url("https://example.com/file.mp3")
