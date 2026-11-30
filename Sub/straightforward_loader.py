from pathlib import Path
from typing import Any, Dict
import yaml


def load_bridge_navigation_config(config_path: Path) -> Dict[str, Any]:
    """Load AnnonOS configs/config.yml and resolve Boat/Car/Plane/Sub model links."""
    data = yaml.safe_load(config_path.read_text(encoding="utf-8")) or {}
    nav_cfg = data.get("navigation", {})
    models_cfg = data.get("navigator_models", {})
    disclosure_cfg = data.get("guardrail_disclosure", {})

    resolved_targets: Dict[str, Dict[str, Any]] = {}
    for craft_name, entry in (models_cfg.get("targets") or {}).items():
        local_dir = Path(entry.get("local_path", ""))
        resolved_targets[craft_name] = {
            "enabled": bool(entry.get("enabled", False)),
            "domain": entry.get("domain", ""),
            "tree_url": entry.get("tree_url", ""),
            "repo_path": entry.get("repo_path", ""),
            "local_path": str(local_dir),
            "local_exists": local_dir.exists() if entry.get("local_path") else False,
        }

    return {
        "navigation": nav_cfg,
        "targets": resolved_targets,
        "guardrail_disclosure": disclosure_cfg,
    }
