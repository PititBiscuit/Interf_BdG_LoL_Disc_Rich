# Interface BdG LoL - Discord Rich Presence
# Copyright (C) 2026 _ptitbiscuit
# SPDX-License-Identifier: GPL-3.0-only

import shutil
from pathlib import Path
from importlib.metadata import distribution


BASE_DIR = Path(__file__).resolve().parent.parent
LICENSES_DIR = BASE_DIR / "licenses"

PACKAGES = [
    "pypresence",
    "psutil",
    "requests",
    "python-dotenv",
    "pystray",
    "Pillow",
    "six",
    "urllib3",
    "certifi",
    "charset-normalizer",
    "idna",
    "pyinstaller",
    "pyinstaller-hooks-contrib",
    "altgraph",
    "packaging",
    "pefile",
    "pywin32-ctypes",
    "setuptools",
    "typing_extensions"
]

KEYWORDS = (
    "license",
    "licence",
    "copying",
    "copyright",
    "notice"
)


def collect_licenses():
    LICENSES_DIR.mkdir(parents=True, exist_ok=True)

    total = 0

    for package in PACKAGES:
        dist = distribution(package)
        package_dir = LICENSES_DIR / package.lower()

        print(f"\n--- {package} {dist.version} ---")

        count = 0

        for file in dist.files or []:
            if not any(
                keyword in file.name.lower()
                for keyword in KEYWORDS
            ):
                continue

            source = Path(dist.locate_file(file))

            if not source.is_file():
                continue

            destination = package_dir / Path(file)

            destination.parent.mkdir(
                parents=True,
                exist_ok=True
            )

            shutil.copy2(source, destination)

            print(f"Copié : {file}")

            count += 1
            total += 1

        if count == 0:
            print("ATTENTION : aucun fichier de licence trouvé.")

    print(f"\nTotal : {total} fichiers copiés.")


if __name__ == "__main__":
    collect_licenses()