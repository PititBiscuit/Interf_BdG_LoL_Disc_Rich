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

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from discord_presence.presence_manager import DiscordPresenceManager

# Remplace cette valeur par ton Application ID Discord
APPLICATION_ID = "1582263294427660310"

discord = DiscordPresenceManager(APPLICATION_ID)

if discord.connect():
    discord.update_presence(
        champion="Ashe",
        kills=3,
        deaths=1,
        assists=5,
        game_time=600
    )

    input("Rich Presence active ! Appuie sur Entrée pour quitter.")

    discord.disconnect()
