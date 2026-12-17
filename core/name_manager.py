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

import sys
from pathlib import Path

from core.logger import logger


if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys.executable).resolve().parent
else:
    BASE_DIR = Path(__file__).resolve().parent.parent


class NameManager:
    """Gère les pseudonymes personnalisés des joueurs."""

    def __init__(self):
        self.config_file = BASE_DIR / "config" / "custom_names.txt"
        self.custom_names = {}

        self.load_names()

    def load_names(self):
        """Charge les correspondances Riot ID / pseudonyme."""

        self.custom_names = {}

        if not self.config_file.exists():
            logger.warning(
                "Fichier custom_names.txt introuvable : %s",
                self.config_file
            )
            return

        try:
            with self.config_file.open("r", encoding="utf-8") as file:
                for line in file:
                    line = line.strip()

                    if not line or line.startswith("#"):
                        continue

                    if "=" not in line:
                        logger.warning(
                            "Ligne invalide dans custom_names.txt : %s",
                            line
                        )
                        continue

                    riot_id, custom_name = line.split("=", 1)

                    riot_id = riot_id.strip().casefold()
                    custom_name = custom_name.strip()

                    if riot_id and custom_name:
                        self.custom_names[riot_id] = custom_name
                    else:
                        logger.warning(
                            "Correspondance incomplète dans custom_names.txt."
                        )

            logger.info(
                "%s pseudonyme(s) personnalisé(s) chargé(s).",
                len(self.custom_names)
            )

        except OSError:
            logger.exception(
                "Impossible de lire custom_names.txt."
            )

    def get_display_name(self, riot_id):
        """Retourne le pseudonyme ou le Riot ID original."""

        if not riot_id:
            return "Inconnu"

        return self.custom_names.get(
            riot_id.strip().casefold(),
            riot_id
        )
