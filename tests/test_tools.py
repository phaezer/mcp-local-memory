"""Tests for memory management tools."""

from pathlib import Path

import pytest

from mcp_local_memory.config import MemoryConfig
from mcp_local_memory.tools import resolve_memory_path


def test_memory_config_paths(memory_config: MemoryConfig) -> None:
    """Test that memory config creates correct paths."""
    assert memory_config.memories_dir.exists()
    assert memory_config.memories_dir.name == "memories"
    assert memory_config.instructions_file.parent.exists()


def test_store_and_retrieve_memory(memory_config: MemoryConfig) -> None:
    """Test storing and retrieving a memory."""
    # This is a basic structure test
    # In a real implementation, you would import and test the actual tools
    memories_dir = memory_config.memories_dir
    assert memories_dir.exists()
    assert memories_dir.is_dir()


def test_list_memories_empty(memory_config: MemoryConfig) -> None:
    """Test listing memories when directory is empty."""
    memories_dir = memory_config.memories_dir
    memory_files = list(memories_dir.glob("*.md"))
    assert len(memory_files) == 0


# Add more comprehensive tests as needed
@pytest.mark.asyncio
async def test_memory_operations() -> None:
    """Test complete memory operation workflow."""
    # TODO: Add tests for:
    # - store_memory tool
    # - retrieve_memory tool
    # - search_memories tool
    # - update_memory tool
    # - delete_memory tool
    # - list_memories tool
    pass


@pytest.mark.parametrize(
    "filename",
    ["../secret.md", "../../etc/passwd", "sub/note.md", "/etc/passwd", "..", "", "note.txt"],
)
def test_resolve_memory_path_rejects_unsafe_names(
    memory_config: MemoryConfig, filename: str
) -> None:
    """Filenames that escape the memories dir or aren't plain .md names are rejected."""
    assert resolve_memory_path(memory_config.memories_dir, filename) is None


def test_resolve_memory_path_rejects_symlink_escape(
    memory_config: MemoryConfig, temp_project_dir: Path
) -> None:
    """A symlink inside the memories dir pointing outside it is rejected."""
    outside = temp_project_dir / "outside.md"
    outside.write_text("secret", encoding="utf-8")
    (memory_config.memories_dir / "link.md").symlink_to(outside)
    assert resolve_memory_path(memory_config.memories_dir, "link.md") is None


def test_resolve_memory_path_accepts_plain_name(memory_config: MemoryConfig) -> None:
    """A plain .md filename resolves inside the memories dir."""
    path = resolve_memory_path(memory_config.memories_dir, "20260101-000000-note.md")
    assert path == memory_config.memories_dir.resolve() / "20260101-000000-note.md"
