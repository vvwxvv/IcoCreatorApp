#!/usr/bin/env python3
"""
main.py — Icon Creator desktop app.

Select any image, auto-crop to square, generate .ico and .icns files.
Same UI shell family as DeadCodeFinder, IcoToIcns.
"""

import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(APP_DIR))

from src.assets.icon_creator import create_icons
from src.ui_styles.ui_style_shell import run_shell

CONFIG_SEARCH = [
    APP_DIR / "src" / "configs" / "icon_creator_ui_config.json",
]

DEFAULT_CONFIG = {
    "app": {
        "title": "Icon Creator",
        "logo": str(APP_DIR / "static" / "cover.png"),
        "size": [540, 700],
        "accent": "#CDEBF0",
        "accent_hover": "#BEE0E8",
    },
    "params": [
        {"name": "image_path", "type": "file",
         "label": "Select Source Image", "required": True},
        {"name": "output_folder", "type": "folder",
         "label": "Select Output Folder", "required": True},
    ],
    "run": {"label": "Create Icons"},
}


def resolve_config():
    for p in CONFIG_SEARCH:
        if p.is_file():
            return str(p)
    return DEFAULT_CONFIG


if __name__ == "__main__":
    sys.exit(run_shell(create_icons, resolve_config()))
