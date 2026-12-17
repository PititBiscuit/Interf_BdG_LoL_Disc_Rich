# Interface BdG LoL - Discord Rich Presence
# Copyright (C) 2026 _ptitbiscuit
#
# SPDX-License-Identifier: GPL-3.0-only
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License version 3
# as published by the Free Software Foundation.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
# See the GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.

import os
import sys
from pathlib import Path
import pystray
from PIL import Image, ImageDraw

if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent

class TrayManager:
    """Gère l'icône de notification Windows."""

    def __init__(self, stop_event=None):
        self.stop_event = stop_event

        self.icon = pystray.Icon(
            name="lol_discord_presence",
            icon=self.create_image(),
            title="Interface BdG LoL - Discord Rich Presence",
            menu=pystray.Menu(
                pystray.MenuItem(
                    "Application active",
                    None,
                    enabled=False
                ),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem(
                    "Ouvrir la config",
                    self.open_config
                ),
                pystray.MenuItem(
                    "Ouvrir les logs",
                    self.open_logs
                ),
                pystray.Menu.SEPARATOR,
                pystray.MenuItem("Quitter", self.quit)
            )
        )

    @staticmethod
    def create_image():
        """Crée une icône temporaire."""
        image = Image.new("RGBA", (64, 64), (15, 30, 45, 255))
        draw = ImageDraw.Draw(image)

        draw.rectangle(
            (16, 10, 26, 54),
            fill="#C8AA6E"
        )

        draw.rectangle(
            (16, 44, 49, 54),
            fill="#C8AA6E"
        )

        return image

    def run(self):
        """Démarre l'interface de notification."""
        self.icon.run()

    def quit(self, icon, item):
        """Demande l'arrêt du tracker et ferme l'icône."""
        if self.stop_event is not None:
            self.stop_event.set()

        icon.stop()

    def open_config(self, icon, item):
        """Ouvre le dossier de configuration."""
        config_dir = BASE_DIR / "config"
        config_dir.mkdir(parents=True, exist_ok=True)
        os.startfile(str(config_dir))

    def open_logs(self, icon, item):
        """Ouvre le dossier des journaux."""
        logs_dir = BASE_DIR / "logs"
        logs_dir.mkdir(parents=True, exist_ok=True)
        os.startfile(str(logs_dir))