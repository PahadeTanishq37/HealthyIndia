"""Packages a validated ScratchProject into a genuine .sb3 ZIP archive."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path

from src.scratch.project import ScratchProject
from src.scratch.validator import validate_project_dict, validate_sb3_archive


def package_sb3(project: ScratchProject, output_path: Path | str) -> Path:
    """Validate project, write project.json and assets to output_path (.sb3), and verify the archive."""
    out = Path(output_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    project_dict = project.to_dict()
    assets_map = project.assets.get_all_assets()

    validate_project_dict(project_dict, assets_map)

    project_json_bytes = json.dumps(project_dict, ensure_ascii=False, indent=2).encode("utf-8")

    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("project.json", project_json_bytes)
        for md5ext, raw_bytes in sorted(assets_map.items()):
            zf.writestr(md5ext, raw_bytes)

    validate_sb3_archive(out)
    return out
