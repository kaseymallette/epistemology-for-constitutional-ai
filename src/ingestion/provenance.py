"""Capture code content as well as commit, including uncommitted research code."""
from datetime import datetime, timezone
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path
import platform
import subprocess

from src.ingestion.conversations import digest


def runtime_metadata():
    root = Path(__file__).resolve().parents[1]
    repository = root.parent
    code = {str(p.relative_to(repository)): digest(p.read_text())
            for p in sorted(root.rglob('*.py'))}
    dependencies = {}
    for package in ('pyspark', 'delta-spark', 'torch', 'transformers', 'datasets', 'peft', 'mlflow'):
        try:
            dependencies[package] = version(package)
        except PackageNotFoundError:
            dependencies[package] = None
    try:
        commit = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=repository, text=True, stderr=subprocess.DEVNULL).strip()
        dirty = bool(subprocess.check_output(['git', 'status', '--porcelain'], cwd=repository, text=True, stderr=subprocess.DEVNULL).strip())
    except (OSError, subprocess.CalledProcessError):
        commit, dirty = None, None
    return {'created_at': datetime.now(timezone.utc).isoformat(),
            'code_commit': commit, 'working_tree_dirty': dirty,
            'code_hashes': code, 'code_hash': digest(code),
            'python_version': platform.python_version(), 'dependencies': dependencies}
