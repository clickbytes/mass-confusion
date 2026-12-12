#!/usr/bin/env python3
from pathlib import Path
import runpy

# The shared renderer imports records by name. Load the local module first
# so the draft stamp and build directory belong to this research project.
if __name__ == '__main__':
    import records

    renderer = Path(records.ROOT) / 'related/research-boilerplate/tools/render.py'
    if not renderer.is_file():
        raise SystemExit('Run from the project root: git submodule update --init -- related/research-boilerplate')
    runpy.run_path(str(renderer), run_name='__main__')
