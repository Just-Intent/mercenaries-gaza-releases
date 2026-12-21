"""pubpack.py <gaza worktree> <playtest args...>: packaging/playtest.py --public with Gaza from a branch's clean worktree, its work files left out"""
import sys, shutil, pathlib
sys.path.insert(0, 'C:/Dev/mercenaries-foundry/packaging'); sys.path.insert(0, str(pathlib.Path(__file__).parent))
wt = pathlib.Path(sys.argv[1]); sys.argv = ['playtest.py'] + sys.argv[2:]
import playtest, pubtrim
real_snap, real_shipped = playtest._snapshot, playtest._shipped
def snapshot(release, mods, dest):
    rest = [m for m in mods if m != 'Mercenaries Gaza']; assert len(rest) < len(mods)
    real_snap(release, rest, dest)
    fs = pubtrim.files(wt)
    for r in fs:
        d = dest / 'Mercenaries Gaza' / r; d.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(wt / r, d)
    cut = '"until": "sw_allies21"' in (dest / 'Mercenaries Gaza' / 'deck' / 'spades.json').read_text(encoding='utf8')
    print(f'Gaza from {wt}: {len(fs)} files (work files left out); spades ' + ('cut after the ace of clubs (christmas-alpha)' if cut else 'all in (main)'))
    return dest
playtest._snapshot = snapshot
playtest.main()
