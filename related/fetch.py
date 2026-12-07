#!/usr/bin/env python3
"""Fetch the sibling projects, which are git submodules under related/. Standard library only.

    python related/fetch.py          initialise every submodule at its pinned commit
    python related/fetch.py --list   print the pins

The pins are the gitlinks of this repository (see related/README.md); they are not repeated here.
A sibling enters a claim only through a source record that names its commit; moving a pin changes
nothing here until that record is re-read.
"""

import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    if "--list" not in sys.argv:
        subprocess.run(["git", "submodule", "update", "--init"], cwd=ROOT, check=True)
    subprocess.run(["git", "submodule", "status"], cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
