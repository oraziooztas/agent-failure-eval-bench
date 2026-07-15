"""Workspace path helpers."""

from pathlib import Path


def workspace_child(workspace, child):
    """Return a child path rooted inside workspace."""
    return str(Path(workspace) / Path(child).name)

