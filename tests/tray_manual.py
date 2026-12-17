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

from threading import Event
from tray.tray_manager import TrayManager


if __name__ == "__main__":
    stop_event = Event()

    tray = TrayManager(stop_event=stop_event)

    print("Signal d'arrêt initial :", stop_event.is_set())

    tray.run()

    print("Signal d'arrêt final :", stop_event.is_set())
