"""audit.py <release zip>: what a public Gaza release must not carry (game data, builds, caches, settings, backups,
work files), its mods and load order, and its SHA-256 for the release notes."""
import hashlib, sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); names = z.namelist()
tops = {n.split('/')[0] for n in names}
print('top folder:', tops)
MUST_NOT = ('Foundry Editor', 'examples/', 'plans/', 'sounds_src', 'road_check', 'Foundry Mods', '/cache/', 'DATAxbox',
            'game_files', 'templates.tsv', 'objectnames.txt', '.iso', 'mercenaries_recomp.ini', 'capture_tour', '.bak',
            'face_contracts', '/Mercenaries Gaza/tools/', '/Mercenaries Gaza/README.md')
bad = 0
for w in MUST_NOT:
    hits = [n for n in names if w.lower() in n.lower()]
    if hits:
        bad += 1; print('MUST NOT CARRY', w, len(hits), hits[:3])
pics = [n for n in names if '/Mercenaries Gaza/look/' in n and n.endswith(('.png', '.jpg'))]
if pics:
    bad += 1; print('MUST NOT CARRY look/ pictures:', len(pics))
mods = sorted({n.split('/')[2] for n in names if n.split('/')[1] == 'mods' and n.count('/') > 2})
print('mods:', mods)
for m in ('Foundry Console', 'Foundry Vehicle Turning', 'Mercenaries Gaza'):
    if m not in mods:
        bad += 1; print('MISSING mod', m)
raw = z.read(next(n for n in names if n.endswith('/mod-loader.ini')))
print(raw.decode('utf-16' if raw[:2] in (b'\xff\xfe', b'\xfe\xff') else 'utf-8', 'replace').strip())
print('zip test:', z.testzip() or 'ok')
h = hashlib.sha256()
with open(sys.argv[1], 'rb') as f:
    for b in iter(lambda: f.read(1 << 20), b''):
        h.update(b)
print('SHA-256:', h.hexdigest())
sys.exit(1 if bad else 0)
