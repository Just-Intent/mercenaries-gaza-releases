"""gaza_repack.py <public zip> <out zip> <readme>: a Foundry public package made into a Gaza release: its top folder
"Mercenaries Gaza", Gaza's player README, the editor and the example mod left out"""
import sys, zipfile
src, out, readme = sys.argv[1:4]
OLD, NEW = 'Mercenaries Foundry/', 'Mercenaries Gaza/'
DROP = ('Foundry Editor.cmd', 'examples/')
text = open(readme, encoding='utf8').read().replace('\r\n', '\n').replace('\n', '\r\n')
with zipfile.ZipFile(src) as a, zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as b:
    n = 0
    for i in a.infolist():
        assert i.filename.startswith(OLD), i.filename
        rel = i.filename[len(OLD):]
        if rel.startswith(DROP):
            continue
        data = text.encode('utf8') if rel == 'README.txt' else a.read(i)
        j = zipfile.ZipInfo(NEW + rel, i.date_time); j.external_attr = i.external_attr; j.compress_type = zipfile.ZIP_DEFLATED
        b.writestr(j, data); n += 1
print(n, 'files ->', out)
