#!/usr/bin/env python3
"""Clone the sibling projects into related/<name>/ at the commits this project read. Standard library only.

    python related/fetch.py          clone or update every sibling and check out its pinned commit
    python related/fetch.py --list   print the pins

The pins are the ones in related/README.md. A sibling enters a claim only through a source record that names
its commit; fetching a newer commit changes nothing here until that record is re-read.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

PINS = {
    "time-matters": ("https://github.com/clickbytes/time-matters", "7dbacb507d43f68610b8cdb52d71c147759b1d9d"),
    "seed": ("https://github.com/clickbytes/seed", "cfc5f1e96af7c6c1601f859f87b85ad290c626ae"),
    "research-boilerplate": ("https://github.com/clickbytes/research-boilerplate",
                             "46b32b1e66b7038e2e21b73ff17499fa5d5053d6"),
}


def run(*args, cwd=None):
    subprocess.run(list(args), cwd=cwd, check=True)


def main():
    if "--list" in sys.argv:
        for name, (url, commit) in PINS.items():
            print("%-22s %s %s" % (name, commit, url))
        return 0
    for name, (url, commit) in PINS.items():
        target = os.path.join(HERE, name)
        if not os.path.isdir(os.path.join(target, ".git")):
            run("git", "clone", url, target)
        else:
            run("git", "fetch", "origin", cwd=target)
        run("git", "checkout", "--detach", commit, cwd=target)
        print("%s at %s" % (name, commit))
    return 0


if __name__ == "__main__":
    sys.exit(main())
