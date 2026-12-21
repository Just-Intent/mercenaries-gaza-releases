"""pubtrim.py <gaza worktree> <dest>: the files a public release carries of Gaza: what the package would ship, less the work files"""
import sys, shutil, pathlib
sys.path.insert(0, 'C:/Dev/mercenaries-foundry/packaging')
import playtest
SKIP_DIRS = ('tools/', 'plans/', 'sounds_src/', 'road_check/', '.trash/')
SKIP_FILES = ('README.md', '.gitignore', 'deck/face_contracts.md')
# look/: the before/after comparison pictures (work, and some show the game's own art); its .json rules stay
skip_pic = lambda r: r.startswith('look/') and r.endswith(('.png', '.jpg'))
def files(wt):
    return [r for r in playtest._shipped(wt) if not r.startswith(SKIP_DIRS) and r not in SKIP_FILES and '__pycache__' not in r and not skip_pic(r)]
if __name__ == '__main__':
    wt, dest = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    if dest.exists(): shutil.rmtree(dest)
    fs = files(wt)
    for r in fs:
        d = dest / r; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(wt / r, d)
    print(len(fs), 'files')
