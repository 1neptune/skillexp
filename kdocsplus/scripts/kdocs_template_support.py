"""Template helpers for kdocs Markdown payload generation."""

from __future__ import annotations

import re
from pathlib import Path


DEFAULT_EXTENSION = "md"


def normalize_title(title: str) -> str:
    """Return a trimmed document title suitable for a cloud document."""
    cleaned = title.strip().strip("《》")
    return cleaned or "未命名文档"


def split_front_matter(content: str) -> tuple[dict, str]:
    """Split optional YAML-style front matter from Markdown content."""
    if not content.startswith("---\n"):
        return {}, content
    end = content.find("\n---\n", 4)
    if end < 0:
        return {}, content
    metadata = {}
    for line in content[4:end].splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            metadata[key.strip()] = value.strip()
    return metadata, content[end + 5 :]


def strip_front_matter(content: str) -> str:
    """Return Markdown body without leading front matter."""
    return split_front_matter(content)[1]


def extract_heading(content: str) -> str | None:
    """Return the first Markdown heading text when present."""
    for line in content.splitlines():
        match = re.match(r"^\s{0,3}#{1,6}\s+", line)
        if match:
            return line[match.end() :].strip() or None
    return None


def slugify_heading(text: str) -> str:
    """Build a stable anchor fragment from a heading."""
    value = re.sub(r"[^\w\-\s\u4e00-\u9fff]", "", text.strip().lower())
    return re.sub(r"[-\s]+", "-", value).strip("-")


def build_toc(content: str) -> list[dict]:
    """Collect Markdown headings for an optional table of contents."""
    entries = []
    for line in content.splitlines():
        match = re.match(r"^\s{0,3}(#{1,6})\s+(.+?)\s*$", line)
        if match:
            title = match.group(2).strip()
            entries.append(
                {
                    "level": len(match.group(1)),
                    "title": title,
                    "anchor": slugify_heading(title),
                }
            )
    return entries


def normalize_extension(extension: str) -> str:
    """Normalize an optional file extension argument."""
    value = extension.strip().lower().lstrip(".")
    return value or DEFAULT_EXTENSION


def build_payload(title: str, content: str, extension: str = DEFAULT_EXTENSION) -> dict:
    """Build a create-file-with-content request payload."""
    return {
        "name": normalize_title(title),
        "file_extension": normalize_extension(extension),
        "content": content,
    }


def prepare() -> None:
    """Prepare optional template helpers for this run."""
    return None
