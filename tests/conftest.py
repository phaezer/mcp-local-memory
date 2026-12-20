"""Pytest configuration and shared fixtures."""

import tempfile
from collections.abc import Generator
from pathlib import Path

import pytest

from mcp_local_memory.config import MemoryConfig


@pytest.fixture
def temp_project_dir() -> Generator[Path, None, None]:
    """Create a temporary project directory for testing."""
    with tempfile.TemporaryDirectory() as tmpdir:
        yield Path(tmpdir)


@pytest.fixture
def memory_config(temp_project_dir: Path) -> MemoryConfig:
    """Create a memory config with temporary directory."""
    config = MemoryConfig(project_root=temp_project_dir)
    config.ensure_directories()
    return config
