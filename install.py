#!/usr/bin/env python3
"""Install this repository's skills for the current Codex user."""

import os
from pathlib import Path
import sys


def main():
    source_root = Path(__file__).resolve().parent / "skills"
    codex_root = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex").expanduser()
    destination = codex_root / "skills"
    links = [(destination / source.name, source) for source in sorted(source_root.iterdir())
             if (source / "SKILL.md").is_file()]
    if not links:
        raise ValueError(f"No skills found in {source_root}")

    pending = []
    for target, source in links:
        if target.is_symlink() and target.resolve() == source:
            continue
        if target.exists() or target.is_symlink():
            raise ValueError(f"Existing entry conflicts with this install: {target}")
        pending.append((target, source))

    destination.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for target, source in pending:
            target.symlink_to(source, target_is_directory=True)
            created.append((target, source))
    except OSError:
        for target, source in reversed(created):
            if target.is_symlink() and target.readlink() == source:
                target.unlink()
        raise

    print(f"{len(links)} skills available in {destination} ({len(created)} linked this run).")


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError) as error:
        print(f"Install failed. {error}", file=sys.stderr)
        raise SystemExit(1) from None
