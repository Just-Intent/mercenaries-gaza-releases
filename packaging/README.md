# Making a release zip

These scripts turn a Gaza branch into the zip attached to a release here. They
run on the development PC, from `C:\Dev\mercenaries-foundry`, with the port's
Release folder holding the game exe, launcher and Foundry Console to ship, and
the Foundry toolkit at the commit to ship.

| File | What it does |
| --- | --- |
| `pubtrim.py` | Which of Gaza's files a release carries: the mod's shipped files without the work files (`tools/`, `plans/`, `sounds_src/`, `road_check/`, the developer `README.md`, `deck/face_contracts.md`, and the comparison pictures in `look/`). |
| `pubpack.py` | Runs Foundry's `packaging/playtest.py --public` with Gaza taken from a branch's clean worktree, trimmed by `pubtrim.py`. |
| `gaza_repack.py` | Makes that Foundry package a Gaza release: top folder `Mercenaries Gaza`, `README-in-zip.txt` as its `README.txt`, no `Foundry Editor.cmd` or `examples/`. Every other file is copied byte for byte. |
| `README-in-zip.txt` | The player README inside the zip. Update its version line for each release. |
| `audit.py` | Checks the finished zip: no game data, builds, caches, settings, backups or work files; the three mods in load order; prints the SHA-256 for the release notes. Exits 1 on a problem. |

## Steps

1. Commit and push the Gaza branch to ship (christmas-alpha for v0.1.0-alpha)
   and make sure its worktree is clean. Run the full Gaza check on it first.
2. Build the Foundry package (a few minutes). The three mods must be listed in
   this order, and Foundry Vehicle Turning must be included: without it the
   helicopters turn too slowly on PC.

   ```
   python C:/Dev/mercenaries-gaza-releases/packaging/pubpack.py "C:/Dev/gaza-christmas-wt/Mercenaries Gaza" --public --mods "Foundry Console" "Foundry Vehicle Turning" "Mercenaries Gaza" --toolkit <foundry commit> --tag gaza-alpha
   ```

   It writes `dist/release/Mercenaries-Foundry-<toolkit version>-win64-gaza-alpha.zip`
   and prints whether the spades are cut (christmas-alpha) or all in (main).
3. Make it a Gaza release, then delete the Foundry-named zip:

   ```
   python C:/Dev/mercenaries-gaza-releases/packaging/gaza_repack.py dist/release/Mercenaries-Foundry-<version>-win64-gaza-alpha.zip dist/release/Mercenaries-Gaza-v<release>-win64.zip C:/Dev/mercenaries-gaza-releases/packaging/README-in-zip.txt
   ```

4. Audit it, and copy the SHA-256 it prints into the release notes:

   ```
   python C:/Dev/mercenaries-gaza-releases/packaging/audit.py dist/release/Mercenaries-Gaza-v<release>-win64.zip
   ```

5. Optionally, prove the shipped files build on their own: extract
   `mods/Mercenaries Gaza` from the zip and run
   `python -m mercfoundry mod check <that folder> --data <DATAxbox> --out <somewhere> --map gaza`.
   It should end "all checks passed".
6. Draft the release on GitHub (tag, title, notes, Pre-release), drag the zip
   onto it (the browser tool can't upload files this size), save the draft, and
   check that the asset's sha256 on the release page matches the audit's.

Paths above are this PC's. `pubtrim.py` and `pubpack.py` import Foundry's
`packaging/playtest.py` from `C:/Dev/mercenaries-foundry`. Run them from
there with the paths to this folder's scripts.
